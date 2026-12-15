"""Sealed module evidence. All sizes and offsets refer to UTF-8 bytes."""
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess

LIMIT = 1024 * 1024
TARGET = LIMIT // 2
PREFIX = "STATE-sealed-"
MARK = b"<!-- state-volumes-v1 "
MODULE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,99}")
PART = re.compile(r"STATE-sealed-(\d{6})-(\d{4}-(?:0[1-9]|1[012]))\.(md|json)")


def public_module(name):
    return MODULE.fullmatch(name) and name.lower() not in {"node_modules", "credentials", "secrets"}


def slot(anchor):
    return f"<!-- sealed-slot {anchor} -->\n".encode()


def order(data):
    refs = re.findall(rb"(?m)^(?:\[Original evidence\]\(STATE-sealed-[^)\n]+\)|<!-- sealed-slot [a-z0-9-]+ -->)\r?$", data)
    return digest(b"\n".join(refs))

class Invalid(ValueError):
    pass


def require(ok, reason):
    if not ok:
        raise Invalid(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check(path, directory=False):
    info = path.lstat()
    require(not getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT,
            "redirected volume path")
    if directory:
        require(stat.S_ISDIR(info.st_mode), "unsafe module directory")
    else:
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, "unsafe evidence file")


def read(path, limit=LIMIT):
    check(path)
    with path.open("rb") as source:
        info = os.fstat(source.fileno())
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, "unsafe open evidence")
        data = source.read(limit + 1)
    require(len(data) <= limit, "oversized evidence")
    data.decode("utf-8")
    return data


