## 13. Testing, debugging and blocked work

Follow `TESTING_STRATEGY.md`. Use the smallest relevant test first, then broader regression checks.

### Defect severity

This shared scale remains authoritative when project-specific testing records are customised.

- **Critical:** Data loss, major security exposure, or core application unusable.
- **High:** Important workflow unavailable or serious incorrect behaviour.
- **Medium:** Material inconvenience with a workaround.
- **Low:** Minor issue or cosmetic defect.

Project examples may clarify this scale without weakening it. Critical/high defects block completion
under section 9; status labels alone do not prove a defect resolved.

### Diagnosis and correction

When a defect occurs (the `fix-bug` skill runs this procedure, adding triage and a failing test first):

1. Reproduce it and capture the exact error or failing behaviour.
2. Identify the affected code and likely root cause.
3. Separate confirmed facts from hypotheses.
4. Propose the smallest safe correction.
5. Implement the correction.
6. Run the failing test or reproduction again.
7. Run relevant regression tests.
8. Record cause, fix and evidence in the module's `STATE.md`.

Never disable, weaken or delete a test merely to make the suite pass. If a test is incorrect, explain
why and replace it with a valid test.

### When you are stuck

After **two unsuccessful, materially different attempts** at the same issue, stop the modification
loop and prepare a **Blocked brief**. Do not continue merely because another model or chat is
available. Log attempts from the first attempt in the module `STATE.md`: defect ID, approach,
evidence, result, changes/recovery, model/effort if observable, and cumulative count. Preserve this
history across chats, compaction, handoffs and model/effort changes; switching never resets it.
Keep diagnostic-pass IDs separate from the cumulative corrective-attempt count. Reconstruct missing
history before retrying; disclose Unknown rather than treating it as zero. Repeating a failed approach
is not a new diagnostic path and does not justify further speculative work.

First distinguish a reasoning/diagnosis problem from missing access, tools, service availability,
missing evidence or an unresolved product decision. The owner should choose a supported next step,
not be expected to solve the technical problem. In the **Blocked brief**, explain:

- What you were trying to do and what is happening, without jargon.
- What you tried, in a line or two.
- Options with a recommendation, normally from: try a different approach (say which); get an
  independent second opinion (fresh session, another tool or a specialist); set this aside and
  continue with other work; or reduce or change the scope.
- Link to the technical evidence (exact errors, attempts, hypotheses) as an annex.

Where a fresh diagnostic session may help, explain why; follow the bounded process below.

For an owner-authorised escalation, record **one bounded diagnostic pass** in `STATE.md` before it
starts: the question, evidence to inspect, allowed actions, success/stop conditions and return point.
Default to inspection or safe isolated checks; no speculative code or live changes. The user changes
model/effort if desired. The diagnostic outcome must identify new evidence and a testable hypothesis
before any further fix. At most one justified corrective attempt may follow that pass within existing
scope and approvals; any new gated action still needs approval. Record its test result and cumulative
history. If no useful new evidence emerges or that correction fails, stop and prepare a new Blocked
brief with specialist/environment/scope options, linking the earlier escalation approval and the same
attempt history. Never reopen or rewrite an archived brief. Do not automatically start another escalation cycle.
Further work requires a separately agreed plan, not a refreshed two-attempt allowance.
