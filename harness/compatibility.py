"""Read-only compatibility check. Never import code from the compared tree."""
import argparse
import hashlib
import json
import os
import subprocess
from pathlib import Path, PurePosixPath
import re
import sys

if __package__:
    from .validate_records import PRIVATE, read_bytes, safe_path
else:
    from validate_records import PRIVATE, read_bytes, safe_path

ROOT_FILES = ("AGENTS.md", "ORCHESTRATION_BOLT-ON.md", "SETUP_CHECK.md", "PROMPTS.md",
              "dashboard.py", "dashboard.html", "Open dashboard.cmd")
MANIFEST = "harness/compatibility.json"
VERSION = r"\d+\.\d+(?:\.\d+)?"
HASH = re.compile("[0-9a-f]{64}")


def content(root, name):
    data = root[name] if isinstance(root, dict) else read_bytes(safe_path(root, name))
    return data.replace(b"\r\n", b"\n")


FOLDERS = ("harness", "templates", ".agents/skills")
SKIP = PRIVATE | {"__pycache__", "vendor", "dist", "build"}
SUFFIXES = {".md", ".py", ".json", ".yaml", ".yml", ".toml", ".js", ".mjs", ".ts", ".txt", ".ps1", ".cmd", ".sh"}
LABELS = ("README.md", "PROJECT_RULES.md", "docs/harness/INSTALLATION.md", "docs/harness/HARNESS_GUIDE.md")