def encode(value):
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def committed(root):
    """Detect loss of an entire adopted layout, including its marker."""
    if not os.path.lexists(root / ".git"):
        return {}
    def git(*args):
        return subprocess.run(["git", "--no-optional-locks", *args], cwd=root,
                              capture_output=True, timeout=20,
                              env=dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0"))
    try:
        tip = git("rev-parse", "--verify", "--quiet", "HEAD")
        if tip.returncode == 1 and git("symbolic-ref", "-q", "HEAD").returncode == 0:
            return {}
        require(tip.returncode == 0, "cannot establish committed history")
        result = git("ls-tree", "-rz", "HEAD", "--", "modules")
        require(result.returncode == 0, "cannot inspect committed history")
    except (OSError, subprocess.SubprocessError) as exc:
        raise Invalid("committed history unavailable") from exc
    found = {}
    for item in result.stdout.split(b"\0"):
        if not item:
            continue
        meta, key = item.split(b"\t", 1)
        parts = key.decode().split("/")
        if len(parts) == 3 and parts[2].startswith(PREFIX):
            found.setdefault(parts[1], {})[parts[2]] = meta.split()[-1].decode()
    return found


def marker(count, head):
    return MARK + f"{count} {head} -->\n".encode()


def stub(heading, path, anchor):
    return heading + b"\n" + f"[Original evidence]({path}#{anchor})\n\n".encode()


def restore_section(raw, key, name, original_hash, local_links):
    # Only the recorded relative fragment edits may be reversed.
    require(isinstance(local_links, list) and all(type(i) is int for i in local_links),
            "invalid link offsets")
    for i in reversed(local_links):
        require(i >= 0 and raw[i:i+11] == b"](STATE.md#", "changed fragment")
        raw = raw[:i] + b"](#" + raw[i+11:]
    require(digest(raw) == original_hash, "section reconstruction failed")
    heading = raw.split(b"\n", 1)[0] + b"\n"
    require(re.fullmatch(rb"#{2,6} [A-Za-z0-9 -]+\r?\n", heading), "invalid evidence heading")
    require(key == heading.split(b" ", 1)[1].strip().lower().replace(b" ", b"-").decode(),
            "changed evidence anchor")
    return stub(heading, name, key), raw


def load(folder, tracked=None):
    """Return reconstructed STATE, ordered volume names and the current inventory tip."""
    require(public_module(folder.name) and folder.parent.name == "modules", "invalid module")
    check(folder.parent, True)
    check(folder, True)
    files = sorted(p.name for p in folder.iterdir() if p.name.lower().startswith(PREFIX.lower()))
    tracked = tracked or {}
    require(set(tracked) <= set(files), "committed volume missing")
    state = read(folder / "STATE.md", LIMIT * 2)
    if not files and MARK not in state:
        return state, [], None
    require(state.count(MARK) == 1 and files and len(files) % 2 == 0, "incomplete volume adoption")
    tip = "0" * 64
    names = []
    seen = set()
    expected_order = order(state)
    for index in range(0, len(files), 2):
        meta, name = files[index:index+2]
        match = PART.fullmatch(name)
        require(match and name.endswith(".md") and meta == name[:-3]+".json"
                and int(match[1]) == len(names)+1, "unexpected or reordered volume")
        encoded, volume = read(folder/meta), read(folder/name)
        for path, body in ((meta, encoded), (name, volume)):
            if path in tracked:
                oid = tracked[path]
                blob = b"blob %d\0" % len(body) + body
                require(hashlib.new("sha1" if len(oid)==40 else "sha256", blob).hexdigest() == oid,
                        "sealed history changed since commit")
        try:
            record = json.loads(encoded)
            require(isinstance(record, dict) and encode(record) == encoded
                    and record["version"] == 1 and record["module"] == folder.name
                    and record["path"] == name and record["previous"] == tip
                    and record["sha256"] == digest(volume)
                    and re.fullmatch("[0-9a-f]{40}|[0-9a-f]{64}", record["baseline"])
                    and isinstance(record["sections"], list) and record["sections"],
                    "invalid volume inventory or digest")
            pos = 0
            previous_position = -1
            for key, size, original, edits, direct in record["sections"]:
                require(type(size) is int and 0 < size <= len(volume)-pos and key not in seen,
                        "duplicate or invalid section")
                seen.add(key)
                pointer, raw = restore_section(volume[pos:pos+size], key, name, original, edits)
                require(type(direct) is bool, "invalid pointer mode")
                if direct:
                    pointer = slot(key)
                require(state.count(pointer) == 1, "missing or duplicate evidence pointer")
                location = state.index(pointer)
                require(location > previous_position, "reordered evidence pointers")
                previous_position = location
                state = state.replace(pointer, raw, 1)
                pos += size
            require(pos == len(volume), "unindexed volume content")
            if index + 2 == len(files):
                require(record["order"] == expected_order, "changed cross-volume order")
        except (KeyError, TypeError, ValueError, RecursionError) as exc:
            if isinstance(exc, Invalid):
                raise
            raise Invalid("malformed volume inventory") from exc
        names.append(name)
        tip = digest(encoded)
    expected = marker(len(names), tip)
    require(state.startswith(expected), "volume inventory tip mismatch")
    return state[len(expected):], names, tip


def audit(root):
    """Validate adopted modules, leaving legacy records to their existing readers."""
    tracked = committed(root)
    modules = root / "modules"
    if not os.path.lexists(modules):
        require(not tracked, "missing module history")
        return {}
    check(modules, True)
    found = {}
    for folder in modules.iterdir():
        if not public_module(folder.name):
            continue
        if folder.is_symlink() or folder.is_junction():
            raise Invalid("linked module")
        if not folder.is_dir():
            continue
        check(folder, True)
        state = folder/"STATE.md"
        if folder.name in tracked or any(p.name.lower().startswith(PREFIX.lower()) for p in folder.iterdir()):
            found[folder.name] = load(folder, tracked.get(folder.name))
        elif state.is_file() and state.stat().st_nlink == 1:
            check(state)
            with state.open("rb") as f:
                info = os.fstat(f.fileno())
                require(info.st_nlink == 1 and stat.S_ISREG(info.st_mode), "unsafe module record")
                require(not f.read(len(MARK)).startswith(MARK), "missing sealed history")
    require(set(tracked) <= found.keys(), "committed module missing")
    return found
