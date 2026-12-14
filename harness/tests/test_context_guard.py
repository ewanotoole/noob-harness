"""Synthetic local logs only: no real agents or operational Codex state."""
import contextlib
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "context_guard.py"
spec = importlib.util.spec_from_file_location("context_guard", SCRIPT)
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


class ContextGuardTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix="context-guard-synthetic-")
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.home = self.root / "codex"
        (self.home / "sessions").mkdir(parents=True)
        self.path = self.home / "sessions" / "fixture.jsonl"
        self.thread = "parent-test"
        self.rules = self.root / "PROJECT_RULES.md"
        self.rules.write_text(guard.SETTING + " = 75\n", encoding="utf-8")
        with contextlib.closing(sqlite3.connect(self.home / "state_5.sqlite", isolation_level=None)) as db:
            db.execute("CREATE TABLE threads(id TEXT, rollout_path TEXT)")
            db.execute("INSERT INTO threads VALUES(?,?)", (self.thread, str(self.path)))
        self.data = [{"type": "session_meta", "payload": {"id": self.thread}}]
        self.boundary_event = {"type": "response_item", "payload": {
            "type": "custom_tool_call_output", "call_id": "report", "output": "PRIVATE_SENTINEL"}}
        self.data.append(self.boundary_event)
        self.append_usage(74)
        self.write()
        self.boundary = guard.mark(self.read(), self.thread)["boundary"]

    def append_usage(self, used, window=100, model="model-a"):
        usage = {"total_tokens": used, "input_tokens": used, "output_tokens": 0}
        total = {"total_tokens": used * 1000}
        self.data.extend([
            {"type": "token_usage_record", "payload": {"thread_id": self.thread,
             "session_id": self.thread, "model": model, "usage": usage, "thread_token_usage": total}},
            {"type": "event_msg", "timestamp": "2026-12-10T19:00:00Z", "payload": {
             "type": "token_count", "info": {"last_token_usage": usage,
             "total_token_usage": total, "model_context_window": window}}}])

    def write(self):
        self.path.write_bytes(b"".join(json.dumps(e).encode() + b"\n" for e in self.data))

    def read(self):
        return guard.read_session(self.home, self.thread)

    def decision(self):
        self.write()
        return guard.check(self.read(), self.thread, self.boundary, guard.percentage(self.root))

    def run_cli(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = guard.main([*args, "--thread-id", self.thread, "--codex-home", str(self.home),
                               "--project-root", str(self.root)])
        self.assertNotIn("PRIVATE_SENTINEL", out.getvalue())
        return code, json.loads(out.getvalue())

    def test_below_equal_above_and_window_change(self):
        for used, window, expected in [(74, 100, "ALLOW"), (75, 100, "STOP"),
                                        (76, 100, "STOP"), (75, 200, "ALLOW")]:
            with self.subTest(used=used, window=window):
                self.append_usage(used, window)
                self.assertEqual(self.decision()["status"], expected)

    def test_fractional_threshold_uses_exact_integer_comparison(self):
        self.append_usage(2, 3)
        self.assertEqual(self.decision()["status"], "ALLOW")
        self.append_usage(3, 3)
        self.assertEqual(self.decision()["status"], "STOP")
        self.assertEqual(self.decision()["threshold_tokens"], 3)

    def test_low_threshold_blocks_dispatch_and_does_not_change_default(self):
        normal_rules = (SCRIPT.parents[1] / "PROJECT_RULES.md").read_text()
        self.rules.write_text(guard.SETTING + " = 1\n", encoding="utf-8")
        code, result = self.run_cli("check", "--boundary", self.boundary)
        self.assertEqual((code, result["status"]), (10, "STOP"))
        launches = []
        if code == 0 and result["status"] == "ALLOW":
            launches.append("synthetic-next-worker")
        self.assertEqual(launches, [])
        self.assertEqual(normal_rules, (SCRIPT.parents[1] / "PROJECT_RULES.md").read_text())

    def test_first_and_next_boundary_need_own_post_boundary_measurement(self):
        for kind in ["user_message", "custom_tool_call_output"]:
            with self.subTest(kind=kind):
                event = {"type": "event_msg" if kind == "user_message" else "response_item",
                         "payload": {"type": kind, "call_id": kind}}
                self.data.append(event)
                self.write()
                b = guard.mark(self.read(), self.thread)["boundary"]
                with self.assertRaisesRegex(guard.GuardError, "snapshot_precedes_boundary"):
                    guard.check(self.read(), self.thread, b, 75)
                self.append_usage(70)
                self.write()
                self.assertEqual(guard.check(self.read(), self.thread, b, 75)["status"], "ALLOW")

    def test_count_after_report_but_response_before_report_is_rejected(self):
        self.data.insert(-1, self.data.pop(1))
        with self.assertRaisesRegex(guard.GuardError, "snapshot_precedes_boundary"):
            self.decision()

    def test_one_pending_request_allowed_two_blocked(self):
        record = dict(self.data[-2])
        self.data.append(record)
        self.assertEqual(self.decision()["unmeasured_requests"], 1)
        self.data.append(record)
        with self.assertRaisesRegex(guard.GuardError, "snapshot_lag_exceeded"):
            self.decision()

    def test_delay_requires_valid_newer_response(self):
        payload = self.data[-2]["payload"]
        for key in ("usage", "thread_token_usage"):
            for invalid in (None, {}, {"total_tokens": False}, {"total_tokens": -1}):
                with self.subTest(key=key, invalid=invalid):
                    self.data.append({"type": "token_usage_record",
                                      "payload": {**payload, key: invalid}})
                    try:
                        with self.assertRaises(guard.GuardError):
                            self.decision()
                    finally:
                        self.data.pop()

    def test_model_change_blocks_old_window(self):
        self.data.append({"type": "token_usage_record", "payload": {
            "thread_id": self.thread, "session_id": self.thread, "model": "different"}})
        with self.assertRaisesRegex(guard.GuardError, "model_or_identity_changed"):
            self.decision()

    def test_compaction_after_measurement_blocks(self):
        self.data.append({"type": "compacted", "payload": {}})
        with self.assertRaisesRegex(guard.GuardError, "compaction_after_snapshot"):
            self.decision()

    def test_missing_or_mismatched_response_record_blocks(self):
        self.data[-2]["payload"]["thread_id"] = "other"
        with self.assertRaisesRegex(guard.GuardError, "response_correlation_unavailable"):
            self.decision()

    def test_latest_invalid_count_never_falls_back(self):
        self.data.append({"type": "event_msg", "payload": {"type": "token_count"}})
        for value in (None, [], {}, "unknown"):
            self.data[-1]["payload"]["info"] = value
            with self.assertRaises(guard.GuardError):
                self.decision()

    def test_missing_or_invalid_totals_do_not_correlate(self):
        record, info = self.data[-2]["payload"], self.data[-1]["payload"]["info"]
        del record["thread_token_usage"], info["total_token_usage"]
        with self.assertRaises(guard.GuardError):
            self.decision()
        for value in (None, {}, {"total_tokens": False}, {"total_tokens": -1}):
            record["thread_token_usage"] = info["total_token_usage"] = value
            with self.assertRaises(guard.GuardError):
                self.decision()

    def test_cumulative_total_not_used(self):
        self.assertEqual(self.decision()["used_tokens"], 74)
        self.assertEqual(self.decision()["status"], "ALLOW")

    def test_invalid_percentage_settings(self):
        for value in ["", "0", "100", "75.0", "True", "75\n" + guard.SETTING + " = 75"]:
            self.rules.write_text(guard.SETTING + " = " + value, encoding="utf-8")
            with self.subTest(value=value), self.assertRaises(guard.GuardError):
                guard.percentage(self.root)

    def test_invalid_usage_or_window(self):
        for used, window in [(None, 100), (-1, 100), (True, 100), (1, 0), (1, None)]:
            self.append_usage(1)
            self.data[-1]["payload"]["info"]["last_token_usage"]["total_tokens"] = used
            self.data[-1]["payload"]["info"]["model_context_window"] = window
            with self.subTest(used=used, window=window), self.assertRaises(guard.GuardError):
                self.decision()

    def test_session_identity_and_outside_path_block(self):
        self.data[0]["payload"]["id"] = "other"
        self.write()
        self.assertEqual(self.run_cli("mark")[1]["reason"], "session_identity_mismatch")
        with contextlib.closing(sqlite3.connect(self.home / "state_5.sqlite", isolation_level=None)) as db:
            db.execute("UPDATE threads SET rollout_path=?", (str(self.root / "secret.txt"),))
        self.assertEqual(self.run_cli("mark")[1]["reason"], "rollout_outside_sessions")

    def test_index_resolves_duplicate_filename_candidates(self):
        (self.path.parent / (self.thread + "-old.jsonl")).write_text("not a session")
        self.assertEqual(guard.indexed_path(self.home, self.thread), self.path.resolve())

    def test_partial_tail_and_missing_boundary_block(self):
        with self.path.open("ab") as f:
            f.write(b'{"incomplete":')
        self.assertEqual(self.run_cli("check", "--boundary", self.boundary)[1]["reason"], "incomplete_log_tail")
        self.write()
        self.assertEqual(self.run_cli("check", "--boundary", "0" * 64)[0], 20)

    def test_missing_index_and_bad_json_are_controlled(self):
        self.path.write_text("not json\n")
        code, value = self.run_cli("mark")
        self.assertEqual((code, value["status"]), (20, "BLOCK"))
        with contextlib.closing(sqlite3.connect(self.home / "state_5.sqlite", isolation_level=None)) as db:
            db.execute("DELETE FROM threads")
        self.assertEqual(self.run_cli("mark")[1]["reason"], "missing_or_ambiguous_thread")

    def test_cli_subprocess_mark_check_exit_codes(self):
        base = [sys.executable, "-B", str(SCRIPT)]
        args = ["--thread-id", self.thread, "--codex-home", str(self.home),
                "--project-root", str(self.root)]
        marked = subprocess.run(base + ["mark"] + args, capture_output=True, text=True)
        self.assertEqual(marked.returncode, 0)
        boundary = json.loads(marked.stdout)["boundary"]
        self.assertEqual(subprocess.run(base + ["check", "--boundary", boundary] + args,
                                       capture_output=True).returncode, 0)
        self.append_usage(75)
        self.write()
        self.assertEqual(subprocess.run(base + ["check", "--boundary", boundary] + args,
                                       capture_output=True).returncode, 10)
        self.assertEqual(subprocess.run(base + ["check", "--boundary", "bad"] + args,
                                       capture_output=True).returncode, 20)

    def test_deeply_nested_incompatible_log_returns_block_without_traceback(self):
        with self.path.open("ab") as f:
            f.write(b'[' * 2000 + b'0' + b']' * 2000 + b'\n')
        self.assertEqual(self.run_cli("mark")[0], 20)

    def test_bounded_tail_missing_boundary_blocks(self):
        with patch.object(guard, "MAX_TAIL", 700):
            for _ in range(15):
                self.append_usage(74)
            self.write()
            self.assertEqual(self.run_cli("check", "--boundary", self.boundary)[0], 20)

    def test_rollover_during_read_blocks(self):
        with patch.object(guard, "indexed_path", side_effect=[self.path, self.path.parent / "new.jsonl"]):
            self.assertEqual(self.run_cli("mark")[1]["reason"], "session_changed_during_read")

    def test_rule_setting_is_reread_each_time(self):
        self.assertEqual(self.run_cli("check", "--boundary", self.boundary)[1]["status"], "ALLOW")
        self.rules.write_text(guard.SETTING + " = 70\n", encoding="utf-8")
        self.assertEqual(self.run_cli("check", "--boundary", self.boundary)[1]["status"], "STOP")


if __name__ == "__main__":
    unittest.main()