def git_env():
    # A caller such as a Git hook may have selected a different worktree or index.
    keys = {"GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
            "GIT_ALTERNATE_OBJECT_DIRECTORIES", "GIT_NAMESPACE", "GIT_PREFIX", "GIT_SHALLOW_FILE",
            "GIT_QUARANTINE_PATH", "GIT_GRAFT_FILE", "GIT_CEILING_DIRECTORIES"}
    env = {k:v for k,v in os.environ.items() if k.upper() not in keys}
    env.update(GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0", GIT_NO_REPLACE_OBJECTS="1")
    return env

def committed(root):
    """Read public blobs from one pinned local commit without a checkout or external filters."""
    def git(*args, data=None):
        return subprocess.run(["git", "--no-optional-locks", "-c", "core.fsmonitor=false",
                               "-c", "core.hooksPath=disabled", *args], cwd=root,
                              capture_output=True, check=True, input=data, timeout=30,
                              env=git_env()).stdout

    if git("rev-parse", "--show-prefix").strip():
        raise ValueError("expected repository root")
    head = git("rev-parse", "--verify", "HEAD^{commit}").decode().strip()
    entries = git("ls-tree", "-rlz", head, "--", *ROOT_FILES, *LABELS, *FOLDERS)
    paths = {}
    for item in entries.split(b"\0"):
        if not item:
            continue
        meta, raw = item.split(b"\t", 1)
        name = raw.decode()
        p = PurePosixPath(name)
        if any(x.lower() in SKIP or (x.startswith(".") and x != ".agents") for x in p.parts):
            continue
        mode, kind, oid, size = meta.split()
        if mode not in (b"100644", b"100755") or kind != b"blob":
            raise ValueError("unsafe tree entry")
        if name not in ROOT_FILES + LABELS and p.suffix.lower() not in SUFFIXES:
            continue
        if int(size) > 2 * 1024 * 1024:
            raise ValueError("oversized file")
        paths[name] = oid
    payload = git("cat-file", "--batch", data=b"".join(o+b"\n" for o in paths.values()))
    blobs = {}
    start = 0
    for name, expected in paths.items():
        end = payload.index(b"\n", start)
        oid, kind, size = payload[start:end].split()
        start = end + 1
        stop = start + int(size)
        if oid != expected or kind != b"blob" or payload[stop:stop+1] != b"\n":
            raise ValueError("invalid object stream")
        blobs[name] = payload[start:stop]
        start = stop + 1
    return head, blobs


def public_paths(root, directory):
    for child in safe_path(root, directory).iterdir():
        name = child.name
        if name.startswith(".") or name.lower() in SKIP:
            continue
        rel = child.relative_to(root).as_posix()
        path = safe_path(root, rel)
        if path.is_dir():
            yield from public_paths(root, rel)
        elif path.suffix.lower() in SUFFIXES and rel != MANIFEST:
            yield rel


def inventory(root):
    paths = list(ROOT_FILES)
    if isinstance(root, dict):
        paths.extend(k for k in root if k not in ROOT_FILES + LABELS and k != MANIFEST)
    else:
        for folder in FOLDERS:
            paths.extend(public_paths(root, folder))
    return {name: hashlib.sha256(content(root, name)).hexdigest() for name in sorted(paths)}


def unique(items):
    result = dict(items)
    if len(result) != len(items):
        raise ValueError("duplicate key")
    return result


def inspect(root):
    config = json.loads(content(root, MANIFEST), object_pairs_hook=unique)
    version, auto = config["version"], config["auto_build"]
    if not isinstance(config["adaptations"], dict):
        raise ValueError("invalid adaptations")
    if config["profile"] == "starter" and config["adaptations"]:
        raise ValueError("starter cannot exclude files")
    if config["format"] != 1 or not all(re.fullmatch(VERSION, x) for x in (version, auto)):
        raise ValueError("invalid version")
    actual = inventory(root)
    expected = config["files"]
    if not isinstance(expected, dict) or not expected or not all(HASH.fullmatch(h) for h in expected.values()):
        raise ValueError("invalid pins")
    drift = sorted(k for k in expected.keys() | actual.keys() if expected.get(k) != actual.get(k))
    shared = expected.copy()
    for name, item in config["adaptations"].items():
        if name not in expected or not item["reason"].strip():
            raise ValueError("unexplained adaptation")
        if item["upstream"] is None:
            del shared[name]
        elif HASH.fullmatch(item["upstream"]):
            shared[name] = item["upstream"]
        else:
            raise ValueError("invalid reference pin")

    labels = {"harness/CHANGELOG.md":r"^## "+re.escape(version)+r" ",
              "ORCHESTRATION_BOLT-ON.md":r"^(?:Version|[^\n]+ revision) "+re.escape(auto)+r" "}
    if config["profile"] == "starter":
        labels["README.md"] = r"^Harness revision: \*\*"+re.escape(version)+r"\*\*"
        labels["PROJECT_RULES.md"] = r"^Auto Build "+re.escape(auto)+" / harness "+re.escape(version)+" "
    elif config["profile"] == "installed":
        for k in ("docs/harness/INSTALLATION.md", "docs/harness/HARNESS_GUIDE.md"):
            labels[k] = r"\*\*[^*\n]+ "+re.escape(version)+" / Auto Build "+re.escape(auto)+r"\*\*"
    else:
        raise ValueError("invalid profile")
    for k, pattern in labels.items():
        lines = content(root,k).decode("utf-8-sig").splitlines()
        line = next((x for x in lines if x.startswith("Auto Build ")), "") if k == "PROJECT_RULES.md" else lines[2]
        if not re.search(pattern, line):
            drift.append(k)
    skills = 0
    for path in actual:
        if re.fullmatch(r"\.agents/skills/[^/]+/SKILL\.md", path):
            skills += 1
            fields = content(root,path).decode("utf-8-sig").split("---", 2)
            if len(fields) != 3 or "name: "+path.split("/")[2] not in fields[1].splitlines():
                drift.append(path)
    if f"**{skills} skills:" not in content(root,"SETUP_CHECK.md").decode():
        drift.append("SETUP_CHECK.md")
    return dict(version=version, auto_build=auto, files=len(actual), skills=skills,
                adaptations=sorted(config["adaptations"]), drift=sorted(set(drift))), shared


def compare(root, peer=None, *, commits=False):
    if peer is not None and root.samefile(peer):
        raise ValueError("same root")

    def check(folder):
        if not commits:
            return inspect(folder)
        revision, blobs = committed(folder)
        report, shared = inspect(blobs)
        report["commit"] = revision
        return report, shared

    local, contract = check(root)
    result = {"local":local}
    if peer is not None:
        other, reference = check(peer)
        result["peer"] = other
        result["version_mismatch"] = any(local[k] != other[k] for k in ("version","auto_build"))
        result["unmatched"] = sorted(k for k in contract.keys() | reference.keys()
                                     if contract.get(k) != reference.get(k))
    return result, int(bool(local["drift"] or (peer is not None and
                       (other["drift"] or result["version_mismatch"] or result["unmatched"]))))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--peer",type=Path,help="explicit authorised second root")
    parser.add_argument("--committed", action="store_true", help="compare local Git HEADs only, excluding edits")
    parser.add_argument("--inventory",action="store_true",help="print candidate hashes for review only")
    args = parser.parse_args()
    try:
        root = Path.cwd()
        if args.inventory:
            if args.peer or args.committed:
                parser.error("inventory is local only")
            result, code = inventory(root), 0
        else:
            if args.peer and (args.peer.is_symlink() or args.peer.is_junction()):
                raise ValueError("linked root")
            result, code = compare(root, args.peer.resolve(strict=True) if args.peer else None, commits=args.committed)
    except (OSError, ValueError, TypeError, AttributeError, LookupError, RuntimeError, subprocess.SubprocessError):
        result, code = {"error":"Incomplete check. Verify roots, links, readable files and manifest format."}, 2
    print(json.dumps(result,sort_keys=True,indent=2))
    return code


if __name__ == "__main__":
    sys.exit(main())
