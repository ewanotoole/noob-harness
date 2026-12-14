# Auto Build context boundary stop

Approval: [DB-047](../../docs/decisions/DB-047-auto-build-context-stop.md). Requirements for this harness-maintenance feature live here; product template requirements remain uninitialised.

## Subject navigation

- [Original scope and checks](#acceptance-criteria) and [design contract and limits](#contract).
- [Owner check for the original version](REPORT.md#how-you-can-check-this-yourself) and [initial approval](../../docs/decisions/DB-047-auto-build-context-stop.md).
- [Current configuration](../../PROJECT_RULES.md#auto-build-parent-context-limit) and [current checks](../document-maintenance/STATE.md#delivery-and-records). The 75% examples below describe the original installation.

## Acceptance criteria

- C1: Read the explicit parent thread's indexed local rollout, verify session identity and never output transcript contents. Reject wrong/ambiguous/missing state. Bound reads and return a controlled BLOCK on incompatible input.
- C2: Read one editable PROJECT_RULES integer AUTO_BUILD_PARENT_CONTEXT_STOP_PERCENT (initially 75; supported 1–99). Compare latest reported context usage with the reported window using exact integer arithmetic; equality stops. Cumulative usage and worker totals are never the comparison input.
- C3: Mark a fixed received-report/confirmation boundary, then check in a later tool round trip. Match token_count to response-level token_usage_record and require the matched response to follow the fixed boundary. Permit at most one unmeasured model request, with a consistent model; reject unverified freshness/compaction/rollover. No repeated polling.
- C4: Gate before the first and each following progression-worker launch after required closeout. ALLOW is only token eligibility and never waives holds, run consent, approvals, routing validity, unfinished invocations or backups. STOP/BLOCK prohibit dispatch. No live worker interruption or new task decomposition.
- C5: Threshold STOP preserves resumable evidence and displays a separate Finished/Auto Build stopped card with reason, measured usage/window/percentage, configured limit, actual preservation/next action and explicit fresh-chat $auto-build restart. A new run still needs fresh report/confirmation. BLOCK identifies its own cause and remedy, without claiming the threshold was reached.
- C6: Demonstrate low-threshold behaviour before active rules: 1% STOP while the normal 75% setting is preserved. Synthetic integration checks test first/next dispatch boundaries without launching agents; live compliance remains unverified.

## Contract

CLI: python -B harness/context_guard.py mark, then check --boundary <returned digest>. Explicit --thread-id/--codex-home/--project-root are supported for isolated fixtures; normal invocation uses CODEX_THREAD_ID, CODEX_HOME or the user's .codex directory, and the supplied project root. mark returns only a fixed boundary digest and thread identity. check returns numeric snapshot metadata and ALLOW (exit 0), STOP (exit 10) or BLOCK (exit 20). Errors have fixed reason codes, never raw exception/transcript text. A decision is valid only for the immediate next otherwise-authorised launch; changes of report, consent, model, holds or session require reassessment.

The local log format is version-sensitive. A reported window is not the effective compaction trigger; this boundary mechanism does not guarantee avoiding compaction during a long activity. Detailed procedure/card: [design](../../docs/maintenance/auto-build-context-stop.md).
