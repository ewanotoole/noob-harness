"""Read-only, scoped record checks. Standard library only; see RECORD_VALIDATION.md."""
import argparse
import hashlib
import json
import os
import re
import stat
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

LIMIT = 2 * 1024 * 1024
PRIVATE = {'.git', '.local', '.codex', '.aws', 'secrets', 'node_modules', 'credentials'}


def safe_path(root, relative):
    p = Path(relative)
    if p.is_absolute():
        raise ValueError('absolute path excluded')
    p = root / p
    # Reject links/junctions before resolution; an ordinary ../ link inside root is allowed.
    for part in (p, *p.parents):
        if part == root.parent:
            break
        if part.is_symlink() or (hasattr(part, 'is_junction') and part.is_junction()):
            raise ValueError('symlink or junction excluded')
    p = p.resolve()
    if not p.is_relative_to(root):
        raise ValueError('path leaves project')
    if any(x.lower() in PRIVATE or x.lower().startswith('.env') for x in p.relative_to(root).parts):
        raise ValueError('private/generated location excluded')
    if p.suffix.lower() in {'.pem', '.key', '.p12', '.pfx', '.db', '.sqlite', '.secret'}:
        raise ValueError('private file type excluded')
    return p


def read_bytes(path):
    if not path.is_file():
        raise ValueError('not a regular file')
    flags = os.O_RDONLY | getattr(os, 'O_BINARY', 0) | getattr(os, 'O_NONBLOCK', 0) | getattr(os, 'O_NOFOLLOW', 0)
    with os.fdopen(os.open(path, flags), 'rb') as source:
        if not stat.S_ISREG(os.fstat(source.fileno()).st_mode):
            raise ValueError('not a regular file')
        data = source.read(LIMIT + 1)
    if len(data) > LIMIT:
        raise ValueError('input exceeds 2 MiB inspection limit; review separately')
    return data


def read_text(path):
    return read_bytes(path).decode('utf-8-sig')


def visible_lines(text, keep_inline=False):
    """Blank fenced examples; optionally preserve inline text for headings/tables."""
    result, fence = [], None
    for line in text.splitlines():
        m = re.match(r'^\s{0,3}(`{3,}|~{3,})', line)
        if m:
            marker = m.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            result.append('')
        elif fence:
            result.append('')
        else:
            def inline(match):
                label = match.start() > 0 and line[match.start()-1] == '[' and line[match.end():].startswith(']')
                return match.group(2) if keep_inline or label else ''
            result.append(re.sub(r'(`+)(.*?)\1', inline, line))
    return result


def anchors(text):
    result, counts = set(), {}
    for line in visible_lines(text, keep_inline=True):
        for explicit in re.findall(r'<(?:a|h[1-6])\b[^>]*\b(?:id|name)=["\']([^"\']+)', line):
            result.add(explicit)
        m = re.match(r'^\s{0,3}#{1,6}\s+(.+?)(?:\s+#+)?\s*$', line)
        if m:
            slug = re.sub(r'[^\w\- ]', '', m.group(1).lower()).replace(' ', '-')
            n = counts.get(slug, 0)
            counts[slug] = n + 1
            result.add(slug + (f'-{n}' if n else ''))
    return result


def links(line):
    return re.findall(r'(?<!!)\[[^\]]*\]\(\s*(<[^>]+>|[^\s)]+)(?:\s+"[^"]*")?\s*\)', line)


