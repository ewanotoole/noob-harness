"""Small, isolated file trees. No network or project code execution."""
import json
from pathlib import Path
import sys
import tempfile
import subprocess
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from harness import compatibility as c


class Compatibility(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.source = Path(tmp.name)/"starter"
        self.app = Path(tmp.name)/"app"
        for root in (self.source, self.app):
            for name in ("harness","templates",".agents/skills/review","docs/harness"):
                (root/name).mkdir(parents=True)
            for path in c.ROOT_FILES:
                (root/path).write_bytes(b"shared\n")
            (root/"SETUP_CHECK.md").write_bytes(b"**1 skills:**\n")
            (root/"ORCHESTRATION_BOLT-ON.md").write_bytes(b"# Runner\n\nVersion 1.0 test\n")
            (root/"harness/CHANGELOG.md").write_bytes(b"# Changes\n\n## 1.68 release\n")
            (root/".agents/skills/review/SKILL.md").write_bytes(b"---\nname: review\n---\n")
            (root/"templates/item.md").write_bytes(b"1\n")
        (self.source/"README.md").write_bytes(b"# Guide\n\nHarness revision: **1.68**\n")
        (self.source/"PROJECT_RULES.md").write_bytes(b"Auto Build 1.0 / harness 1.68 included\n")
        for name in ("INSTALLATION.md","HARNESS_GUIDE.md"):
            (self.app/"docs/harness"/name).write_bytes(b"# Title\n\n**Example 1.68 / Auto Build 1.0**\n")
        (self.app/"AGENTS.md").write_bytes(b"Adaptation\n")
        self.pin(self.source)
        self.pin(self.app)

    def pin(self, root):
        config = dict(format=1, profile="starter" if root==self.source else "installed",
                      version="1.68", auto_build="1.0",files=c.inventory(root),adaptations={})
        if root == self.app:
            config["adaptations"]["AGENTS.md"] = dict(reason="Local recovery",
                                                       upstream=c.inventory(self.source)["AGENTS.md"])
        (root/c.MANIFEST).write_text(json.dumps(config), encoding="utf8")

    def test_normalisation_adaptation_and_no_writes(self):
        (self.app/"templates/item.md").write_bytes(b"1\r\n")
        before = {p:p.read_bytes() for p in self.app.rglob("*") if p.is_file()}
        self.assertEqual(c.compare(self.app, self.source)[1], 0)
        self.assertEqual(c.compare(self.source, self.app)[1], 0)
        self.assertEqual(before,{p:p.read_bytes() for p in self.app.rglob("*") if p.is_file()})
        (self.app/"AGENTS.md").write_bytes(b"silent change")
        self.assertEqual(c.compare(self.app)[1], 1)

    def test_stale_upstream_and_missing_skill(self):
        (self.source/"AGENTS.md").write_bytes(b"new upstream")
        self.pin(self.source)
        result, code = c.compare(self.app,self.source)
        self.assertEqual(code,1)
        self.assertIn("AGENTS.md",result["unmatched"])
        skill = ".agents/skills/review/SKILL.md"
        (self.app/skill).unlink()
        self.assertIn(skill,c.compare(self.app)[0]["local"]["drift"])

    def test_extra_and_changed_shared_files(self):
        (self.app/"harness/extra.py").write_bytes(b"")
        self.assertEqual(c.compare(self.app)[1],1)
        self.pin(self.app)
        self.assertEqual(c.compare(self.app,self.source)[1],1)

    def test_labels_and_route(self):
        (self.app/"docs/harness/INSTALLATION.md").write_text("# App\n\n**Example 1.67 / Auto Build 1.0**\n")
        self.assertEqual(c.compare(self.app)[1],1)
        (self.source/".agents/skills/review/SKILL.md").write_bytes(b"---\nname: broken\n---\n")
        self.pin(self.source)
        self.assertEqual(c.compare(self.source)[1],1)

    def test_valid_versions_can_still_disagree(self):
        for name in ("README.md", "PROJECT_RULES.md", "harness/CHANGELOG.md"):
            p = self.source/name
            p.write_bytes(p.read_bytes().replace(b"1.68", b"1.69"))
        self.pin(self.source)
        p = self.source/c.MANIFEST
        data = json.loads(p.read_bytes())
        data["version"] = "1.69"
        p.write_text(json.dumps(data), encoding="utf8")
        self.assertEqual(c.compare(self.source)[1], 0)
        report, code = c.compare(self.app, self.source)
        self.assertEqual(code, 1)
        self.assertTrue(report["version_mismatch"])
        p.write_text("invalid", encoding="utf8")
        result = subprocess.run([sys.executable, "-B", c.__file__], cwd=self.source, capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertIn("error", json.loads(result.stdout))

    def test_committed_ignores_working_edits_and_reports_revision(self):
        for root in (self.app, self.source):
            def git(*args):
                return subprocess.check_output(["git", "--no-optional-locks", "-c", "core.autocrlf=false",
                    "-c", "core.hooksPath=disabled", "-c", "commit.gpgsign=false",
                    "-c", "user.name=Fixture", "-c", "user.email=fixture@localhost", *args], cwd=root, env=c.git_env())
            git("init", "-q")
            git("add", "--", ".")
            git("commit", "-qm", "Fixture")
        (self.app/"templates/item.md").write_bytes(b"new")
        self.assertEqual(c.compare(self.app, self.source)[1],1)
        with patch.dict(c.os.environ, GIT_DIR=str(self.app/".git"), GIT_WORK_TREE=str(self.app),
                        GIT_INDEX_FILE=str(self.app/"other-index")):
            self.assertNotIn("GIT_INDEX_FILE", c.git_env())
            result, code = c.compare(self.app, self.source, commits=True)
        self.assertNotEqual(result["local"]["commit"],result["peer"]["commit"])
        self.assertEqual(code,0)
        self.assertEqual(result["peer"]["commit"], git("rev-parse","HEAD").decode().strip())

    def test_missing_inputs_and_unsafe_link(self):
        with self.assertRaises(ValueError):
            c.compare(self.app,self.app)
        (self.app/"outside").hardlink_to(self.app/"AGENTS.md")
        with self.assertRaises(ValueError):
            c.compare(self.app)
        (self.source/c.MANIFEST).write_bytes(b'{"version":1,"version":2}')
        with self.assertRaises(ValueError):
            c.compare(self.source)
