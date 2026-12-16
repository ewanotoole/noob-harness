# Implementation and checks

Apply [shared implementation checks](../../../../harness/09-completion.md#shared-implementation-checks) on both single-session and task routes before implementation. Keep the task entry and bug reproduction rules. Planning alone requires the relevant design and record checks.

### 4. Verify prerequisites and contracts

- Confirm required dependencies are ready.
- Check the module's consumed and provided contracts (where contracts exist for this tier).
- Verify that the plan does not contradict the approved architecture.
- If a needed contract is missing or ambiguous, draft it and obtain review or approval before building
  dependent behaviour.

### 5. Implement in small steps

- In a task session, implement only the active task: write or confirm its named checks first and see them fail for
  the right reason, then implement. Correct a wrong card within approved criteria, contracts and boundaries and
  note why; anything more follows `AGENTS.md` sections 7 and 10.
- Make focused changes consistent with project conventions, in framework-appropriate locations.
- Avoid unrelated refactoring.
- Validate inputs and handle expected errors.
- Add routine dependencies under section 10; non-routine dependencies require recorded approval
  before installation. List added dependencies and their purpose/licence in the report.
- Keep user-facing behaviour aligned with approved requirements. For a new screen or changed
  journey, use [product-design](../../product-design/SKILL.md) before implementation and compare
  the result with the agreed reference at the existing review. Check [who decides](../../../../harness/10-autonomy.md#who-decides)
  before adopting a departure.

### 6. Test continuously

For attendance subject to a binding time limit include the [complete fictional walkthrough](../../../../harness/OUTCOMES.md#9-design-attended-tests-for-recovery) in the existing checks. Verify timing evidence before handing off for live use.

After each meaningful change, run the smallest relevant checks (commands in `TESTING_STRATEGY.md`):
unit tests, lint and static checks, contract tests where they exist, relevant integration and regression
tests. Record exact commands and actual outcomes in the module `STATE.md`. If a test cannot run, state
why. For checks supporting completion, retain the concise result trace or evidence gap required by
`TESTING_STRATEGY.md`. Do not imply an unrun check passed.

For a new or changed user interaction, use the applicable [interface checks](../../../../harness/UI.md).
For a connected journey, [trace the result to its consumer](../../../../harness/14-integration.md#trace-the-result-to-its-consumer).
Use these within the relevant checks above. Skip unrelated guidance.

### 7. Debug and recover

Follow `AGENTS.md` section 13. When causes compete, [compare their predictions](../../../../harness/13-debugging.md#when-more-than-one-cause-fits).
Log attempts from the first attempt in the module `STATE.md`. After
two unsuccessful, materially different attempts, stop the modification loop and prepare a **Blocked
brief**. Distinguish diagnostic problems from access/environment/product blockers. An owner-authorised diagnostic pass and any justified correction follow section 13's
bounded procedure; never reset attempt history or begin another automatic retry cycle. Never remove
or weaken a test to obtain a pass.

### 8. Review security and quality

Consider input validation, access control, sensitive data, secret handling, dependency risk, error
messages and logging (`AGENTS.md` section 15). For affected protections, [check enforcement](../../../../harness/15-security.md#check-the-protection-on-the-affected-path).
Review the diff for unintended changes, hard-coded
secrets, debug leftovers and unrelated edits. Do not claim a security audit unless one was performed.

### Verification and record evidence

Follow [verification quality](../../../../harness/RECORD_VALIDATION.md). Name the failure each
material check detects and record the tested candidate/environment with observed results in STATE.
Assess changed inputs before reusing evidence; preserve mandatory baselines and retry limits.

### Bounded specialist questions

Use [specialist support](specialists.md) only for a useful bounded investigation or verification
question. The worker owns edits/tests/records, verifies findings against current sources and carries
attempt histories and holds. No specialist implementation or further delegation; no context-driven
decomposition. Optional unavailability falls back to authorised work; required reviews remain.

### Verification scope and effort

Apply the [shared verification and effort instructions](../../../../harness/08-modules.md#verification-effort-checkpoint) at entry and checkpoints, before suite construction or further investment, and during long batches. Keep this phase's specific checks.
