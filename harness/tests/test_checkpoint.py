"""Fictional checkpoint fixture. No network, private receipt or application execution."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / 'checkpoint.py'


class CheckpointTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.git('init', '-q', '-b', 'main')
        (self.root / 'modules/example').mkdir(parents=True)
        (self.root / 'PROJECT_RULES.md').write_text(
            'MILESTONE_REVIEW_ACTIVITY_INTERVAL = 5\nMILESTONE_REVIEW_NO_PROGRESS_INTERVAL = 3\n'
            'MILESTONE_REVIEW_FULL_INTERVAL = 10\n')
        self.state = self.root / 'modules/example/STATE.md'
        self.state.write_text('# Module\n## Current obligations\n[Baseline](#first)\n'
                              '## First\nMR1 ["M0",0,"baseline","begin","first","new"]\n')
        (self.root / 'STATUS.md').write_text('MR-POS M0 0 0 0 0 0\n')
        self.git('add', '--', 'modules', 'PROJECT_RULES.md', 'STATUS.md')
        self.git('commit', '-qm', 'Fixture')
        self.base = self.git('rev-parse', 'HEAD').strip()

    def git(self, *args):
        return subprocess.check_output(['git', '--no-optional-locks', '-c', 'user.name=Fixture',
            '-c', 'user.email=fixture@localhost', '-c', 'commit.gpgsign=false',
            '-c', 'core.hooksPath=disabled', '-c', 'core.autocrlf=false', *args],
            cwd=self.root, text=True, stderr=subprocess.PIPE)

    def cli(self, expected, *args):
        result = subprocess.run([sys.executable, '-B', str(SCRIPT), 'M0', 'modules/example/STATE.md', *args],
                                cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, expected, result.stderr)
        self.assertNotIn('private_sentinel', result.stdout + result.stderr)
        return json.loads(result.stdout)

    def test_scoped_read_only_snapshot(self):
        before = {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        report = self.cli(0, '--base', self.base, '--recovered', self.base)
        self.assertEqual(report['milestone']['decision'], 'ALLOW')
        self.assertEqual(report['git']['head'], self.base)
        self.assertEqual(report['git']['recovery_comparison'], 'same-commit')
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob('*') if p.is_file()})

    def test_changed_files_and_intervening_commits(self):
        for i in range(2):
            self.state.write_text(self.state.read_text() + f'Check {i}\n')
            self.git('commit', '-am', f'Update {i}', '-q')
        self.state.write_text(self.state.read_text() + '[Missing](unknown.md)\n')
        (self.root/'private_sentinel').write_text('private_sentinel')
        r = self.cli(1, '--base', self.base, '--recovered', self.base)
        self.assertEqual(r['git']['commits_since_base'], 2)
        self.assertEqual(r['git']['selected']['modules/example/STATE.md']['commits'], 2)
        self.assertEqual(r['git']['unstaged'], 1)
        self.assertEqual(r['git']['untracked'], 1)
        self.assertEqual(r['git']['recovery_comparison'], 'different-commit')
        self.assertEqual(r['records']['findings'], {'missing-target': 1})

    def test_milestone_block_and_incomplete_records(self):
        report = self.cli(2, '--known', 'missing')
        self.assertEqual(report['milestone']['decision'], 'RECONCILE')
        self.assertEqual(self.cli(2, 'missing.md')['records']['incomplete'], 1)

    def test_invalid_inputs_no_disclosure(self):
        for args in [('--base', 'HEAD'), ('--recovered','0'*40), ('../private_sentinel.md',),
                     ('.local/private_sentinel.md',), ('file.py',)]:
            with self.subTest(args=args):
                self.assertIn('error', self.cli(2,*args))

    def test_unavailable_selection_is_actionable_without_echo(self):
        import os
        alias = self.root / 'private_sentinel.md'
        os.link(self.state, alias)
        before = self.state.read_bytes()
        report = self.cli(2)
        self.assertEqual(report['code'], 'record-links')
        self.assertEqual(report['record_number'], 1)
        self.assertIn('link', report['error'])
        self.assertEqual(self.state.stat().st_nlink, 2)
        self.assertEqual(alias.read_bytes(), before)
        self.assertNotIn('git', report)

    def test_errors_distinguish_path_and_revision(self):
        for path in ('../private_sentinel.md', '.local/private_sentinel.md', 'file.py'):
            with self.subTest(path=path):
                result = self.cli(2, path)
                self.assertEqual(result['code'], 'record-selection')
                self.assertEqual(result['record_number'], 2)
        self.assertEqual(self.cli(2, '--base', 'private_sentinel')['code'], 'revision')
        self.assertEqual(self.cli(2, '--recovered', '0' * 40)['code'], 'revision')

    def test_review_due_requires_action(self):
        self.state.write_text(self.state.read_text() + 'MR1 ["M0",1,"signal","a","first","effort"]\n')
        (self.root/'STATUS.md').write_text('MR-POS M0 1 0 0 0 0\n')
        self.assertEqual(self.cli(1)['milestone']['decision'], 'REVIEW')
