"""Read-only local checkpoint summary. Never decides permissions, tests or backup success."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

if __package__:
    from . import milestone_review_guard as milestone, validate_records as records
else:
    import milestone_review_guard as milestone
    import validate_records as records


class CheckpointError(Exception):
    """Only report fixed diagnostics and input positions, never raw arguments or stderr."""

    def __init__(self, code, message, number=None):
        super().__init__(message)
        self.report = dict(error=message, code=code)
        if number is not None:
            self.report["record_number"] = number


def git(root, *args):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_NO_LAZY_FETCH="1", GIT_LITERAL_PATHSPECS="1")
    run = subprocess.run(["git", "--no-optional-locks", "-c", "core.fsmonitor=false",
                          "-c", "core.untrackedCache=false", *args], cwd=root,
                         capture_output=True, check=True, timeout=30, env=env)
    return run.stdout.decode("utf8")


def snapshot(root):
    if git(root, "rev-parse", "--show-prefix").strip():
        raise CheckpointError("repository-root", "Run from the Git repository root.")
    head = git(root, "rev-parse", "--verify", "HEAD").strip()
    branch = git(root, "branch", "--show-current").strip()
    lines = git(root, "status", "--porcelain=v1", "--no-renames", "-z",
                "--untracked-files=normal", "--ignore-submodules=all")
    return head, branch, {line[3:]: line[:2] for line in lines.split("\0") if line}


def checked_revision(root, value, head):
    try:
        if (re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", value)
                and git(root, "rev-parse", "--verify", value + "^{commit}").strip() == value):
            git(root, "merge-base", "--is-ancestor", value, head)
            return
    except subprocess.CalledProcessError:
        pass
    raise CheckpointError("revision", "Verify full local ancestor commit IDs for base and recovery.")


def fingerprint(root, name, number):
    try:
        path = records.safe_path(root, name)
        if not path.exists():
            return None
        return hashlib.sha256(records.read_bytes(path)).hexdigest()
    except records.RecordLinks as exc:
        raise CheckpointError("record-links", "Unexpected hard link count. Check the record "
                              "before editing and rerun after safe reconciliation.", number) from exc
    except (OSError, ValueError) as exc:
        raise CheckpointError("record-read", "Check record access, type and size.", number) from exc


def inspect(root, options):
    positions = {}
    for number, value in enumerate(options.records, 1):
        try:
            if ".." in Path(value).parts:
                raise ValueError
            path = records.safe_path(root, value)
            if path.suffix.lower() != ".md":
                raise ValueError
            positions.setdefault(path.relative_to(root).as_posix(), number)
        except (OSError, ValueError) as exc:
            raise CheckpointError("record-selection", "Use public project-relative Markdown "
                                  "paths without traversal or redirection.", number) from exc
    names = list(positions)

    def fingerprints():
        return {name: fingerprint(root, name, number) for name, number in positions.items()}

    head, branch, status = snapshot(root)
    source = dict(head=head, branch=branch or None,
                  staged=sum(code[0] not in " ?" for code in status.values()),
                  unstaged=sum(code[1] not in " ?" for code in status.values()),
                  untracked=sum(code == "??" for code in status.values()),
                  recovery_comparison="unknown")
    if options.recovered:
        checked_revision(root, options.recovered, head)
        source["recovery_comparison"] = "same-commit" if head == options.recovered else "different-commit"
    changes = Counter()
    if options.base:
        checked_revision(root, options.base, head)
        span = options.base + ".." + head
        source["commits_since_base"] = int(git(root, "rev-list", "--count", span))
        # Count path occurrences in ordinary commits. Merges still count in the total.
        changes.update(git(root, "log", "--no-merges", "--format=", "--name-only",
                           "-z", span, "--", *names).split("\0"))
    hashes = fingerprints()
    source["selected"] = {name: dict(sha256=digest, status=status.get(name, "").strip(),
                                    commits=changes[name] if options.base else None)
                          for name, digest in hashes.items()}
    gate = milestone.check(root, options.milestone, options.known)
    report = records.inspect(root, names)
    counts = Counter(item["code"] for item in report["findings"])
    incomplete = sum(item["level"] == "incomplete" for item in report["findings"])
    if (snapshot(root) != (head, branch, status)
            or hashes != fingerprints()
            or gate != milestone.check(root, options.milestone, options.known)):
        raise CheckpointError("changed-inputs", "Inputs changed. Reconcile the current snapshot and rerun.")
    result = dict(git=source, milestone=gate,
                  records=dict(coverage=report["coverage"], findings=counts,
                               incomplete=incomplete, advisories=report["advisories"]),
                  limits="Local snapshot only. Check actual authority, changed inputs, holds and receipt. "
                         "No remote access, behavioural checks, write or dispatch permission.")
    blocked = incomplete or gate["decision"] == "RECONCILE"
    attention = counts or gate["decision"] != "ALLOW" or gate.get("inline") or status
    return result, 2 if blocked else 1 if attention or source["recovery_comparison"] == "different-commit" else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("milestone")
    parser.add_argument("records", nargs="+", help="explicit public Markdown paths relative to repository root")
    parser.add_argument("--known", action="append", default=[], help="known finished launch ID, repeatable")
    parser.add_argument("--base", help="full earlier commit ID for activity and record counts")
    parser.add_argument("--recovered", help="full commit ID from a separately verified receipt")
    options = parser.parse_args()
    if sys.version_info < (3, 12):
        parser.error("Python 3.12+ required")
    try:
        result, code = inspect(Path.cwd().resolve(), options)
    except CheckpointError as exc:
        result, code = exc.report, 2
    except (OSError, subprocess.SubprocessError):
        result, code = dict(code="access", error="Check Git availability and local read access."), 2
    except (ValueError, RecursionError):
        result, code = dict(code="invalid-input", error="Inspect record encoding and structure."), 2
    print(json.dumps(result, sort_keys=True))
    return code


if __name__ == "__main__":
    sys.exit(main())
