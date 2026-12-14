"""Read-only Auto Build parent-context gate. No transcript text is returned."""

import argparse
from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3


MAX_TAIL = 16 * 1024 * 1024
MAX_META = 1024 * 1024
SETTING = "AUTO_BUILD_PARENT_CONTEXT_STOP_PERCENT"


class GuardError(Exception):
    pass


def percentage(root):
    text = (Path(root) / "PROJECT_RULES.md").read_text(encoding="utf-8")
    lines = [s.strip() for s in text.splitlines() if s.strip().startswith(SETTING)]
    if len(lines) != 1:
        raise GuardError("missing_or_duplicate_percentage")
    match = re.fullmatch(SETTING + r"\s*=\s*([0-9]+)", lines[0])
    if not match or not 1 <= int(match[1]) <= 99:
        raise GuardError("invalid_percentage")
    return int(match[1])


def integer(value, positive=False):
    if type(value) is not int or value < (1 if positive else 0):
        raise GuardError("invalid_usage_or_window")
    return value


def usage_totals(record):
    """Check both halves of a response even when its snapshot has yet to arrive."""
    for field in ("usage", "thread_token_usage"):
        counts = record.get(field)
        if not isinstance(counts, dict):
            raise GuardError("usage_unavailable")
        integer(counts.get("total_tokens"))


def indexed_path(home, thread):
    if not thread or not re.fullmatch(r"[a-zA-Z0-9_-]{1,128}", thread):
        raise GuardError("invalid_thread_id")
    home = Path(home).resolve()
    with closing(sqlite3.connect((home / "state_5.sqlite").as_uri() + "?mode=ro", uri=True)) as db:
        rows = db.execute("SELECT rollout_path FROM threads WHERE id=?", (thread,)).fetchall()
    if len(rows) != 1:
        raise GuardError("missing_or_ambiguous_thread")
    raw = rows[0][0]
    if raw.startswith("\\\\?\\"):
        raw = raw[4:]
    path = Path(raw).resolve()
    if not path.is_relative_to(home / "sessions"):
        raise GuardError("rollout_outside_sessions")
    return path


def events(path, thread):
    """Read identity plus a bounded tail; never infer identity from a filename."""
    with path.open("rb") as f:
        first = f.readline(MAX_META + 1)
        if len(first) > MAX_META or not first.endswith(b"\n"):
            raise GuardError("invalid_session_metadata")
        meta = json.loads(first)
        if meta.get("type") != "session_meta" or meta.get("payload", {}).get("id") != thread:
            raise GuardError("session_identity_mismatch")
        f.seek(0, 2)
        end = f.tell()
        start = max(0, end - MAX_TAIL)
        f.seek(start)
        if start:
            f.readline()  # Discard the line intersected by the bounded tail.
        data = f.read(MAX_TAIL)
    if data and not data.endswith(b"\n"):
        raise GuardError("incomplete_log_tail")
    result = []
    for line in data.splitlines():
        if not line:
            continue
        event = json.loads(line)
        if not isinstance(event, dict) or not isinstance(event.get("payload"), dict):
            raise GuardError("invalid_event_shape")
        result.append((event, hashlib.sha256(line).hexdigest()))
    return result


def read_session(home, thread):
    path = indexed_path(home, thread)
    result = events(path, thread)
    if indexed_path(home, thread) != path:
        raise GuardError("session_changed_during_read")
    return result


def is_boundary(event):
    payload = event["payload"]
    return (event.get("type") == "response_item" and
            (payload.get("type") in ("function_call_output", "custom_tool_call_output") or
             (payload.get("type") == "message" and payload.get("role") == "user"))) or (
        event.get("type") == "event_msg" and payload.get("type") == "user_message")


def mark(rows, thread):
    for event, digest in reversed(rows):
        if is_boundary(event):
            return {"status": "MARKED", "thread_id": thread, "boundary": digest}
    raise GuardError("boundary_unavailable")


