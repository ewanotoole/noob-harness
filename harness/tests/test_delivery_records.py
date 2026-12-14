"""Fictional plans, evidence and progress. No server or product data."""
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import dashboard
from harness import validate_records as records


class DeliveryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / 'modules/example').mkdir(parents=True)
        self.plan = 'modules/example/IMPLEMENTATION_PLAN.md'
        self.nav = '# Trial\n## Plan navigation (plans with a task ledger)\n[Scope](#first)\n## First\n'
        self.base = ('| ID | Outcome (observable) | Depends on | Status | Evidence |\n'
                     '|---|---|---|---|---|\n| T1 | Save | None | Done | [OK](#first) |\n'
                     '| TC | Review | All | Ready | |\n')

    def inspect(self, text):
        (self.root / self.plan).write_text(text, encoding='utf8')
        return records.inspect(self.root, [self.plan])

    def test_local_all_and_reused_ids(self):
        result = self.inspect(self.nav + self.base + '\n## Next\n' + self.base)
        self.assertEqual(result['coverage'][0]['task_rows'], 4)
        self.assertEqual(result['findings'], [])

    def test_alternate_headings_and_real_cycle(self):
        text = self.base.replace('ID', 'Task').replace('Depends on', 'Dependencies')
        result = self.inspect(self.nav + text.replace('None', 'TC'))
        self.assertEqual(result['coverage'][0]['task_rows'], 2)
        self.assertEqual(sum(f['code'] == 'dependency-cycle' for f in result['findings']), 2)

    def test_requirements_and_defect_tables_are_not_task_ledgers(self):
        source = 'templates/REQUIREMENTS.md'
        copy = self.root / source
        copy.parent.mkdir()
        copy.write_bytes((ROOT / source).read_bytes())
        body = copy.read_text(encoding='utf8')
        self.assertIn('| ID | Requirement |', body)
        copy.write_text(body + '\n| ID | Severity | Status |\n|---|---|---|\n| D1 | Low | Open |\n',
                        encoding='utf8')
        report = records.inspect(self.root, [source])
        self.assertEqual(report['coverage'][0]['task_rows'], 0)
        self.assertEqual(report['findings'], [])
        # A real task table with an unknown dependency column still requires review.
        plan = self.inspect(self.nav + self.base.replace('Depends on', 'Unrecognised'))
        self.assertIn('unparsed-dependencies', {item['code'] for item in plan['findings']})

    def test_missing_outcome_and_skipped_rows(self):
        result = self.inspect(self.nav + self.base.replace('Save', '') + '| Unparsed | |\n')
        self.assertEqual({f['code'] for f in result['findings']}, {'missing-outcome','unsupported-row'})

    def test_dashboard_scope_review_and_incomplete_requirements(self):
        old = self.base.replace('TC', 'Intake TC').replace('Outcome (observable)', 'Outcome and checks')
        active = old.replace('Save', 'Restore').replace('ID', 'Task').replace('Depends on', 'Dependency')
        self.inspect(self.nav + '<!-- ledger: historical -->\n' + old + '\n## Now\n'
                     '<!-- ledger: active -->\n' + active + '| Unparsed | |\n')
        (self.root / 'dashboard.html').write_text('<!-- dashboard --><!-- /dashboard -->')
        (self.root / 'docs/requirements').mkdir(parents=True)
        (self.root / 'docs/requirements/REQUIREMENTS.md').write_text('FR-001 described only in prose.')
        html = dashboard.render(self.root)
        self.assertIn('Active build tasks</h3><b>1 / 1', html)
        for label in ('Save', 'Restore', 'Historical', 'Completion review', '1 unparsed', 'prose'):
            self.assertIn(label, html)

    def test_growth_advisory_and_bound(self):
        with patch.object(records, 'LIMIT', 1024):
            for size, count in [(767,0),(768,1),(1024,1)]:
                data = self.inspect('#' * size)
                self.assertEqual(data['findings'], [])
                self.assertEqual(len(data['advisories']), count)
            self.assertEqual(self.inspect('#'*1025)['findings'][0]['level'], 'incomplete')

    def test_history_forwarder_and_broken_destination(self):
        folder = self.root/'modules/example'
        history = folder/'STATE-history-2026-11.md'
        history.write_text('## Verified\nProof')
        (folder/'STATE.md').write_text('# State\n## Current obligations\nNone\n'
            '## Verified\n[Original](STATE-history-2026-11.md#verified)')
        selected = ['modules/example/STATE.md', self.plan]
        (self.root/self.plan).write_text('[old citation](STATE.md#verified)')
        self.assertEqual(records.inspect(self.root,selected)['findings'], [])
        history.write_text('## Wrong')
        self.assertEqual(records.inspect(self.root,selected)['findings'][0]['code'], 'missing-anchor')
