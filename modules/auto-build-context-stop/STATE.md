# Auto Build context boundary stop — evidence

## Current obligations

- Change request [DB-047](../../docs/decisions/DB-047-auto-build-context-stop.md) accepted with pre-implementation checks and a low temporary test threshold. No active rule, percentage setting or reader implementation is installed.
- Snapshot freshness must be established before activation. Local log timestamp/order alone is insufficient; see investigation below. No live Auto Build trial or other-project installation is authorised.
- Recovery: original edited records were tracked and clean before proposal edits; proposal/approval/evidence saved in local checkpoint b5c8e0a. No off-machine backup has been performed or verified in this session. Initial Git writes were sandbox-blocked; the authorised local checkpoint succeeded through normal platform escalation.
- Existing unrelated untracked .agents/skills/harness-audit/ remains untouched.

## Verification log — 10 December 2026

Read-only in-memory Python checks, current desktop parent telemetry, no spawned agents, settings changes or installed candidate. Nine comparison/validation cases passed: below/equal/above threshold; changed window; zero window; missing count; invalid percentage; fractional threshold below/above. Trace: below ALLOW, equality STOP, above STOP, changed window ALLOW, invalid inputs BLOCK; remaining two cases ALLOW/STOP respectively.

Observed snapshot at 18:57:00.635 UTC: latest request total 150,071; reported window 828,400; 18.12% usage. Temporary 1% threshold (8,284 tokens) returned STOP. Proposed 75% threshold (621,300) returned ALLOW. These are diagnostic comparisons, not live run termination or proof of dispatch integration. No persistent threshold was changed.

Proposal local links and illustrative 621,300 / 828,400 = 75% checked; git diff --check passed before this evidence update. No implementation tests or independent build review have run.

## Investigation and cumulative attempts

1. Initial diagnostic assumed one filename containing parent ID; assertion failed because two logs matched after session rollover. No files/settings changed. One correction used read-only state_5.sqlite indexed rollout_path and verified session_meta.id against the requested parent. Diagnostic then passed. Preserve this discovered path-resolution requirement in the reader tests.
2. Bounded freshness inspection found token_usage_record emitted after a model tool call and before its output, followed by a token_count event after that output. The count may therefore describe generation before receipt of the latest report. No correction attempted; unresolved design/verification prerequisite, not permission to use timestamp-only freshness. Inspect response-scoped usage and/or a bounded two-read protocol, retaining a fixed report boundary; then test pre-report and post-report snapshots before reader implementation/activation.

## Scope and next implementation

Design/criteria: [context stop design](../../docs/maintenance/auto-build-context-stop.md). One bounded outcome: local reader, editable 75% configuration, pre-launch gate, distinct stopped card and fresh-chat restart. Parent only; no watchdog, live interruption, automatic chat creation, external upload or MealMind update. STATUS owns the next action. Use change-feature/build-next after the freshness feasibility check, preserving approved scope. Installed Auto Build remains 1.19 / harness 1.39.
