# Auto Build context boundary stop — design

Authority: [conditionally accepted change request DB-047](../decisions/DB-047-auto-build-context-stop.md). Pre-implementation feasibility passed before installing the candidate in this harness. See [evidence](../../modules/auto-build-context-stop/STATE.md), [criteria](../../modules/auto-build-context-stop/SPEC.md) and the authoritative [dispatch procedure/card](../../ORCHESTRATION_BOLT-ON.md#parent-context-boundary-gate). No other project's installed rules or live run is changed.

## Configuration and comparison

Keep one editable setting in PROJECT_RULES.md:

```text
AUTO_BUILD_PARENT_CONTEXT_STOP_PERCENT = 75
```

Support integer percentages 1 through 99. Reject absent, duplicate, malformed or out-of-range settings rather than silently defaulting. Re-read at each dispatch boundary. Compare using integer arithmetic: used_tokens * 100 >= context_window * configured_percent. Stop at equality; changing the reported window changes the threshold. No hard-coded window, cumulative ledger or sum of worker contexts.

## Reader and measurement

Use the existing Python standard library without installing packages. Resolve the explicit parent thread ID to its local session log using read-only metadata where necessary. Verify session identity; reject ambiguous or mismatched identity, including forks pointing at another session's history. Never assume the newest log is the parent.

Read complete token_count events using info.last_token_usage.total_tokens and info.model_context_window. Require nonnegative integer usage and a positive integer window. Return only status, thread ID, timestamp, event position/request correlation where available, used tokens, window and percentage/threshold. Never print or copy transcript contents or secrets. Efficient reverse reading must still establish session identity and handle incomplete trailing writes.

Use two separate tool round trips: mark the latest received tool result or user-message boundary, then check that fixed digest. Match the latest token_count to a token_usage_record using exact per-response and cumulative values, identity and record ordering. The matched response must follow the boundary; permit at most one later unmeasured request with a consistent model. This directly addresses the observed one-request reporting lag. A recent wall-clock timestamp alone is insufficient. If correlation cannot be established, block dispatch and disclose the limitation. Do not repeatedly poll or add requests beyond this bounded mark/check protocol. The check's own request/result adds some context beyond the measured snapshot.

## Dispatch boundary

Apply after run confirmation before the first worker, and after every activity's required closeout before the next launch. Existing authority, holds, approvals, routing validity and backup/recovery requirements remain binding. Continue cannot override this gate. If an activity or delegate is still active or uncertain, reconcile it rather than claim safe closeout.

Valid below-threshold reading permits only the otherwise-authorised launch. At/above threshold ends the run after already-authorised preservation. Missing, inconsistent or untrustworthy telemetry/configuration blocks launch with the actual reason. No worker interruption, replanning or recursive dispatch follows from this check.

## Preservation and restart

Preserve normal run evidence and current records; STATUS owns the next action. Keep snapshot/configuration, stop reason, completed activity identity and outstanding obligations in existing evidence. Backup uses existing authority only; disclose local-only coverage. Ending a run does not complete pending tasks or release holds. Restart requires a fresh chat, Auto Build invocation, fresh report and explicit run confirmation. Existing approvals, attempts and unresolved duties persist.

The termination card is distinct from an executable routing card. Only for this ended run, replace keep-parent-open advice with fresh-chat restart instructions. Existing routing/reminder behaviour elsewhere remains unchanged.

Illustrative card only; these are not live figures:

---

⚙️ **ORCHESTRATION: Finished — parent context threshold reached**

**🛑 AUTO BUILD STOPPED**

**Reason:** Latest reported parent usage reached the configured 75% limit.

**Context snapshot:** 621,300 / 828,400 tokens (75%).

**Stopping threshold:** 75% — editable in PROJECT_RULES.md.

**Work preserved:** [Actual completed activity and evidence; accurate recovery coverage.]

**Next action:** [Unfinished approved activity and first gate, from STATUS.]

**🔄 RESTART: Open a fresh chat in this project and invoke `$auto-build`.**

The new run reads the saved project state, reports the next activity and asks for run confirmation. Existing holds and approvals still apply.

---

For telemetry/configuration failures, show a blocked-check explanation with the cause and remedy. Do not imply a fresh chat alone fixes a broken reader, or claim the threshold was reached without a valid reading.

## Validation and boundaries

Owner condition: perform pre-implementation feasibility checks and use a much lower temporary percentage to demonstrate stopping without filling the context. Use 1% for isolated trial inputs; keep the normal configuration at 75%. Verify the candidate with synthetic dispatch tests before activating operating rules. A live Auto Build trial still requires separate run invocation/confirmation.

Observed timing requires explicit freshness correlation: a token_count line can follow a tool output while describing a request that preceded it. Event timestamp/line ordering alone does not establish that the model processed the report. The read-only feasibility sample matched all 27 token events to response-scoped records; a second round trip covered a fixed boundary with one-request lag. Correlation verifies coverage of the boundary, not exact current occupancy. The measurement remains token_count.last_token_usage.total_tokens. Session filenames can also be duplicated after rollover; resolve the indexed active path and verify session identity.

Use synthetic session logs outside operational session storage. Check below/equal/above threshold, alternate percentages, changed window, missing/zero window, invalid/duplicate settings, wrong parent/fork identity, incomplete tail, missing/misordered telemetry, ignored cumulative totals, preserved holds and unfinished work. Exercise first-launch and between-activity boundaries with a synthetic dispatcher, without spawning actual agents or touching live runs. Check stop-card consistency with activation rules and actual preservation evidence.

This is an instruction-governed dispatch gate, not a host-enforced interceptor or guarantee against compaction within a long activity. Local log access is version-sensitive, not a verified stable public API. Live trials, established-project installations and releases retain their separate gates.
