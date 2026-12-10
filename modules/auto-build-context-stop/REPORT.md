# Auto Build context boundary stop — Module Report

- Date: 10 December 2026.
- Build result: Complete with limitations; Ready to try locally.
- Candidate: Auto Build 1.20 / harness 1.40 in this repository. No MealMind installation or live run changed.
- Use boundary: local preview/synthetic tests; this is not a live orchestration verification or release.

## What now works

Before each authorised new progression activity, Auto Build instructions require a local mark/check
of the parent's reported context. The percentage in PROJECT_RULES.md is editable and starts at 75.
At equality or above, the run ends at the completed activity boundary with saved resumption state
and a distinct stopped card directing `$auto-build` in a fresh chat. Unusable telemetry blocks
dispatch with its actual cause. Existing holds, approvals and recovery duties remain binding.

## How you can check this yourself

1. From the project root run `python -B -m unittest discover -s harness/tests -p test_context_guard.py`.
2. Expect 21 passing tests. The low-threshold test uses an isolated 1% setting and verifies STOP;
   the normal PROJECT_RULES setting is unchanged. Other cases check ALLOW, equality, malformed
   data, wrong sessions, report timing and changed window/configuration.
3. Read [the termination-card example](../../ORCHESTRATION_BOLT-ON.md#context-termination-card).
4. A live trial is separate: use a disposable synthetic project and normal Auto Build activation.
   Do not set a running project's threshold to 1% just to demonstrate the feature, or assume that
   installing files starts a run. A configuration/telemetry failure must explain BLOCK, never
   claim the threshold was reached. Report deviations to the agent.

## Tests and review

21 context-guard tests passed; record-validator regression ran 20 tests with one existing platform
skip. Actual desktop mark/check returned ALLOW at normal 75% and STOP with an isolated 1% setting.
An independent read-only reviewer found no critical/high defect; two low issues were fixed and
coverage gaps filled. Evidence, exact commands and correction history: [STATE](STATE.md).

## Limits and next action

The snapshot is one request behind on the tested desktop. Fixed-boundary correlation verifies that
it includes processing after the report, not exact live occupancy. The local log format can change;
unsupported data blocks dispatch. A long activity may compact before the next boundary. The check
is required by instructions, not intercepted/enforced by the host. No live run adherence or automatic
termination has been demonstrated. The completed candidate needs separate review/approval before
installation into an established project. STATUS owns the next optional trial action.

No dependencies, accounts, external services or costs added. No upload performed; local Git recovery
only, with off-machine backup unverified.
