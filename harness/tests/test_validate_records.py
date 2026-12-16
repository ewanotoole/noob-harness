import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SPEC = importlib.util.spec_from_file_location('validator', Path(__file__).parents[1] / 'validate_records.py')
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class RecordChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def put(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding='utf-8')

    def codes(self, text, name='plan.md'):
        self.put(name, text)
        return {f['code'] for f in validator.inspect(self.root, [name])['findings']}

    def test_navigation_bytes_distinguish_growth_from_history(self):
        name = 'modules/sample/STATE.md'
        self.put(name, '')
        index = '## Current obligations\r\n[Résumé](#open)\r\n```\r\n## Example\r\n```\r\n'
        def read(block, tail):
            data = ('# State\r\n' + block + '## Open\n' + tail).encode('utf-8-sig')
            (self.root / name).write_bytes(data)
            return validator.inspect(self.root, [name])['coverage'][0]
        first = read(index, 'First')
        self.assertEqual(first['index_bytes'], len(index.encode('utf-8')))
        self.assertEqual(first['index_links'], 1)
        self.assertEqual(read(index, 'More history')['index_bytes'], first['index_bytes'])
        self.assertGreater(read(index + 'Repeated detail\n', '')['index_bytes'], first['index_bytes'])
        self.assertIsNone(read('', 'Missing index')['index_bytes'])

    def test_resumption_drift_is_scoped_to_current_records(self):
        action = "- **Single next action:** Follow the approved plan.\n"
        self.assertIn('duplicate-next-action', self.codes(action * 2, 'STATUS.md'))
        self.assertIn('copied-next-action', self.codes(action, 'HANDOVER.md'))
        self.assertFalse(self.codes(action, 'STATUS.md'))
        self.assertFalse(self.codes(action * 2, 'modules/example/REPORT.md'))
        self.assertFalse(self.codes("~~~\n" + action + "~~~", 'HANDOVER.md'))
        counts = "Two delivery finishes since recovery.\nOne later delivery finish and notes local."
        self.assertIn('review-recovery-count', self.codes(counts, 'HANDOVER.md'))
        self.assertFalse(self.codes("See current recovery in STATUS.", 'HANDOVER.md'))
        self.assertEqual(self.codes(counts + '\n' + action, 'HANDOVER.md'),
                         {'review-recovery-count', 'copied-next-action'})

    def test_separate_current_navigation_from_historical_growth(self):
        name = 'modules/example/STATE.md'
        body = '# Example\n## Current obligations\n[Evidence](#first)\n## First\n'
        for extra in ('', '[Earlier](#first)\n' * 50):
            self.put(name, body + extra)
            report = validator.inspect(self.root, [name])
            self.assertFalse(report['findings'])
            item = report['coverage'][0]
            self.assertEqual(item['index_links'], 1)
            self.assertEqual(item['bytes'], (self.root / name).stat().st_size)

    def test_navigation_location_and_exclusions(self):
        for path in ('ROADMAP.md', 'TESTING_STRATEGY.md', 'docs/requirements/REQUIREMENTS.md',
                     'modules/m/SPEC.md', 'modules/m/STATE.md'):
            self.assertIn('missing-navigation', self.codes('# Title\n~~~\n## Subject navigation\n~~~', path))
        self.assertFalse(self.codes('# Snapshot', 'docs/decisions/STATE.md'))
        self.assertFalse(self.codes('# Handoff', 'modules/m/IMPLEMENTATION_PLAN.md'))
        self.assertFalse(self.codes('# Intro\n## Current obligations\nNone, closed.', 'modules/m/STATE.md'))
        self.assertFalse(self.codes('# A\n[Scope](#a) [Design](#a) [Owner](#a) [Risks](#a)', 'modules/m/SPEC.md'))
        index = '## Testing navigation\n[Checks](#checks)\n'
        self.assertFalse(self.codes('# Tests\nIntro\n' + index + '## Checks', 'TESTING_STRATEGY.md'))
        self.assertEqual({'displaced-navigation'}, self.codes('## Checks\n' + index, 'TESTING_STRATEGY.md'))
        self.assertIn('empty-navigation', self.codes('## Testing navigation\n## Checks', 'TESTING_STRATEGY.md'))
        self.assertIn('duplicate-navigation', self.codes(index * 2 + '## Checks', 'TESTING_STRATEGY.md'))

    def test_ledger_navigation_even_when_anchor_exists(self):
        path = 'modules/m/IMPLEMENTATION_PLAN.md'
        ledger = '\n## Ledger\n| ID | Status | Depends on |\n|---|---|---|\n| X | Ready | None |'
        self.assertIn('missing-navigation', self.codes(ledger, path))
        self.assertIn('missing-navigation', self.codes(ledger.replace('ID', 'Task').replace('Depends on', 'Dependency'), path))
        nav = '## Plan navigation\n- **Current card:** [Task](#task)\n## Task'
        self.assertFalse(self.codes(nav + ledger, path))
        intro = 'The handoffs below are historical.\n'
        self.assertEqual({'review-current-pointer'}, self.codes(intro + nav + ledger, path))
        self.assertFalse(self.codes(intro + nav.replace('[Task]', 'None. [Task]') + ledger, path))
        self.assertIn('review-current-pointer', self.codes(nav.replace('#task', '#retired').replace('## Task', '## Retired') + ledger, path))


    def test_clean_links_duplicate_headings_and_reference(self):
        self.put('target.md', '# Title\n## Again\n## Again\n<a id="explicit"></a>')
        self.assertEqual(set(), self.codes('[a](target.md#again-1) [b](target.md#explicit) [c][ref]\n[ref]: target.md#title'))

    def test_missing_file_and_anchor(self):
        self.put('target.md', '# Title')
        self.assertEqual({'missing-target', 'missing-anchor'}, self.codes('[a](absent.md) [b](target.md#absent)'))

    def test_fenced_and_inline_examples_ignored(self):
        self.assertEqual(set(), self.codes('```md\n[a](absent.md)\n```\n`[b](absent.md)`'))

    def test_reference_definition_missing(self):
        self.assertIn('missing-reference', self.codes('[a][absent]'))

    def test_malformed_url_reports_incomplete(self):
        self.assertIn('malformed-link', self.codes('[a](http://[bad)'))

    def test_private_and_outside_links_not_read(self):
        self.put('.local/private.md', '# Secret')
        self.assertEqual({'excluded-link'}, self.codes('[a](.local/private.md) [b](../outside.md)'))

    def test_absolute_record_and_missing_input_incomplete(self):
        result = validator.inspect(self.root, [str(self.root / 'missing.md'), 'absent.md'])
        self.assertEqual(2, len(result['findings']))
        self.assertTrue(all(f['level'] == 'incomplete' for f in result['findings']))

    def test_symlink_not_followed(self):
        self.put('target.md', '# Target')
        try:
            (self.root / 'link.md').symlink_to(self.root / 'target.md')
        except OSError:
            self.skipTest('Host cannot create symlinks')
        self.assertEqual({'excluded-link'}, self.codes('[a](link.md)'))

    def test_ledger_criteria_evidence_and_dependencies(self):
        text = '| ID | Criteria advanced | Depends on | Status |\n|---|---|---|---|\n| T1 | | T2 | Done |\n| T2 | R1 | T1 | Ready |\n| T3 | R2 | Missing | Outline |'
        self.assertEqual({'missing-criteria', 'evidence-review', 'dependency-status', 'dependency-cycle', 'unknown-dependency'}, self.codes(text))

    def test_clean_ledger_evidence(self):
        self.put('STATE.md', '# Evidence')
        text = '| ID | Criteria advanced | Depends on | Status | Evidence |\n|---|---|---|---|---|\n| T1 | R1 | None | Done | [result](STATE.md#evidence) |\n| TC | All | All | Ready | |'
        self.assertEqual(set(), self.codes(text))

    def test_duplicate_task(self):
        self.assertIn('duplicate-task', self.codes('| ID | Depends on | Status |\n|---|---|---|\n| T1 | | Outline |\n| T1 | | Outline |'))

    def test_inline_code_task_ids_are_checked(self):
        result = self.codes('| ID | Depends on | Status |\n|---|---|---|\n| `T1` | `Missing` | `Done` |')
        self.assertEqual({'unknown-dependency', 'evidence-review'}, result)

    def test_inline_code_heading_anchor(self):
        self.put('target.md', '# Using `T1` safely')
        self.assertEqual(set(), self.codes('[a](target.md#using-t1-safely)'))

    def test_code_formatted_link_labels_and_empty_labels(self):
        self.assertEqual({'missing-target'}, self.codes('[`STATE.md`](missing.md) [](missing.md)'))
        self.put('STATE.md', '# Evidence')
        text = '| ID | Depends on | Status | Evidence |\n|---|---|---|---|\n| `T1` | None | Done | [`result`](STATE.md#evidence) |'
        self.assertEqual(set(), self.codes(text))
        self.assertEqual(set(), self.codes('[`result`][]\n[result]: STATE.md#evidence'))

    def test_linked_records_anchors_and_fingerprints_are_incomplete(self):
        self.put('shared.md', '# private_sentinel')
        alias = self.root / 'private_alias'
        alias.hardlink_to(self.root / 'shared.md')
        ref = '[link](shared.md#private_sentinel)\n<!-- harness-evidence ' + json.dumps(
            {'files': {'shared.md': '0' * 64}}) + ' -->'
        self.put('summary.md', ref)
        result = validator.inspect(self.root, ['shared.md', 'summary.md'])
        self.assertEqual([f['code'] for f in result['findings']], ['record-links'] * 3)
        self.assertTrue(all(f['level'] == 'incomplete' for f in result['findings']))
        self.assertEqual(result['coverage'][0]['fingerprints'], 0)
        self.assertNotIn('private_', json.dumps(result))
        self.assertEqual(alias.stat().st_nlink, 2)
        self.assertEqual(alias.read_text(), '# private_sentinel')

    def test_opened_file_is_rechecked_for_extra_links(self):
        from types import SimpleNamespace
        self.put('record.md', '# Example')
        fake = SimpleNamespace(st_mode=(self.root/'record.md').stat().st_mode, st_nlink=2)
        with patch.object(validator.os, 'fstat', return_value=fake):
            result = validator.inspect(self.root, ['record.md'])
        self.assertEqual(result['findings'][0]['code'], 'record-links')

    def test_nonregular_record_is_rejected_before_read(self):
        self.put('record.md', '# Text')
        with patch.object(Path, 'is_file', return_value=False), patch.object(Path, 'read_text') as read:
            result = validator.inspect(self.root, ['record.md'])
            self.assertEqual('unreadable-record', result['findings'][0]['code'])
            read.assert_not_called()

    def test_oversized_record_and_fingerprint_are_incomplete(self):
        self.put('large.md', 'x' * (validator.LIMIT + 1))
        result = validator.inspect(self.root, ['large.md'])
        self.assertEqual('unreadable-record', result['findings'][0]['code'])
        text = '<!-- harness-evidence ' + json.dumps({'files': {'large.md': '0' * 64}}) + ' -->'
        self.assertEqual({'invalid-evidence'}, self.codes(text))

    def test_changed_and_valid_fingerprints(self):
        self.put('source.txt', 'original')
        digest = hashlib.sha256(b'original').hexdigest()
        text = '<!-- harness-evidence ' + json.dumps({'files': {'source.txt': digest}}) + ' -->'
        self.assertEqual(set(), self.codes(text, 'STATE.md'))
        self.put('source.txt', 'changed')
        result = validator.inspect(self.root, ['STATE.md'])
        self.assertEqual('changed-candidate', result['findings'][0]['code'])

    def test_malformed_fingerprints(self):
        self.assertIn('invalid-evidence', self.codes('<!-- harness-evidence {bad} -->'))

    def test_legacy_coverage_is_explicit(self):
        self.put('STATE.md', '# Old unstructured evidence')
        result = validator.inspect(self.root, ['STATE.md'])
        self.assertEqual(0, result['coverage'][0]['fingerprints'])
        self.assertIn('No fingerprint', ' '.join(result['limitations']))

    def test_no_mutation_and_cli_codes(self):
        self.put('clean.md', '# Clean')
        script = str(Path(validator.__file__).resolve())
        before = {str(p.relative_to(self.root)): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        for name, expected in [('clean.md', 0), ('missing.md', 2)]:
            run = subprocess.run([sys.executable, '-B', script, '--root', str(self.root), '--json', name], capture_output=True, text=True)
            self.assertEqual(expected, run.returncode, run.stderr)
            self.assertIn('limitations', json.loads(run.stdout))
        after = {str(p.relative_to(self.root)): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        self.assertEqual(before, after)
        self.put('bad.md', '[bad](absent.md)')
        run = subprocess.run([sys.executable, '-B', script, '--root', str(self.root), 'bad.md'], capture_output=True)
        self.assertEqual(1, run.returncode)


if __name__ == '__main__':
    unittest.main()
