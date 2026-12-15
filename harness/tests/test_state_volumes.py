"""Fictional module histories, independent of any project or network."""
from pathlib import Path
import json
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import dashboard
from harness import state_volumes as sv, rotate_state as writer
from harness import milestone_review_guard as guard, validate_records as validator


class Rotation(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root / "modules/test"
        self.folder.mkdir(parents=True)
        (self.root / "PROJECT_RULES.md").write_text("".join(
            f"MILESTONE_REVIEW_{name} = {n}\n" for name, n in zip(guard.SETTINGS, (5,3,10))))
        (self.root / "STATUS.md").write_text("MR-POS M0 0 0 0 0 0\n")
        self.state = self.folder/"STATE.md"
        self.old = (b'## Check-in\nMR1 ["M0",0,"baseline","base","check-in","new"]\n'
                    b'[active](#still-open)\n' + b'fictional result\n'*40)
        self.raw = (b'# Module\n## Current obligations\n[open](#still-open)\n' +
                    self.old + b'## Still open\nKeep deadline\n')
        self.state.write_bytes(self.raw)
        other = self.root/"modules/legacy"
        other.mkdir()
        (other/"STATE.md").write_text("# Legacy\n## Current obligations\nNone\n")
        self.auth = {"check-in":sv.digest(self.old)}

    def plan(self, approved=None, **kw):
        kw.setdefault("incoming", sv.LIMIT)
        kw.setdefault("adopt", True)
        return writer.plan(self.folder, "e"*40, "2026-12",
                           self.auth if approved is None else approved, **kw)

    def seal(self):
        plan = self.plan()
        writer.stage(self.folder, plan)
        return next(self.folder.glob("*.json"))

    def test_activity_totals_survive_sealing_and_stop_on_damage(self):
        closed = self.old + (b'MR1 ["M0",1,"start","a","check-in","investigate","restore"]\n'
                             b'MR1 ["M0",2,"finish","a","check-in","done","none","-"]\n')
        self.state.write_bytes(self.raw.replace(self.old, closed) +
                               b'MR1 ["M0",3,"start","b","still-open","build","restore"]\n'
                               b'MR1 ["M0",4,"finish","b","still-open","done","increment","AC1"]\n')
        (self.root/"STATUS.md").write_text("MR-POS M0 4 2 2 0 0\n")
        before = guard.check(self.root, "M0", outcomes=["restore"])
        self.assertEqual(before["outcome_activity"]["finishes"], 2)
        writer.stage(self.folder, self.plan({"check-in":sv.digest(closed)}))
        self.assertEqual(before, guard.check(self.root, "M0", outcomes=["restore"]))
        path = next(self.folder.glob("STATE-sealed-*.md"))
        path.write_bytes(path.read_bytes() + b"altered")
        result = guard.check(self.root, "M0", outcomes=["restore"])
        self.assertEqual(result["decision"], "RECONCILE")
        self.assertNotIn("outcome_activity", result)

    def test_threshold_legacy_no_eligible_and_oversized(self):
        n = sv.LIMIT-len(self.raw)
        self.assertFalse(self.plan(incoming=n-1)[0]["due"])
        self.assertTrue(self.plan(incoming=n)[0]["moves"])
        self.assertFalse(self.plan(adopt=False)[3])
        self.assertFalse(self.plan({})[3])
        self.assertEqual(self.state.read_bytes(), self.raw)
        with self.assertRaises(sv.Invalid):
            self.plan({"check-in":"0"*64})
        huge = self.old+b"x"*sv.LIMIT+b"\n"
        self.state.write_bytes(self.raw.replace(self.old,huge))
        self.assertFalse(self.plan({"check-in":sv.digest(huge)})[3])

    def test_legacy_mixed_repeated_and_next_volume(self):
        before = guard.check(self.root,"M0")
        self.assertEqual(before["decision"],"ALLOW")
        self.seal()
        self.assertEqual(sv.load(self.folder)[0], self.raw)
        self.assertEqual(before,guard.check(self.root,"M0"))
        self.assertFalse(self.plan()[3])
        self.assertIn(b"Original evidence",self.state.read_bytes())
        extra = b"## Second\n"+b"result\n"*100
        self.state.write_bytes(self.state.read_bytes()+extra)
        writer.stage(self.folder,self.plan({"second":sv.digest(extra)},adopt=False))
        self.assertEqual(sv.load(self.folder)[0],self.raw+extra)
        self.assertEqual(len(sv.load(self.folder)[1]),2)
        self.assertFalse(validator.inspect(self.root,["modules/test/STATE.md"])["findings"])
        self.assertEqual(before,guard.check(self.root,"M0"))
        current = self.state.read_bytes()
        first = current[current.index(b"## Check-in"):current.index(b"## Still open")]
        second = current[current.index(b"## Second"):]
        switched = current.replace(first,b"SWAP").replace(second,first).replace(b"SWAP",second)
        self.state.write_bytes(switched)
        with self.assertRaisesRegex(sv.Invalid,"cross-volume"):
            sv.load(self.folder)
        self.state.write_bytes(current)
        files = sorted(self.folder.glob("*.json"))
        files[1].write_bytes(files[0].read_bytes())
        self.assertEqual(guard.check(self.root,"M0")["decision"],"RECONCILE")

    def test_direct_and_reserved(self):
        self.seal()
        extra = b"## Uncited\n"+b"result\n"*100
        self.state.write_bytes(self.state.read_bytes()+extra)
        writer.stage(self.folder,self.plan({"uncited":sv.digest(extra)}, direct=["uncited"]))
        self.assertEqual(sv.load(self.folder)[0],self.raw+extra)
        self.assertNotIn(b"## Uncited", self.state.read_bytes())
        for name in ("Secrets", "credentials", "node_modules"):
            p = self.root/"modules"/name
            p.mkdir()
            (p/"STATE.md").write_bytes(b"MR1 bad")
            (p/"STATE-sealed-extra.md").touch()
            with self.assertRaises(sv.Invalid):
                sv.load(p)
        self.assertEqual(guard.check(self.root,"M0")["decision"],"ALLOW")

    def test_incomplete_damage_and_recovery(self):
        meta = self.seal()
        volume = meta.with_suffix(".md")
        content = volume.read_bytes()
        # The active writing area stays editable. Its sealed references must remain exact.
        active = self.state.read_bytes()
        for changed in (active[:-8], active+b"edit"):
            self.state.write_bytes(changed)
            self.assertEqual(guard.check(self.root,"M0")["decision"],"ALLOW")
        for broken in (active[20:], active.replace(b"Original evidence", b"Missing evidence")):
            self.state.write_bytes(broken)
            self.assertEqual(guard.check(self.root,"M0")["decision"],"RECONCILE")
        self.state.write_bytes(active)
        for p in (meta, volume):
            original = p.read_bytes()
            for broken in (original[:-8], original+b"edit"):
                p.write_bytes(broken)
                self.assertEqual(guard.check(self.root,"M0")["decision"],"RECONCILE")
                self.assertIn("History verification incomplete",dashboard.render(self.root))
            p.write_bytes(original)
        record = json.loads(meta.read_bytes())
        original = meta.read_bytes()
        record["path"] = "../escape.md"
        meta.write_bytes(sv.encode(record))
        with self.assertRaises(sv.Invalid):
            sv.load(self.folder)
        meta.write_bytes(original)
        extra = self.folder/"STATE-sealed-extra.md"
        extra.write_bytes(content)
        with self.assertRaises(sv.Invalid):
            sv.load(self.folder)
        extra.unlink()
        volume.unlink()
        self.assertEqual(guard.check(self.root,"M0")["decision"],"RECONCILE")
        volume.write_bytes(content)
        self.assertEqual(guard.check(self.root,"M0")["decision"],"ALLOW")
        (self.folder/"alias").hardlink_to(volume)
        self.assertEqual(guard.check(self.root,"M0")["decision"],"RECONCILE")

    def test_missing_adoption_and_interrupted_stage(self):
        with patch.object(sv,"committed",return_value={"test":{"STATE-sealed-000001-2026-12.md":"0"*40}}):
            self.assertEqual(guard.check(self.root,"M0")["decision"],"RECONCILE")
        plan = self.plan()
        self.state.write_bytes(self.raw+b"concurrent change")
        with self.assertRaises(sv.Invalid):
            writer.stage(self.folder,plan)
        self.assertFalse(list(self.folder.glob("*.json")))
        self.state.write_bytes(self.raw)
        for name,data in plan[3].items():
            (self.folder/name).write_bytes(data)
        self.assertEqual(guard.check(self.root,"M0")["decision"],"RECONCILE")
        self.assertEqual(self.state.read_bytes(),self.raw)
