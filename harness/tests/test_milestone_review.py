"""Synthetic milestone histories only. No network, model calls or application data."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

FILE = Path(__file__).resolve().parents[1] / "milestone_review_guard.py"
SPEC = importlib.util.spec_from_file_location("review_guard", FILE)
guard = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(guard)


class MilestoneTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.status = self.root / "STATUS.md"
        self.status.write_text("")
        self.rules = self.root / "PROJECT_RULES.md"
        self.configure()
        self.seq = 0
        self.event("baseline", "initial", "new")

    def configure(self, values=(5, 3, 10)):
        self.rules.write_text("".join(f"MILESTONE_REVIEW_{k} = {v}\n"
                                      for k, v in zip(guard.SETTINGS, values)))

    def event(self, kind, identity, *args, module="lead", anchor=None):
        path = self.root / "modules" / module / "STATE.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        name = f"event-{self.seq}"
        record = ["M0", self.seq, kind, identity, anchor or name, *args]
        with path.open("a", encoding="utf8") as handle:
            handle.write(f"## {name}\nEvidence\nMR1 {json.dumps(record)}\n")
        self.seq += 1
        return path

    def activity(self, category="build", advance="increment", result="done",
                 outcome="save", module="lead", identity=None, anchor=None):
        ident = identity or f"run/L{self.seq}"
        self.event("start", ident, category, outcome, module=module)
        self.event("finish", ident, result, advance, "AC1", module=module, anchor=anchor)

    def review(self, items=None):
        last = self.seq - 1
        name = f"review-{last}"
        self.event("start", name, "review", "M0")
        self.event("review", name, last, "independent", items or [])

    def check(self, verdict, **expected):
        result = guard.check(self.root, "M0")
        if "position" in result and "stale display" in result["reasons"]:
            self.status.write_text(result["position"] + "\n")
            result = guard.check(self.root, "M0")
        self.assertEqual(result["decision"], verdict, result)
        for key, value in expected.items():
            self.assertEqual(result[key], value)
        return result

    def outcome_view(self, *keys, known=()):
        # The reporting option must preserve every field of the unfiltered decision.
        ordinary = guard.check(self.root, "M0", known)
        report = guard.check(self.root, "M0", known, outcomes=keys)
        self.assertNotIn("outcome_activity", ordinary)
        view = report.pop("outcome_activity", None)
        self.assertEqual(report, ordinary)
        return view

    def test_outcome_groups_across_workers_modules_and_reviews(self):
        self.activity("plan", "decision", outcome="access", identity="manual-1")
        self.activity("build", "increment", outcome="package", module="second")
        self.event("start", "b", "backup", "access")
        self.event("finish", "b", "excluded", "none", "-")
        self.event("signal", "ask", "owner")
        self.review()
        self.activity("investigate", "none", "blocked", outcome="access", identity="run-2/L1")
        self.activity(outcome="access-other")
        self.check("ALLOW", total=4, reviews=1)
        view = self.outcome_view("access", "package", "access")
        self.assertEqual(view, dict(finishes=3, first_finish=2, last_finish=11,
                                    categories={"plan":1,"build":1,"investigate":1},
                                    results={"done":2,"blocked":1},
                                    advances={"decision":1,"increment":1,"none":1}))
        self.assertEqual(self.outcome_view("access")["finishes"], 2)
        self.assertEqual(self.outcome_view("access", "private_sentinel"),
                         {"unmatched_keys":1})
        self.assertIsNone(self.outcome_view("access", known=["unrecorded"]))
        self.status.write_text("MR-POS M0 0 0 0 0 0\n")
        self.assertIsNone(self.outcome_view("access"))

    def test_outcome_counts_interim_only_after_reconciliation(self):
        self.suspend()
        self.check("REVIEW", exception_only="once")
        self.assertEqual(self.outcome_view("outcome1"), {"unmatched_keys":1})
        self.event("interim", "once", "build", "outcome1")
        self.event("finish", "once", "failed", "none", "-")
        self.check("RECONCILE")
        self.assertIsNone(self.outcome_view("outcome1"))
        self.event("replace", "review2", "review1", "stopped")
        self.event("review", "review2", 3, "independent", [])
        self.check("ALLOW")
        view = self.outcome_view("outcome1")
        self.assertEqual(view["finishes"], 1)
        self.assertEqual(view["results"], {"failed":1})
        self.assertEqual(view["advances"], {"none":1})

    def test_outcome_cli_never_hides_review_or_echoes_unknown_key(self):
        self.activity("replan", "none")
        self.activity("replan", "none")
        self.check("REVIEW", reasons=["replanning"])
        before = {p:p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        for keys, expected in [(["save","save"], {"finishes":2}),
                               (["private_sentinel"], {"unmatched_keys":1})]:
            args = [s for key in keys for s in ("--outcome", key)]
            run = subprocess.run([sys.executable, "-B", str(FILE), "M0", *args],
                                 cwd=self.root, capture_output=True)
            self.assertEqual(run.returncode, 10, run.stderr)
            self.assertNotIn(b"private_sentinel", run.stdout+run.stderr)
            result = json.loads(run.stdout)
            self.assertEqual(result["reasons"], ["replanning"])
            self.assertLessEqual(expected.items(), result["outcome_activity"].items())
        self.assertEqual(before, {p:p.read_bytes() for p in self.root.rglob("*") if p.is_file()})

    def test_periodic_and_reuse(self):
        self.check("ALLOW", total=0)
        for i in range(1, 25):
            self.activity()
            if i in (10, 20):
                self.check("REVIEW", since=10, inline=False)
                self.review()
            else:
                self.check("ALLOW", inline=i in (5, 15))
                if i in (5, 15):
                    self.event("inline", f"check-{i}")
                    self.check("ALLOW", inline=False, since=5)
        self.check("ALLOW", total=24, reviews=2, since=4)

    def test_full_precedence_and_combined_reasons(self):
        self.configure((3, 3, 3))
        for result in ("failed", "blocked", "abandoned"):
            self.activity("investigate", "none", result)
        for reason in ("effort", "blocked", "owner", "exit"):
            self.event("signal", reason+"-1", reason)
        self.check("REVIEW", inline=False,
                   reasons=["blocked", "effort", "exit", "interval", "no-progress", "owner"])
        self.review()
        self.check("ALLOW", since=0, total=3, without_advance=0)

    def test_streak_cross_module_exclusions_and_restart(self):
        self.activity("plan", "none", identity="manual-1")
        for reason in guard.EXCLUSIONS:
            self.event("start", reason, reason, "setup")
            self.event("finish", reason, "excluded", "none", "-")
        self.activity("design", "none", module="second")
        self.check("ALLOW", total=2, without_advance=2)
        self.activity("plan", "none")
        self.check("REVIEW", total=3)
        run = subprocess.run([sys.executable, "-B", str(FILE), "M0", "--known", "manual-1"],
                             cwd=self.root, capture_output=True)
        self.assertEqual(run.returncode, 10)
        self.assertEqual(json.loads(run.stdout)["without_advance"], 3)
        self.assertEqual(guard.check(self.root, "M0", ["lost"])["decision"], "RECONCILE")

    def test_evidence_resets_streak_only(self):
        for advance in ("none", "none", "criterion", "none"):
            self.activity(advance=advance)
        self.check("ALLOW", since=4, without_advance=1)

    def test_replan_and_executable(self):
        self.activity("replan", "none")
        self.activity("replan", "executable")
        self.check("ALLOW")
        self.activity("replan", "none")
        self.activity("replan", "none")
        self.check("REVIEW", reasons=["replanning"])

    def test_pending_then_same_id_resumes(self):
        self.event("start", "manual-2", "plan", "save")
        self.check("RECONCILE")
        self.event("finish", "manual-2", "done", "output", "R1")
        self.check("ALLOW", total=1)
        self.activity(identity="manual-2")
        self.check("RECONCILE")

    def test_partial_review_and_wrong_boundary(self):
        self.event("signal", "user1", "owner")
        self.event("start", "r", "review", "M0")
        self.check("RECONCILE")
        self.event("review", "r", 0, "self", [])
        self.check("RECONCILE")

    def test_stale_display_and_new_milestone(self):
        self.check("ALLOW")
        self.activity()
        self.assertIn("stale display", guard.check(self.root, "M0")["reasons"])
        self.assertEqual(guard.check(self.root, "M1")["decision"], "RECONCILE")
        self.check("ALLOW", total=1)

    def test_duplicate_credit(self):
        self.activity()
        self.activity(anchor="event-2")
        self.check("RECONCILE")

    def test_nonconsecutive_review_evidence_reuse(self):
        self.event("signal", "first", "owner")
        self.review()
        first = self.check("ALLOW", reviews=1)["last_review"].split("#")[1]
        self.event("signal", "second", "owner")
        self.review()
        self.check("ALLOW", reviews=2)
        self.event("signal", "third", "owner")
        self.event("start", "repeat", "review", "M0")
        self.event("review", "repeat", self.seq - 2, "independent", [], anchor=first)
        self.check("RECONCILE", reasons=["stale review evidence"])

    def test_unknown_anchor(self):
        self.activity(anchor="missing")
        self.check("RECONCILE")

    def test_duplicate_sequence(self):
        self.seq = 0
        self.event("signal", "user", "owner", module="second")
        self.check("RECONCILE")

    def test_gap(self):
        self.seq += 1
        self.event("signal", "user", "owner")
        self.check("RECONCILE")

    def test_bypass_inline(self):
        for _ in range(6):
            self.activity()
        self.check("RECONCILE")

    def test_bypass_review(self):
        self.event("signal", "g1", "blocked")
        self.activity()
        self.check("RECONCILE")

    def test_settings(self):
        for args in ((3, 3, 10), (0, 1, 5), (1, "x", 5)):
            self.configure(args)
            self.check("RECONCILE")
        self.configure((5, 3, 5))
        for _ in range(5):
            self.activity()
        self.check("REVIEW", inline=False)

    def test_replacement_is_bound_to_the_interrupted_review(self):
        self.activity()
        self.event("signal", "urgent", "owner")
        self.event("start", "first", "review", "M0")
        self.check("RECONCILE")
        self.event("replace", "second", "first", "stopped")
        self.check("REVIEW", recovery_only="second", cutoff=3, total=1, reviews=0)
        self.event("review", "second", 3, "independent", [])
        self.check("ALLOW", reviews=1, total=1)
        self.assertEqual(guard.check(self.root, "M0", ["first", "second"])["decision"], "ALLOW")

    def test_replacement_cannot_bypass_interruption_or_cutoff(self):
        self.event("signal", "urgent", "owner")
        self.event("start", "first", "review", "M0")
        self.event("replace", "second", "first", "stopped")
        self.event("review", "second", 2, "independent", [])
        self.check("RECONCILE", reasons=["invalid review boundary"])

    def test_unconfirmed_stop_never_replaces(self):
        self.event("signal", "urgent", "owner")
        self.event("start", "first", "review", "M0")
        self.event("replace", "second", "first", "unknown")
        self.check("RECONCILE", reasons=["invalid review replacement"])

    def test_cannot_replace_delivery(self):
        self.event("start", "first", "build", "demo")
        self.event("replace", "second", "first", "stopped")
        self.check("RECONCILE", reasons=["invalid review replacement"])

    def suspend(self):
        self.activity(advance="none")
        self.event("signal", "change", "effort")
        self.event("start", "review1", "review", "M0")
        self.event("exception", "once", "review1", "stopped", "DB-201", "outcome1", "first-stop")

    def test_owner_exception_keeps_prior_review_and_later_counts(self):
        self.suspend()
        self.check("REVIEW", exception_only="once", cutoff=3, total=1, reviews=0)
        self.event("interim", "once", "build", "outcome1")
        self.check("RECONCILE")
        self.event("finish", "once", "done", "none", "-")
        self.check("RECONCILE", total=2, since=2, without_advance=2, reviews=0)
        self.event("replace", "review2", "review1", "stopped")
        self.check("REVIEW", recovery_only="review2", cutoff=3)
        self.event("review", "review2", 3, "independent", [])
        self.check("ALLOW", total=2, since=1, without_advance=1, reviews=1)
        self.assertEqual(guard.check(self.root,"M0",["review1","once","review2"])["decision"],"ALLOW")

    def test_exception_refuses_wrong_scope_and_delivery(self):
        self.suspend()
        self.event("interim", "once", "build", "different")
        self.check("RECONCILE", reasons=["exception scope mismatch"])

    def test_owner_cannot_grant_credit_by_exception(self):
        self.suspend()
        self.event("interim", "once", "test", "outcome1")
        self.event("finish", "once", "done", "increment", "AC1")
        self.check("RECONCILE", reasons=["exception cannot grant credit"])

    def test_exception_cannot_bypass_return(self):
        self.suspend()
        self.event("interim", "once", "test", "outcome1")
        self.event("finish", "once", "failed", "none", "-")
        self.event("start", "other", "plan", "outcome1")
        self.check("RECONCILE", reasons=["review return required"])

    def test_exception_cancellation_preserves_attempts(self):
        self.suspend()
        self.event("cancel", "once", "unused")
        self.check("RECONCILE", total=1, reviews=0)
        self.event("replace", "review2", "review1", "stopped")
        self.event("review", "review2", 3, "independent", [])
        self.check("ALLOW", since=0, total=1)

    def test_interim_replan_survives_review_of_earlier_cutoff(self):
        self.suspend()
        self.event("interim", "once", "replan", "outcome1")
        self.event("finish", "once", "blocked", "none", "-")
        self.event("replace", "review2", "review1", "stopped")
        self.event("review", "review2", 3, "independent", [])
        self.activity("replan", "none", outcome="outcome1")
        self.check("REVIEW", reasons=["replanning"], total=3, without_advance=2)

    def test_interim_cannot_be_cancelled_after_entry(self):
        self.suspend()
        self.event("interim", "once", "test", "outcome1")
        self.event("cancel", "once", "unused")
        self.check("RECONCILE", reasons=["exception scope mismatch"])

    def test_no_exception_without_decision_and_confirmed_stop(self):
        self.event("signal", "urgent", "owner")
        self.event("start", "first", "review", "M0")
        self.event("exception", "once", "first", "unknown", "none", "task", "end")
        self.check("RECONCILE", reasons=["invalid owner exception"])

    def test_intervals_apply_at_recorded_boundaries(self):
        for _ in range(5):
            self.activity()
        self.event("inline", "fifth")
        self.event("intervals", "DB-301", "5", "3", "10", "4", "3", "8")
        self.check("RECONCILE")
        self.configure((4,3,8))
        self.check("ALLOW", total=5, since=5, inline=False)
        self.activity()
        self.event("intervals", "DB-302", "4", "3", "8", "2", "3", "8")
        self.configure((2,3,8))
        self.check("ALLOW", since=6, inline=False)
        self.activity()
        self.activity()
        self.check("REVIEW", total=8, reasons=["interval"])

    def test_unknown_history_and_pending_checks_block_interval_change(self):
        self.event("intervals", "DB-310", "unknown", "3", "10", "5", "3", "10")
        self.check("RECONCILE", reasons=["unknown interval history"])

    def test_settings_cannot_cancel_an_existing_review(self):
        self.event("signal", "blocked1", "blocked")
        self.event("intervals", "DB-311", "5", "3", "10", "4", "3", "8")
        self.configure((4,3,8))
        self.check("RECONCILE", reasons=["unsafe interval boundary"])

    def test_quality_dispositions_and_deferred_deadline(self):
        items = [dict({"class": k, "obligation": "R-"+k}, **{f: "proof-A" for f in fields})
                 for k, fields in guard.QUALITY.items()]
        self.event("signal", "r1", "owner")
        self.review(items)
        self.check("ALLOW", reviews=1)
        self.event("signal", "r2", "owner")
        next(i for i in items if i["class"] == "premature")["due"] = "later"
        self.review(items)
        self.check("RECONCILE")

    def test_missing_proof_and_attempted_waiver(self):
        for item in [{"class": "covered"}, {"class": "essential", "why": "uncertain", "drop": "yes"},
                     {"class": "premature", "due": "later"}, {"class": "scope-reduction"},
                     {"class": "simplifiable", "alternative": "sample"}, {"class": "unnecessary"}]:
            with self.assertRaises(guard.Gap):
                guard.quality([dict(item, obligation="security")], {})

    def test_invalid_record_and_fenced_example(self):
        p = self.event("signal", "s1", "owner")
        with p.open("a") as f:
            f.write("~~~\nMR1 broken\n~~~\n")
        self.check("REVIEW")
        with p.open("a") as f:
            f.write("MR1 broken\n")
        self.check("RECONCILE")

    def test_hardlink_and_private_path(self):
        private = self.root / "modules/.local"
        private.mkdir()
        (private / "STATE.md").write_text("MR1 broken")
        self.check("ALLOW")
        os.link(self.rules, self.root / "other")
        self.check("RECONCILE")
        result = guard.check(self.root, "M0")
        self.assertEqual(result["reasons"], ["multiple hard links"])
        self.assertEqual(result["record"], "PROJECT_RULES.md")
        self.assertNotIn("other", json.dumps(result))

    def test_module_link_is_identified_without_exposing_alias(self):
        record = self.root / "modules/lead/STATE.md"
        os.link(record, self.root / "sensitive_alias")
        result = guard.check(self.root, "M0")
        self.assertEqual(result["decision"], "RECONCILE")
        self.assertEqual(result["record"], "modules/lead/STATE.md")
        self.assertNotIn("sensitive_alias", json.dumps(result))

    def test_reparse_rejected_even_without_symlink_privilege(self):
        from types import SimpleNamespace
        from unittest.mock import patch
        fake = SimpleNamespace(st_file_attributes=guard.stat.FILE_ATTRIBUTE_REPARSE_POINT)
        with patch.object(Path, "lstat", return_value=fake):
            self.check("RECONCILE", reasons=["linked path"])

    def test_owner_fresh_review_after_consumed_signal(self):
        self.event("signal", "request-1", "owner")
        self.review()
        self.check("ALLOW")
        self.event("signal", "request-2", "owner")
        self.check("REVIEW", reasons=["owner"])

    def test_reuse_and_trigger_on_next_milestone(self):
        self.activity()
        self.event("signal", "exit-1", "exit")
        self.review()
        self.check("ALLOW", since=0, total=1)
        with (self.root / "modules/lead/STATE.md").open("a") as out:
            out.write('## next\nMR1 ["M1",0,"baseline","first","next","new"]\n')
        self.status.write_text("MR-POS M1 0 0 0 0 0")
        self.assertEqual(guard.check(self.root, "M1")["total"], 0)
        self.assertEqual(guard.check(self.root, "M0")["decision"], "RECONCILE")

    def test_linked_directory(self):
        try:
            (self.root / "modules/link").symlink_to(self.root, target_is_directory=True)
        except OSError:
            self.skipTest("Host cannot create symlinks")
        self.check("RECONCILE")


if __name__ == "__main__":
    unittest.main()
