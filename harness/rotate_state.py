"""Preview or stage eligible closed evidence in an isolated candidate only."""
import argparse
import json
import os
from pathlib import Path
import re
import sys
import tempfile

if __package__:
    from . import state_volumes as sv
else:
    import state_volumes as sv


def sections(data):
    """Conservative leaf headings. The writer still verifies closure and references."""
    start = None
    fence = None
    offset = 0
    for line in data.splitlines(True):
        token = re.match(rb"^ {0,3}(\x60{3,}|~{3,})", line)
        if fence:
            if re.fullmatch(fence[:1] + b"{%d,}" % len(fence), line.strip()):
                fence = None
        elif token:
            fence = token[1]
        elif re.match(rb"^ {0,3}#{1,6}\s", line):
            if start is not None:
                yield start, data[start:offset]
            start = offset
        offset += len(line)
    sv.require(not fence, "unclosed fence")
    if start is not None:
        yield start, data[start:]


def key(raw):
    title = raw.split(b"\n", 1)[0].strip()
    if re.fullmatch(rb"#{2,6} [A-Za-z0-9-]+(?: [A-Za-z0-9-]+)*", title):
        return title.split(b" ", 1)[1].lower().replace(b" ", b"-").decode()


def relink(raw):
    sv.require(all(b"](#" not in line for line in raw.splitlines() if b"<!-- harness-evidence" in line),
               "inspect mixed fingerprint and link section")
    parts = raw.split(b"](#")
    body = bytearray(parts[0])
    edits = []
    for part in parts[1:]:
        edits.append(len(body))
        body.extend(b"](STATE.md#")
        body.extend(part)
    sv.require([l for l in raw.splitlines() if l.startswith(b"MR1 ")] ==
               [l for l in body.splitlines() if l.startswith(b"MR1 ")], "event would change")
    return bytes(body), edits


