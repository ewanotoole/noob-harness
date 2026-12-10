# Auto Build context boundary stop — evidence

## Current obligations

- Change request [DB-047](../../docs/decisions/DB-047-auto-build-context-stop.md) implemented in this harness after the required feasibility and low-threshold checks. Normal editable percentage remains 75. Criteria/contract: [SPEC](SPEC.md); plan: [IMPLEMENTATION_PLAN](IMPLEMENTATION_PLAN.md).
- Ready to try locally. Live Auto Build adherence remains unverified; a real run requires its own invocation/report/confirmation. No other-project installation is authorised. This feature is an instruction-governed boundary gate, not a host interceptor or a guarantee against compaction within an activity.
- Recovery: original edited records were tracked and clean before proposal edits; proposal/approval/evidence saved in local checkpoint b5c8e0a, with this implementation saved in the focused local session-closeout checkpoint. No off-machine backup has been performed or verified in this session. Initial Git writes were sandbox-blocked; authorised local checkpoints use normal platform escalation. No public push or clean-template reset is included in DB-047.
- Existing unrelated untracked .agents/skills/harness-audit/ remains untouched.

## Verification log — 10 December 2026

### Proposal-stage historical evidence

Read-only in-memory Python checks, current desktop parent telemetry, no spawned agents, settings changes or installed candidate. Nine comparison/validation cases passed: below/equal/above threshold; changed window; zero window; missing count; invalid percentage; fractional threshold below/above. Trace: below ALLOW, equality STOP, above STOP, changed window ALLOW, invalid inputs BLOCK; remaining two cases ALLOW/STOP respectively.

Observed snapshot at 18:57:00.635 UTC: latest request total 150,071; reported window 828,400; 18.12% usage. Temporary 1% threshold (8,284 tokens) returned STOP. Proposed 75% threshold (621,300) returned ALLOW. These are diagnostic comparisons, not live run termination or proof of dispatch integration. No persistent threshold was changed.

Proposal local links and illustrative 621,300 / 828,400 = 75% checked; git diff --check passed before this evidence update. No implementation tests or independent build review have run.

## Investigation and cumulative attempts

1. Initial diagnostic assumed one filename containing parent ID; assertion failed because two logs matched after session rollover. No files/settings changed. One correction used read-only state_5.sqlite indexed rollout_path and verified session_meta.id against the requested parent. Diagnostic then passed. Preserve this discovered path-resolution requirement in the reader tests.
2. Bounded freshness inspection found token_usage_record emitted after a model tool call and before its output, followed by a token_count event after that output. The count may therefore describe generation before receipt of the latest report. No correction attempted; unresolved design/verification prerequisite, not permission to use timestamp-only freshness. Inspect response-scoped usage and/or a bounded two-read protocol, retaining a fixed report boundary; then test pre-report and post-report snapshots before reader implementation/activation.

## Scope and next implementation

### Implementation test correction history

Initial 17-test run encountered Windows cleanup errors because SQLite connection context managers commit/rollback but do not close handles. Correction 1: explicitly close read-only production connections and synthetic fixture connections; fixture writes use autocommit. Rerun: 17/17 passed. No operational data changed; zero failed corrective attempts. Independent review found a low controlled-error gap for nested JSON: added RecursionError handling and its regression. Added bounded-tail, rollover and live-setting-reread cases; 21/21 passed. No test weakened or removed.

Design/criteria: [context stop design](../../docs/maintenance/auto-build-context-stop.md). One bounded outcome: local reader, editable 75% configuration, pre-launch gate, distinct stopped card and fresh-chat restart. Parent only; no watchdog, live interruption, automatic chat creation, external upload or MealMind update. STATUS owns the next action. The starting installed versions were Auto Build 1.19 / harness 1.39; this repository's candidate is Auto Build 1.20 / harness 1.40.

### Pre-implementation freshness check and owner direction

Owner follow-up, verbatim: “Let's do the check, then look to implemenation”. Read-only sampling matched 27/27 token_count events with preceding token_usage_record per-response and cumulative values. Latest reading lagged one model request: 174,590 versus newest response 181,358 tokens. A subsequent tool round trip covered the fixed boundary, with one-request lag, measured 181,358 / 828,400 and temporary 1% STOP. This established the bounded mark/check method before adding code or active dispatch rules. The timestamp-only approach was not implemented; investigation item 2 above is resolved by explicit correlation and a fixed boundary.

### Candidate verification

- `python -B -m unittest discover -s harness/tests -p test_context_guard.py`: 21 tests, OK. CLI subprocess ALLOW/STOP/BLOCK exit-code checks included. Synthetic temporary 1% STOP caused no stand-in next launch and left normal configuration unchanged. No actual worker was launched; holds/authority precedence is a policy-review result, not host-enforcement evidence.
- `python -B -m unittest discover -s harness/tests -p test_validate_records.py`: 20 tests, OK, one pre-existing platform-dependent skip. No changed test was skipped.
- Actual helper mark/check, normal configuration: ALLOW, 204,985 / 828,400 (24.74%), stop 75%, threshold 621,300, boundary covered, one unmeasured request; snapshot 19:09:45.185 UTC.
- Actual helper check with isolated `.local/context-stop-trial/PROJECT_RULES.md` at 1%: STOP, 208,235 / 828,400 (25.14%), threshold 8,284, boundary covered, one unmeasured request; snapshot 19:10:02.974 UTC. Read-only operational telemetry; no run stopped/launched, root percentage unchanged. Trial fixture contains only the numeric setting and is reproducible, not sole evidence.
- Independent review: /root/context_guard_review, inherited settings with no overrides, read-only code/tests then C4/C5 production instructions. No critical/high findings. Low controlled JSON failure fixed with test; low Finished-card reminder ambiguity resolved in bolt-on and operating policy. Coverage gaps for bounded tail/index rollover were filled with tests. Reviewer did not execute tests or inspect private runtime state. Parent verified fixes against sources; final factual record updates use structured self-review.
- New dependencies/services/costs: none. Data destinations: none. Candidate code reads only the explicit parent's indexed session, bounded metadata/tail, and configuration; JSON/error output excludes transcript contents. Actual live Auto Build dispatch/termination, performance benchmarks and established-project adoption: not run.
- Completion record checks: `python -B harness/validate_records.py --root .` with the 16 explicitly changed Markdown records: 16 inspected, 0 findings. Parent semantic reconciliation checked C1–C6 against helper/tests, operating rules, card, setup/human guidance and evidence. Original line endings preserved on unchanged README/bolt-on lines; `git -c core.whitespace=cr-at-eol diff --check` passed (existing Windows CRLF accepted). Archived DB-047 unchanged. Prior handover is recoverable in 3aff3a3; lasting evidence remains here. Return from change-feature/build-next: bounded implementation complete with documented limits; [REPORT](REPORT.md) delivered. No critical/high defect or missing acceptance check remains within the synthetic/local scope. Live trial and other-project adoption remain separate.