def check_navigation(file, lines, add):
    """Check selected project records only. Flag possible drift for semantic review."""
    name = Path(file).name
    expected = {'ROADMAP.md': 'Roadmap navigation',
                'TESTING_STRATEGY.md': 'Testing navigation',
                'docs/requirements/REQUIREMENTS.md': 'Subject navigation',
                'REQUIREMENTS.md': 'Subject navigation'}.get(file)
    if re.fullmatch(r'modules/[^/]+/[^/]+\.md', file):
        expected = {'STATE.md': 'Current obligations', 'SPEC.md': 'Subject navigation'}.get(name)
        if name == 'IMPLEMENTATION_PLAN.md' and any(
                line.lstrip().startswith('|') and 'status' in (cells := {c.strip().lower() for c in line.split('|')})
                and cells & {'id', 'task'} for line in lines):
            expected = 'Plan navigation'
    if not expected:
        return
    sections = [(i, m[1].strip()) for i, line in enumerate(lines)
                if (m := re.match(r'^ {0,3}#{2,6}\s+(.+?)\s*$', line))]
    first = sections[0][0] if sections else len(lines)
    # Compact subject indexes use one linked row instead of a separate heading.
    if expected == 'Subject navigation' and any(
            len(links(line)) >= 4 and re.search(r'scope|criteria', line, re.I)
            for line in lines[:first]):
        return
    headings = {expected.lower()}
    if name == 'STATE.md':
        headings.add('current obligations index')
    matches = [i for i, title in sections if title.lower() in headings]
    action = 'Review the document treatment and current evidence. Preserve historical records.'
    if not matches:
        add(file, 1, 'missing-navigation', f'Expected {expected} after the introduction.', action)
        return
    start = matches[0]
    if start != first:
        add(file, start + 1, 'displaced-navigation', 'Other sections precede the index.', action)
    if len(matches) > 1:
        add(file, matches[1] + 1, 'duplicate-navigation', 'Multiple current indexes.', action)
    end = next((i for i, _ in sections if i > start), len(lines))
    block = '\n'.join(lines[start + 1:end])
    if not links(block) and not re.search(r'\b(None|Unknown)\b', block, re.I):
        add(file, start + 1, 'empty-navigation', 'No pointers or explicit disposition found.', action)
    if name != 'IMPLEMENTATION_PLAN.md':
        return
    retired = re.search(r'\b(?:handoffs?|cards?|directions)\b[^\n.]*\b(?:historical|retired|superseded)\b',
                        '\n'.join(lines[:first]), re.I)
    for i in range(start + 1, end):
        label, _, value = lines[i].partition(':')
        if not re.search(r'\b(active continuation|current (?:task|card|checkpoint))\b', label, re.I):
            continue
        if re.match(r'[\s*_-]*none\b', value, re.I):
            continue
        targets = links(value)
        if targets and (re.search(r'historical|superseded|retired|deferred', targets[0], re.I)
                        or retired and targets[0].startswith('#')):
            add(file, i + 1, 'review-current-pointer',
                'Current pointer may select retired work. Compare with STATUS, the ledger and STATE.', action)