def plan(folder, baseline, period, approved, incoming=0, adopt=False, direct=()):
    sv.require(re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", baseline), "full baseline required")
    sv.require(re.fullmatch(r"\d{4}-(?:0[1-9]|1[012])", period) and incoming >= 0,
               "invalid period or append size")
    sv.require(set(direct) <= set(approved), "unknown direct section")
    tracked = sv.committed(folder.parent.parent).get(folder.name)
    original, names, tip = sv.load(folder, tracked)
    state = sv.read(folder/"STATE.md", sv.LIMIT*2)
    body = state[len(sv.marker(len(names), tip)):] if tip else state
    rows = list(sections(body))
    anchors = [key(raw) for _, raw in sections(original)]
    due = len(state)+incoming >= sv.LIMIT
    report = dict(module=folder.name, before=len(state), due=due, adopted=bool(names),
                  moves=[], retained={}, restoration="Reconstruct against preserved Git baseline before switch.")
    sizes = len(state)+incoming
    replacements = {}
    volumes = []
    for i, (pos, raw) in enumerate(rows):
        anchor = key(raw)
        reason = "no independent closure evidence"
        if not anchor or anchors.count(anchor) != 1:
            reason = "unsupported or ambiguous heading"
        elif i < 2 or anchor.startswith("current-obligations") or b"[Original evidence](STATE-sealed-" in raw or b"<!-- sealed-slot " in raw:
            reason = "front matter, index or forwarding link"
        elif i+1 < len(rows) and rows[i+1][1].split(None, 1)[0].count(b"#") > raw.split(None, 1)[0].count(b"#"):
            reason = "nested sections"
        elif anchor in approved:
            sv.require(approved[anchor] == sv.digest(raw), "stale closure evidence")
            if not due or sizes <= sv.TARGET:
                reason = "below threshold or target reached"
            elif not (names or adopt):
                reason = "module not adopted"
            else:
                data, edits = relink(raw)
                if len(data) > sv.LIMIT:
                    reason = "section too large"
                else:
                    if not volumes or len(volumes[-1][1])+len(data)>sv.LIMIT:
                        name = f"{sv.PREFIX}{len(names)+len(volumes)+1:06d}-{period}.md"
                        volumes.append((name, bytearray(), []))
                    name, output, entries = volumes[-1]
                    heading = raw.split(b"\n", 1)[0]+b"\n"
                    if anchor in direct:
                        sv.require(names and b"MR1 " not in raw and b"#"+anchor.encode() not in original,
                                   "direct mode requires a new unreferenced non-event result")
                        pointer = sv.slot(anchor)
                    else:
                        pointer = sv.stub(heading, name, anchor)
                    sv.require(len(pointer)<len(raw), "no useful reduction")
                    output.extend(data)
                    entries.append([anchor, len(data), sv.digest(raw), edits, anchor in direct])
                    replacements[pos] = pointer
                    sizes -= len(raw)-len(pointer)
                    report["moves"].append(["STATE.md#"+anchor, name+"#"+anchor])
                    continue
        report["retained"][str(pos)] = [anchor, sv.digest(raw), reason]
    sv.require(set(approved) <= set(key(raw) for _,raw in rows), "unknown closed section")
    additions = {}
    updated = body[:rows[0][0]]+b"".join(replacements.get(pos, raw) for pos, raw in rows) if rows else body
    for name, output, entries in volumes:
        if not output:
            continue
        meta = sv.encode(dict(version=1, module=folder.name, baseline=baseline, path=name,
                              order=sv.order(updated), sha256=sv.digest(output), previous=tip or "0"*64, sections=entries))
        sv.require(len(meta)<=sv.LIMIT, "inventory exceeds limit")
        additions[name] = bytes(output)
        additions[name[:-3]+".json"] = meta
        tip = sv.digest(meta)
    new = state
    if additions:
        new = sv.marker(len(names)+len(volumes), tip)+updated
        sv.require(len(new)<len(state), "no reduction after indexing")
    report.update(after=len(new), headroom=2*sv.LIMIT-len(new)-incoming,
                  remaining_over_target=due and len(new)+incoming>sv.TARGET)
    return report, state, new, additions, original


def stage(folder, result):
    report, state, new, additions, original = result
    if not additions:
        return
    path = folder/"STATE.md"
    sv.require(sv.read(path, sv.LIMIT*2)==state, "concurrent change")
    for name, raw in additions.items():
        with (folder/name).open("xb") as out:
            out.write(raw)
    with tempfile.NamedTemporaryFile(dir=folder, delete=False) as out:
        out.write(new)
        temp = Path(out.name)
    sv.require(sv.read(temp, sv.LIMIT*2)==new and sv.read(path, sv.LIMIT*2)==state,
               "stage changed")
    os.replace(temp,path)
    sv.require(sv.load(folder)[0]==original, "reconstruction mismatch")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("module")
    parser.add_argument("baseline")
    parser.add_argument("period")
    parser.add_argument("--incoming", type=int, default=0)
    parser.add_argument("--closed", action="append", default=[], metavar="ANCHOR=SHA256")
    parser.add_argument("--direct", action="append", default=[], metavar="UNCITED_ANCHOR")
    parser.add_argument("--adopt", action="store_true")
    parser.add_argument("--stage-isolated", action="store_true")
    args=parser.parse_args()
    try:
        sv.require(sv.public_module(args.module), "invalid module")
        folder=Path.cwd()/"modules"/args.module
        approved=dict(item.split("=",1) for item in args.closed)
        sv.require(len(approved)==len(args.closed), "duplicate section")
        result=plan(folder,args.baseline,args.period,approved,args.incoming,args.adopt,args.direct)
        if args.stage_isolated:
            sv.require(not os.path.lexists(Path.cwd()/".git"), "use a separate candidate copy")
            stage(folder,result)
        print(json.dumps(result[0],indent=2))
        return 2 if result[0]["headroom"]<0 else 0
    except (ValueError, OSError) as exc:
        print(str(exc) if isinstance(exc,sv.Invalid) else "Check candidate and closure inputs.")
        return 2


if __name__ == "__main__":
    sys.exit(main())
