"""Apply the exact reviewed cleanup manifest, never discover files for deletion."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def checked(relative):
    p = ROOT / relative
    if not p.resolve().is_relative_to(ROOT.resolve()):
        raise RuntimeError('Path escapes workspace')
    for item in [p, *p.parents]:
        if item == ROOT.parent:
            break
        if item.is_symlink() or item.is_junction():
            raise RuntimeError('Linked cleanup path')
    return p


def apply(commit):
    manifest_path = checked('modules/inplace-cleanup/manifest.json')
    manifest = json.loads(manifest_path.read_text())
    if subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT).decode().strip() != commit:
        raise RuntimeError('Preservation HEAD changed')
    preserved_manifest = subprocess.check_output(
        ['git', 'show', commit + ':modules/inplace-cleanup/manifest.json'], cwd=ROOT)
    if preserved_manifest.replace(b'\r\n', b'\n') != manifest_path.read_bytes().replace(b'\r\n', b'\n'):
        raise RuntimeError('Manifest drift')
    candidate_root = checked('.local/clean-starter-1.39/noob-harness')
    candidate = {r['path']: (candidate_root / r['path']).read_bytes()
                 for r in manifest['candidate']}
    for row in manifest['candidate']:
        if sha(candidate[row['path']]) != row['sha256']:
            raise RuntimeError('Candidate drift')
    # Preflight everything, including raw Git recovery, before any mutation.
    for row in manifest['source']:
        p = checked(row['path'])
        if sha(p.read_bytes()) != row['sha256']:
            raise RuntimeError('Source drift: ' + row['path'])
        raw = subprocess.check_output(['git', 'show', commit + ':' + row['path']], cwd=ROOT)
        if raw.replace(b'\r\n', b'\n') != p.read_bytes().replace(b'\r\n', b'\n'):
            raise RuntimeError('Git recovery mismatch: ' + row['path'])
    # Preserve the exact cleanup script, manifest, report and every original in Git.
    for rel in manifest['remove']:
        checked(rel).unlink()
    for rel, data in candidate.items():
        p = checked(rel)
        if not p.exists() or p.read_bytes() != data:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
    # Empty directories only; unmanifested content makes rmdir fail safely.
    for p in sorted(checked('modules').rglob('*'), key=lambda p: len(p.parts), reverse=True):
        if p.is_dir():
            checked(p.relative_to(ROOT).as_posix())
            if not any(p.iterdir()):
                p.rmdir()
    for row in manifest['candidate']:
        assert sha(checked(row['path']).read_bytes()) == row['sha256']
    assert all(not checked(rel).exists() for rel in manifest['remove'])
    print(json.dumps({'removed_exact_files': len(manifest['remove']),
                      'verified_starter_files': len(candidate), 'preservation_commit': commit}))


if __name__ == '__main__':
    apply(sys.argv[1])
