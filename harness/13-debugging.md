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

#### When more than one cause fits

During diagnosis, ask what observation would change the proposed fix. For each plausible cause,
predict what you would see and what would rule it out. Prefer the smallest authorised observation
that separates the predictions. Start with existing evidence or compare a working case with a
failing one, changing one relevant condition at a time. If the cause is clear, skip this comparison.

For example, a saved title still looks old. In an isolated fixture, compare the saved value with
the value the view received. A new saved value rules out a missing write for that example.
If storage is current but the view receives an old value, check the read or refresh path.
If the view receives the new value but still shows the old one, check display logic. If the observation cannot distinguish the causes, keep them open. Carry useful evidence
into the existing defect entry. Never replay an uncertain write or use diagnosis to extend
[attempt limits](#when-you-are-stuck).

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


### Bounded edge-case reviews

Before a review, identify the candidate, approved criteria, supported conditions, relevant
invariants (properties that must remain true), review boundaries and required checks. Discovery
and triage precede remediation; a review finding grants no permission to change scope.

For each material finding, give its source location, affected supported behaviour or invariant,
reproduction/failing test or concrete diagnostic/static evidence, and credible consequence.
Distinguish confirmed defects from hypotheses. A failure need not already have occurred in use:
a demonstrable unsafe path or invariant violation is evidence. Unsupported possibilities are
questions for bounded investigation, not automatic defects or reasons to add safeguards.

Use the existing severity scale, recording likelihood/exposure, operational impact and uncertainty
alongside severity. Do not invent numerical probabilities. Rare credible security, privacy or
data-integrity failures must not be dismissed for rarity or lack of a production incident.
Critical/high defects and unmet mandatory criteria/checks remain blocking. Record non-blocking
findings during authorised write-capable work in the existing module STATE defects table with rationale, owner/next action and a
revisit condition or planned task; no separate backlog system is required. Read-only reviews report findings and suggested disposition without editing records. Deferral cannot waive
approved criteria, compatibility, security, privacy or data-integrity obligations. Fix authorised
blocking defects within scope; other changes follow existing task/change authority.

Stop the review when its defined coverage is complete, required checks pass and no blocking
findings remain; zero findings is a valid outcome. If coverage/checks are unavailable, report an
incomplete or blocked review with the gap, never a pass. Verify corrections and affected regressions
without restarting an unrestricted audit. Reopen completed coverage only for a changed candidate,
changed approved scope or material new evidence, stating what was invalidated. A new reviewer,
chat or another imagined scenario alone is not grounds for another pass. There is no finding-count
ceiling: report every material finding within scope, including a sixth serious defect. Unresolved
work without new useful evidence stops at a specific blocker; existing correction/escalation
allowances never reset. Required independent reviews and release/owner gates remain in force.

Prefer established shared validation and failure/recovery mechanisms for families of failures
where justified; avoid bespoke speculative handlers and unnecessary abstraction. Select tests
proportionately: representative valid/invalid classes, boundary values and transitions, and
regressions for confirmed defects. For stateful behaviour, describe relevant valid states,
permitted transitions and invariants. State machines and property-based testing are optional
techniques when their risk/complexity benefit justifies them, not mandatory infrastructure.
Do not expand approved scope or add verification infrastructure without applicable authority.

### Verification proportionality

For an open feasibility question, use existing evidence first. Before building reusable infrastructure, try the least costly safe, authorised experiment that can change the decision. Know what observation will settle it and stop there. If authority or a safe method is missing, keep that step closed. A browser check may establish that sign-in works while leaving server access controls unproved.

Include enabling work, repairs and reviews across attempts under [cumulative effort](08-modules.md#cumulative-effort-for-one-outcome) and [independent work selection](08-modules.md#progress-around-an-unresolved-dependency). Mandatory stops, escalation and prior attempts still govern the affected work.

Before substantial verification work, including custom test support or a commitment to an uncertain method, establish actual operational use and data,
resource value, credential permissions, possible financial exposure, account configuration,
reversibility, repetition, attendance and a usable recovery route. Unknown facts remain unknown
until safely established. Prototype labels do not lower protection for real data. Free tier and
absent payment details are context, not proof that charges are impossible.

A proportionality review, including simplification or replacement of an execution route, must reassess material inherited prerequisites as well as test volume and tooling. Examine setup conditions, safeguards, acceptance gates and recovery requirements carried from the earlier approach. Identify each condition's authoritative source, the behaviour or invariant it protects, and whether its original assumptions and credible consequence of omission still apply to the actual candidate, data, exposure, attendance and recovery route. Approved status establishes authority, not continuing proportionality.

Before investing further work solely to satisfy a questionable prerequisite, recommend retention, simpler equivalent evidence within existing authority, or an amendment/removal/deferral through the existing approval procedure. Explain the present consequence and any later-use trigger. Retain protections with credible consequences; rarity alone does not justify removal. Reassessment grants no waiver: binding criteria, explicit approval conditions and applicable security, privacy, data-integrity and release obligations remain in force until validly amended. Investigate technical uncertainty safely; do not ask the owner to solve it.

Keep a concise rationale in the existing task/change assessment or STATE, proportionate to the material conditions affected. No new record type, routine historical audit, automatic approval checkpoint or repeated review of unaffected conditions is required. Use the existing approval procedure only when the proposed disposition changes binding scope, criteria or permissions or otherwise meets an approval trigger.

Choose evidence for each affected behaviour; a project may contain several exposure levels:

| Exposure | Default evidence approach |
|---|---|
| Isolated local synthetic work | Acceptance path, representative valid/invalid classes and boundaries, changed-behaviour regression and relevant security checks |
| Attended disposable external trial | Above plus exact target/destination, credential containment, caps, observed effects, explicit stops and rehearsed attended cleanup |
| Operational, real-data, paid, repeated or unattended use | Risk-derived integration, isolation, concurrency, recovery and failure paths for supported use; applicable release gates |

High-consequence actions require appropriate evidence at every phase. Existing approved checks,
permissions and limits remain mandatory until changed through existing authority. Test counts do
not establish quality or permission. Manual recovery must be practical, attended and authorised;
it does not establish automated recovery reliability.

#### Design the decisive observation first

Before proposing or building a helper, simulation or rehearsal, walk one success and one plausible
failure through the intended observation. What would each return, and what independent evidence
would tell them apart? Include interruption or an uncertain external effect when applicable.
If the observations could be identical, change the test before investing in tooling. For example,
a running service and a removed one might both return an empty refusal. Check authenticated
inventory and an independent route observation. If still ambiguous, report unknown.
A simulated response tests local handling only. Do not require the real result before proposing
an authorised way to observe it. Establish safety, authority and cleanup before acting. Use the
existing plan or verification contract, with no extra form.

#### Attended test design

Before preparing or repairing a helper, apply [recoverable test design](OUTCOMES.md#9-design-attended-tests-for-recovery), [owner effort](OUTCOMES.md#10-include-owner-effort-in-the-engineering-choice) and [bounded continuation](OUTCOMES.md#11-define-a-finite-continuation-envelope). At the first difficulty, check instructions, interface and method before attributing error to the operator. Preserve confirmed progress where permitted. Fix the cause within authority and explain what changed before requesting any permitted repeat. Never repeat unclear directions unchanged. On recurrence reassess the method and record the difficulty and remedy or unresolved limit in existing evidence without private values. Compare a simpler route before building another helper. If a valid result already exists, rerun only for changed inputs, a credible uncovered failure or a mandatory fresh-execution requirement.

#### Automation for attended tests

Before budgeting, designing, building or repairing test support, separate the behaviour under test, the apparatus needed for trustworthy evidence and administration such as setup and cleanup. Compare existing tools, manual steps and combinations under [engineering judgement](08-modules.md#engineering-judgement-and-proportionality). A failed helper alone does not block the test. Reconsider the failed step before repairing it.

For one-off or occasional attended work, prefer straightforward manual steps when a willing, capable person can reliably identify the target, act within authority and time limits, recognise failure and confirm the result. For example, can the operator identify the exact temporary file and verify its authorised removal? Stop on uncertainty. Respect [owner preferences and ability](06-requirements.md). Never transfer engineering investigation or avoidable work to the owner.

Prefer automation when a manual step cannot reliably meet a requirement or a specific gain in safety, accuracy, repeatability, evidence quality or effort justifies building, testing, reviewing, operating and maintaining it. Reuse suitable existing automation. Base expected reuse on approved plans, established recurring needs or observed repetition. Speculation alone is insufficient. Where methods provide adequate protection and evidence, minimise total burden including operator time, interruptions and error risk.

Preserve approvals, required rehearsals, attendance, independent observations, evidence, security and privacy. Seek an amendment before changing a binding method. Manual intervention cannot prove automated behaviour. Unattended steps require safeguards, recovery and verification that work without an operator. Protect operational and high-consequence actions regardless of attendance.

### Evidence sufficiency

Separate the required protection from the chosen way to demonstrate it. Honour mandatory checks, named methods, approved conditions, independent review and acceptance. An agent’s discretionary example does not by itself create a permanent requirement. Check the source before changing a planned method. Apply [quality safeguards](MILESTONE_REVIEW.md#preserve-quality-before-claiming-progress) to reductions.

Before testing, decide what will satisfy applicable requirements and resolve uncertainties that could change a decision for the intended use. Ground a credible failure in an identifiable mechanism under supported conditions, relevant evidence or a demonstrable violation of a required property. Investigate uncertain serious risks within bounds and keep affected protections in force. Reuse sufficient evidence within its proven scope. Reopen only for relevant changes to the candidate, environment or exposure, failed or unreliable evidence, a newly credible risk, or required freshness or review. A new worker or a wish for reassurance alone adds no evidence gap.

Before adding an optional check, rehearsal or tool, identify the remaining credible failure, its consequence, the decision a different result could change and why existing or simpler evidence falls short. Choose the least burdensome reliable method and stop when the question is answered. Skip extras with no decision value. Investigate material uncertainty and keep affected gates closed until resolved. Distinguish worst-case limits used for safety from expected durations.

Use owner time only for required participation or evidence the agent cannot reliably obtain. Consider prior interruptions across tasks. Apply [method selection](#automation-for-attended-tests) and combine compatible steps into one representative exercise where safe. Before asking for additional participation, explain the specific gap and why the owner is needed. Repeat only the affected part. Preserve separate consents, independent observations, immediate safety actions and required attendance. Use existing notes for material choices, with no per-check form.

### Verification contract

Before building a large suite, put a compact verification contract in the existing task card,
using TESTING_STRATEGY for methods/commands and STATE for results. For each verification family,
identify its criterion/invariant, credible failure consequence, why existing evidence or simpler
representative checks are insufficient, minimum evidence needed now and before later use,
valid/invalid classes, boundaries/transitions and justified interactions. State method and evidence
limits, generated case count or bounded formula, batch bounds and [remaining work](08-modules.md#cumulative-effort-for-one-outcome) for construction, review and execution. Preserve uncertainty, completion condition, revisit trigger and authority.
Small routine work uses only applicable fields; do not create a second tracking system.

Justify dimensions of large Cartesian fault matrices rather than multiplying every fault by every
site by default. A meaningful already-authorised sample may establish runtime. Where exact counts
depend on implementation, finish the inventory after the first working path and before constructing
or running the full matrix; reassess expanded work under the effort checkpoint. File size is not a
completion metric. See [verification effort checkpoint](08-modules.md#verification-effort-checkpoint).

### Long batch progress and execution health

Bind each long batch to candidate/environment, selected groups/cases, planned totals and start time.
Emit bounded local progress every 25 completed cases or five minutes at the next safe case boundary,
whichever occurs first: completed, passed, failed, unknown/remaining, current case and last advancement.
For an indivisible case record its start/deadline and distinguish process activity from completed cases.
Progress output stays outside injected application paths and contains no secrets, raw responses or
full journals. It is not passing evidence. Use existing ignored batch artifacts and STATE pointers;
no new dashboard, service, scheduler or substantial telemetry framework is required.

No progress for twice the largest declared case deadline triggers bounded execution-health inspection;
without trustworthy deadlines use ten minutes as the inspection trigger. It never automatically
cancels a command. Track known healthy long cases without needless owner notices. Use supported
worker/command status and process identity; unavailable tools mean unverified health, not success.
An interrupted worker, failed wrapper or unavailable host requires execution-state reconciliation.
Before restart reconcile actual processes, candidate hashes and completed evidence; never replay an
uncertain mutation or relabel partial output as a complete pass.
