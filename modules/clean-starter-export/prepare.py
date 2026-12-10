"""Reproduce a local starter export without altering the development workspace."""
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]
SOURCE = '405e40b1c75a75ad1411e232cfef088a234f61b3'
OUT = ROOT / '.local' / 'clean-starter-1.39' / 'noob-harness'
EVIDENCE = Path(__file__).resolve().parent


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def safe_target(base, relative):
    path = base / relative
    if not path.resolve().is_relative_to(base.resolve()):
        raise RuntimeError('Escaping output path')
    for part in [path, *path.parents]:
        if part == ROOT.parent:
            break
        if part.is_symlink() or (hasattr(part, 'is_junction') and part.is_junction()):
            raise RuntimeError('Linked output path')
    return path


def prepare():
    if git('rev-parse', '--is-inside-work-tree').strip() != b'true':
        raise RuntimeError('Missing source Git')
    names = git('ls-tree', '-r', '--name-only', SOURCE).decode().splitlines()
    blobs = {p: git('show', f'{SOURCE}:{p}') for p in names}
    # Export is specific to the inspected bare template, never an established app.
    if b'Uninitialised template' not in blobs['STATUS.md']:
        raise RuntimeError('Established project or unknown use')
    if any(p.startswith(('src/', 'tests/')) and not p.endswith('.gitkeep') for p in names):
        raise RuntimeError('Application content requires separate assessment')
    snapshot = {}
    for p, data in blobs.items():
        current = safe_target(ROOT, p)
        # Existing history contains mixed EOLs; filtered hash-object can transform
        # even a checkout that is byte-identical to its committed blob.
        actual = current.read_bytes()
        if data.replace(b'\r\n', b'\n') != actual.replace(b'\r\n', b'\n'):
            raise RuntimeError('Stale source: ' + p)
        snapshot[p] = sha(current.read_bytes())
    omitted = [p for p in names if (p.startswith('modules/') and p != 'modules/.gitkeep')
               or (p.startswith('docs/decisions/DB-') and p.endswith('.md'))]
    replacements = {}
    text = blobs['PROJECT_RULES.md'].decode('utf-8')
    text = text.split('## Auto Build activity-entry amendment')[0].rstrip() + '\n'
    text = text.replace('Auto Build 1.16 / harness 1.31', 'Auto Build 1.19 / harness 1.39')
    replacements['PROJECT_RULES.md'] = text
    text = blobs['ROADMAP.md'].decode('utf-8')
    text = text.split('| 2026-12-04 |')[0].rstrip() + '\n| | | | | |\n'
    replacements['ROADMAP.md'] = text
    text = git('show', '6615974:STATUS.md').decode('utf-8')
    replacements['STATUS.md'] = text.replace('2026-12-02', '[Not initialised]')
    replacements['HANDOVER.md'] = (
        '# Handover\n\nFresh project template; no project has been initialised. STATUS.md owns the next action.\n'
        'Use plan-project when the owner supplies a project idea. No product approval, build,\n'
        'release, operational installation or backup verification is inherited from this template.\n'
        'Verify actual files, operational use and recovery arrangements through harness/LOADING.md.\n'
        'Optional Auto Build controls and current limitations are in ORCHESTRATION_BOLT-ON.md.\n')
    replacements['DECISION_BRIEF.md'] = blobs['templates/DECISION_BRIEF_NONE.md'].decode('utf-8')
    replacements['README.md'] = blobs['README.md'].decode('utf-8').replace(
        'Harness revision: **1.38**', 'Harness revision: **1.39**')
    replacements['README.md'] += (
        '\n## Current verification limits\n\n'
        'Backup-consent changes have passed static review; reduced platform interruptions remain\n'
        'unverified live. Desktop question persistence and recovery also remain unverified.\n'
        'The bounded specialist trial observed cooperative stopping, not hard cancellation;\n'
        'effective model telemetry, efficiency and token savings were not established.\n'
        'Record-validator regression previously skipped a real Windows symlink fixture.\n'
        'These are limitations of the reusable harness, not an instruction to run another project.\n')
    candidate = {p: data for p, data in blobs.items() if p not in omitted}
    candidate.update({p: value.encode('utf-8') for p, value in replacements.items()})
    rows = []
    for p in names:
        rows.append({'path': p, 'action': 'omit-from-export' if p in omitted else
                     'reset-in-export' if p in replacements else 'retain',
                     'source_blob_sha256': sha(blobs[p]), 'source_checkout_sha256': snapshot[p],
                     'export_sha256': sha(candidate[p]) if p in candidate else None})
    manifest = {'source_commit': SOURCE, 'source_unchanged': True,
                'mode': 'export; no source deletions; no inherited approvals or Git configuration',
                'excluded_untracked_and_ignored': True,
                'replacement_contents': replacements, 'paths': rows}
    # Verify all preconditions before materialising output. Resume only matching partial files.
    if OUT.exists():
        existing = {p.relative_to(OUT).as_posix(): p for p in OUT.rglob('*') if p.is_file()}
        if set(existing) - set(candidate):
            raise RuntimeError('Unknown files in candidate')
        for p, path in existing.items():
            safe_target(OUT, p)
            if path.read_bytes() != candidate[p]:
                raise RuntimeError('Interrupted candidate differs: ' + p)
    for p, data in candidate.items():
        path = safe_target(OUT, p)
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            path.write_bytes(data)
        assert path.read_bytes() == data
    for p, digest in snapshot.items():
        assert sha((ROOT / p).read_bytes()) == digest, p
    (EVIDENCE / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'export_files': len(candidate), 'omitted_source_records': len(omitted),
                      'reset_files': len(replacements), 'source_files_preserved': len(snapshot)}))


if __name__ == '__main__':
    prepare()