def inspect(root, records):
    root = Path(root).resolve()
    findings, coverage = [], []

    def add(file, line, code, detail, action, level='finding'):
        findings.append(dict(file=file, line=line, code=code, detail=detail,
                             correction=action, level=level))

    for relative in dict.fromkeys(records):
        file = str(relative).replace('\\', '/')
        try:
            path = safe_path(root, relative)
            if path.suffix.lower() != '.md':
                raise ValueError('select Markdown records only')
            text = read_text(path)
        except (OSError, ValueError, UnicodeError):
            add(file, 1, 'unreadable-record', 'Selected record is missing, unsafe, oversized or unreadable.',
                'Inspect the selected path safely; do not treat this as a clean check.', 'incomplete')
            continue
        lines = visible_lines(text)
        check_navigation(path.relative_to(root).as_posix(), lines, add)
        refs = {}
        for line in lines:
            m = re.match(r'^\s*\[([^\]]+)\]:\s*(<[^>]+>|\S+)', line)
            if m:
                refs[m.group(1).casefold()] = m.group(2)
        checked_links = 0
        for number, line in enumerate(lines, 1):
            targets = links(line)
            for m in re.finditer(r'(?<!!)\[([^\]]+)\]\[([^\]]*)\]', line):
                key = (m.group(2) or m.group(1)).casefold()
                if key not in refs:
                    add(file, number, 'missing-reference', 'Reference-style link has no definition.',
                        'Restore its definition or correct the reference.')
                else:
                    targets.append(refs[key])
            for target in targets:
                target = target.strip('<>')
                if any(x in target for x in ('###', '{', '}', '<', '>')):
                    continue
                try:
                    u = urlsplit(target)
                except ValueError:
                    add(file, number, 'malformed-link', 'Link target cannot be parsed.',
                        'Inspect and correct the malformed reference.', 'incomplete')
                    continue
                if u.scheme or u.netloc:
                    continue
                checked_links += 1
                try:
                    dest = safe_path(root, path.parent.relative_to(root) / unquote(u.path)) if u.path else path
                    if not dest.exists():
                        add(file, number, 'missing-target', 'Local link target does not exist.',
                            'Correct the link or locate the required evidence; classify archived/template links.')
                    elif u.fragment and dest.suffix.lower() == '.md':
                        if unquote(u.fragment) not in anchors(read_text(dest)):
                            add(file, number, 'missing-anchor', 'Heading/anchor was not found by the supported parser.',
                                'Verify the heading manually, then correct the link if broken.')
                except (OSError, ValueError, UnicodeError):
                    add(file, number, 'excluded-link', 'Local target could not be safely inspected.',
                        'Classify private/outside/unsupported evidence manually; do not copy it into records.', 'incomplete')

        # Existing task ledgers, no new task store or universal identifier grammar.
        tasks, header = {}, None
        for number, line in enumerate(visible_lines(text, keep_inline=True), 1):
            if not line.lstrip().startswith('|'):
                header = None
                continue
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            lower = [c.lower() for c in cells]
            if {'id', 'status', 'depends on'}.issubset(lower):
                header = lower
                continue
            if header is None or all(re.fullmatch(r'[:\- ]*', c) for c in cells):
                continue
            if len(cells) != len(header):
                add(file, number, 'unsupported-row', 'Ledger row cannot be parsed safely.',
                    'Review escaped pipes/complex cells manually.', 'incomplete')
                continue
            row = dict(zip(header, cells))
            key = row['id']
            if not key or '[' in key:
                continue
            if key in tasks:
                add(file, number, 'duplicate-task', f'Task {key} is repeated in this plan.',
                    'Reconcile current versus historical ledgers without deleting history.')
            tasks[key] = (number, row)
            criteria = row.get('criteria advanced', row.get('criteria'))
            if criteria is not None and not criteria:
                add(file, number, 'missing-criteria', f'Task {key} has no criterion mapping.',
                    'Map approved criteria or explain enabling work.')
            if row['status'].lower() == 'done' and not links(row.get('evidence', '')):
                add(file, number, 'evidence-review', f'Done task {key} has no structured evidence link.',
                    'Check its STATE evidence; add a pointer during authorised work or disclose legacy coverage.')
        graph = {}
        for key, (number, row) in tasks.items():
            raw = row['depends on'].strip()
            deps = [d.strip() for d in raw.split(',') if d.strip()]
            if raw.lower() in ('', '-', 'none', 'not applicable'):
                deps = []
            if raw.lower() == 'all':
                deps = [t for t in tasks if t != key]
            graph[key] = deps
            for dep in deps:
                if dep not in tasks:
                    add(file, number, 'unknown-dependency', f'{key} references an unknown or unparsed task dependency.',
                        'Check the dependency in this plan; qualify cross-plan dependencies for semantic review.')
                elif row['status'].lower() in ('ready', 'in progress', 'done') and tasks[dep][1]['status'].lower() != 'done':
                    add(file, number, 'dependency-status', f'{key} depends on {dep}, which is not Done.',
                        'Reconcile readiness with actual prerequisite evidence; preserve gates.')
        def cyclic(start):
            stack, seen = list(graph[start]), set()
            while stack:
                item = stack.pop()
                if item == start:
                    return True
                if item not in seen:
                    seen.add(item)
                    stack.extend(graph.get(item, []))
            return False
        for key in graph:
            if cyclic(key):
                add(file, tasks[key][0], 'dependency-cycle', f'Task {key} participates in a dependency cycle.',
                    'Correct the plan within approved scope before executing dependent work.')

        fingerprints = 0
        # Evidence is optional and lives only beside results in STATE, never in a second database.
        for number, line in enumerate(lines, 1):
            if '<!-- harness-evidence ' not in line:
                continue
            try:
                raw = line.split('<!-- harness-evidence ', 1)[1].split('-->', 1)[0].strip()
                entry = json.loads(raw)
                files = entry['files']
                if not isinstance(files, dict) or not files:
                    raise ValueError('files must be nonempty')
                for name, digest in files.items():
                    if not isinstance(digest, str) or not re.fullmatch('[0-9a-f]{64}', digest):
                        raise ValueError('invalid digest')
                    src = safe_path(root, name)
                    observed = hashlib.sha256(read_bytes(src)).hexdigest()
                    fingerprints += 1
                    if observed != digest:
                        add(file, number, 'changed-candidate', 'A fingerprinted verification input has changed.',
                            'Assess relevance and rerun affected checks; preserve the historical result.')
            except (KeyError, TypeError, ValueError, OSError):
                add(file, number, 'invalid-evidence', 'Fingerprint evidence is malformed or cannot be inspected safely.',
                    'Review the evidence source; do not claim candidate freshness.', 'incomplete')
        coverage.append(dict(file=file, local_links=checked_links, task_rows=len(tasks), fingerprints=fingerprints))
    return dict(findings=findings, coverage=coverage,
                limitations=['Selected files only; no recursive scan or automatic fixes.',
                             'Common Markdown subset; complex links/tables and prose require review.',
                             'No approval, behaviour, full freshness or completion certification.',
                             'No fingerprint means source freshness was not mechanically checked.'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    if sys.version_info < (3, 12):
        parser.error('Python 3.12+ is required for supported Windows junction checks; use manual review if unavailable.')
    parser.add_argument('--root', default='.')
    parser.add_argument('--json', action='store_true')
    parser.add_argument('records', nargs='+', help='Explicit project-relative Markdown paths')
    args = parser.parse_args()
    result = inspect(args.root, args.records)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        for f in result['findings']:
            print(f"{f['file']}:{f['line']} [{f['level']}/{f['code']}] {f['detail']} {f['correction']}")
        print(f"Inspected {len(result['coverage'])} records; {len(result['findings'])} findings. Semantic review still required.")
        for limitation in result['limitations']:
            print(limitation)
    return 2 if any(f['level'] == 'incomplete' for f in result['findings']) else (1 if result['findings'] else 0)


if __name__ == '__main__':
    sys.exit(main())