def check(rows, thread, boundary, percent):
    if not re.fullmatch(r"[0-9a-f]{64}", boundary or ""):
        raise GuardError("invalid_boundary")
    positions = [n for n, (e, h) in enumerate(rows) if h == boundary and is_boundary(e)]
    if len(positions) != 1:
        raise GuardError("boundary_missing_or_ambiguous")
    snapshots = [(n, e) for n, (e, h) in enumerate(rows)
                 if e.get("type") == "event_msg" and e["payload"].get("type") == "token_count"]
    if not snapshots:
        raise GuardError("usage_unavailable")
    sn, snapshot = snapshots[-1]
    info = snapshot["payload"].get("info")
    if not isinstance(info, dict):
        raise GuardError("usage_unavailable")
    last = info.get("last_token_usage")
    cumulative = info.get("total_token_usage")
    if not isinstance(last, dict) or not isinstance(cumulative, dict):
        raise GuardError("usage_unavailable")
    integer(cumulative.get("total_tokens"))
    used = integer(last.get("total_tokens"))
    window = integer(info.get("model_context_window"), positive=True)
    records = [(n, e["payload"]) for n, (e, h) in enumerate(rows)
               if e.get("type") == "token_usage_record"]
    matches = [(n, r) for n, r in records if n < sn and r.get("thread_id") == thread
               and r.get("session_id") == thread and r.get("usage") == last
               and r.get("thread_token_usage") == cumulative]
    if not matches:
        raise GuardError("response_correlation_unavailable")
    rn, record = matches[-1]
    # Python equality alone also matches booleans and floats to integer counts.
    usage_totals(record)
    if rn <= positions[0]:
        raise GuardError("snapshot_precedes_boundary")
    newer = [(n, r) for n, r in records if n > rn]
    if len(newer) > 1:
        raise GuardError("snapshot_lag_exceeded")
    if not record.get("model") or any(r.get("model") != record["model"] or
                                      r.get("thread_id") != thread or
                                      r.get("session_id") != thread for n, r in newer):
        raise GuardError("model_or_identity_changed")
    for _, pending in newer:
        usage_totals(pending)
    if any(n > rn and (e.get("type") == "compacted" or
                       e["payload"].get("type") in ("context_compacted", "contextCompaction"))
           for n, (e, h) in enumerate(rows)):
        raise GuardError("compaction_after_snapshot")
    decision = "STOP" if used * 100 >= window * percent else "ALLOW"
    return {"status": decision, "thread_id": thread,
            "reported_at": snapshot.get("timestamp"), "used_tokens": used,
            "context_window": window, "used_percent": round(100 * used / window, 2),
            "stop_percent": percent, "threshold_tokens": (window * percent + 99) // 100,
            "unmeasured_requests": len(newer), "boundary_covered": True,
            "source": "token_count.last_token_usage.total_tokens"}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("mark", "check"))
    parser.add_argument("--boundary")
    parser.add_argument("--thread-id", default=os.environ.get("CODEX_THREAD_ID"))
    parser.add_argument("--codex-home", default=os.environ.get("CODEX_HOME", str(Path.home() / ".codex")))
    parser.add_argument("--project-root", default=".")
    args = parser.parse_args(argv)
    try:
        rows = read_session(args.codex_home, args.thread_id)
        result = mark(rows, args.thread_id) if args.mode == "mark" else check(
            rows, args.thread_id, args.boundary, percentage(args.project_root))
    except GuardError as exc:
        result = {"status": "BLOCK", "reason": str(exc)}
    except (OSError, sqlite3.Error, ValueError, TypeError, KeyError, AttributeError, OverflowError, RecursionError):
        result = {"status": "BLOCK", "reason": "telemetry_or_configuration_unreadable"}
    print(json.dumps(result, separators=(",", ":")))
    return {"MARKED": 0, "ALLOW": 0, "STOP": 10, "BLOCK": 20}[result["status"]]


if __name__ == "__main__":
    raise SystemExit(main())
