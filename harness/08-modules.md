## 8. Modular development and contracts

### Engineering judgement and proportionality

**Choose the approach.** Start with the outcome, credible failures and [evidence needed to decide](13-debugging.md#evidence-sufficiency). In ordinary planning and before proposing custom development, committing to new infrastructure or expanding supporting work, check existing evidence, available interfaces, standard tools and practical manual steps. If feasibility is uncertain, [test the assumption first](13-debugging.md#verification-proportionality).

Among approaches meeting the criteria, safeguards and owner preferences, prefer the lowest overall complexity and effort across delivery, use and maintenance. Justify extra complexity by naming the benefit worth its cost or the credible risk the simpler approach cannot control. Explain why the simpler option falls short. General claims of robustness, best practice or possible future use alone are insufficient.

**Reconsider when circumstances change.** Revisit assumptions when evidence, exposure or likely effort changes or a simpler route emerges. For the same outcome and circumstances, address overlapping [verification](#verification-effort-checkpoint) and [cumulative effort](#cumulative-effort-for-one-outcome) triggers together at the earliest applicable checkpoint. Cover each trigger's evidence, decision and obligations once. Reuse still-valid findings and update affected parts. Keep every required record, deadline, independent review, milestone signal, approval, execution control and stop.

**Check sufficiency at existing reviews.** Challenge whether the solution is needed and whether the evidence covers intended use. Stop discretionary work when it does. For bounded routine changes with understood consequences use existing criteria, checks and records. Explain consequential choices there. No separate write-up, classification or review is required. All mandatory protections apply regardless of size.

At route selection compare [owner effort](OUTCOMES.md#10-include-owner-effort-in-the-engineering-choice). Before a separate planning activity, apply [the dispatch test](OUTCOMES.md#7-justify-a-new-activity). Keep routine questions inside the current boundary and do not create a planning pass solely for a change of skill.

### Choose the next outcome

Apply before dividing a milestone into tasks, including discovery and setup without a ledger,
and whenever choosing between routes or committing to more supporting work. Do this within
the existing planning, handoff or review. For one clear result use the existing objective and
evidence. Reuse a current comparison until its facts, alternatives or effort change.

| Level | What to establish | Where |
|---|---|---|
| Milestone | Capability or setup result, acceptance conditions and first thing the owner can try | Existing roadmap |
| Intermediate outcome | What becomes possible or which consequential uncertainty is settled, dependencies and the evidence to stop | Short entries under that milestone, linked from the plan |
| Task | A tested increment and its contribution to the selected outcome | Existing handoff or ledger and card |
| Activity | The particular investigation, preparation, build or verification performed | Existing evidence and activity identity |

**Work backwards.** Identify the earliest useful result and the hardest remaining prerequisite.
Before detailing tasks, name the few outcomes needed to reach it, in dependency order. For each
state what observable fact would let someone act differently. For a decision, identify what a
positive result enables, what a negative result rules out and what would remain inconclusive.
An outcome may be a single task or span modules and runs. A helper earns a separate outcome
only if it independently enables use or resolves a consequential decision. Otherwise name the
parent result and why the helper is necessary. Avoid outcome hierarchies within outcomes.

**Compare before committing.** First protect urgent duties, binding order, holds and due gates.
For a real choice, compare the proposed outcome with the strongest permitted alternative
(including deferring optional work) against the same current facts.

- What can the owner do sooner, which dependency clears, or which result would change the route?
- What fails if each waits? Consider deadlines, risk, avoidable rework and the value of a
  well-supported negative finding. Separate essential protection from a preferred method.
- Compare remaining work including helpers, review, recovery, cost, owner interruptions and
  uncertainty. Prefer the smallest reliable step with the greatest useful effect on that route.
  If options deliver the same benefit, prefer lower total burden. Ignore sunk effort.

Explain the choice and when to revisit the alternative in a sentence in the existing handoff or
assessment. If only one option is viable, give the constraint. If none qualifies, apply
[blocked work selection](#progress-around-an-unresolved-dependency) and the [technical stop challenge](MILESTONE_REVIEW.md#challenge-a-technical-stop). No invented alternatives, numerical
score, new tracker, approval round or extra planning session. A material change to milestone
scope, sequencing, safeguards or the owner experience still requires the applicable decision.

**Keep the parent visible.** Use a stable name and link, with the same public outcome key in
new delivery starts for its enabling work. Identify the immediate task or experiment separately.
Carry the original exit evidence and [cumulative effort](#cumulative-effort-for-one-outcome)
through splits, failed approaches, renewed permissions and changes of worker. Attribute shared
work once and link other beneficiaries. Preserve existing keys, exceptions and histories.
For earlier labels, record their relationship once in the existing plan when verified. Include
only the relevant activities if a label served several purposes. Never relabel to reset a limit.
A common outcome cannot merge independent reviews, authorisations, backup triggers or task boundaries.

**Example.** Someone needs to reopen a saved draft after a restart. A second in-memory demo and
a permitted restart check both exercise saving. Only the restart check can settle persistence,
so choose it first. If the draft disappears, that observation can eliminate a storage approach.
The draft journey remains unproved. If restarting is unsafe, preserve the restriction and assess
a safe prerequisite or independent alternative.

### Planning working increments

- Break work into coherent user-facing capabilities or vertical slices where practical. A slice may
  include interface, logic, data handling and tests needed to deliver one usable capability.
- Deliver a **thinnest working slice** first (roadmap milestone M1): the smallest end-to-end version
  of the most important workflow that the user can actually see and try, before the rest of the plan
  is committed.
- Define module responsibilities, dependencies, inputs, outputs and interfaces before implementation.
- Store contracts in `docs/contracts/`. Contracts define exact field names, types, required/optional
  status, validation, error behaviour and compatibility expectations.
- Modules must not make undocumented breaking changes to established contracts.
- Prefer clear, small interfaces and avoid unnecessary abstraction.
- **Build tasks.** Work requiring multiple coherent increments (a planned milestone, a larger feature or a
  connection) is divided into ordered build tasks in a task ledger in its implementation plan;
  `build-next` holds the procedure. A task is a working, tested increment that advances named
  acceptance criteria and leaves the application working; it is not a horizontal layer built in
  isolation. Start with the thinnest end-to-end path. Assess task structure using the readiness procedure below; context capacity never determines a split. Detail tasks just in time: outline the whole
  piece of work, detail the next task fully and refine later ones as evidence arrives.
- If the outline is large (more than about eight tasks) or the first result the owner can check is
  far off, propose a thinner slice under section 7 rather than proceeding.
- **Bounded trials.** Before requesting execution approval, reconcile the whole trial's named
  acceptance checks with its proposed resource allowance: setup/preflight, client and downstream
  calls, owner-assisted/device steps, repeated prerequisite checks across planned sessions,
  interruption/recovery handling, finite justified contingency, verification and cleanup.
  Link the allocation from the plan; separate estimates from hard limits and retain cleanup
  headroom. Unknown fan-out or an allocation shortfall needs resolution before dependent work,
  not an assumed cap increase, refunded uncertain request or weakened check. Reconcile remaining
  capacity before later phases within existing approval; a changed approved limit needs a brief.
- Choose the source-code layout to suit the selected framework. Do not force application code into
  the `modules/` documentation folders.

Oversized existing ledger tasks switch to build-next planning step 3B within approved boundaries;
a sizing failure alone is not a human gate. Preserve completed tasks, coverage and safe intermediate
states. Refinement is not permission to weaken safeguards, bypass the thin-slice assessment or reset
debugging limits. Finish checked replanning before starting implementation in a fresh activity.

### Task identifiers

For new task ledgers, use T1, T2, ... for tasks and **Completion review (TC)** for the final
whole-piece review/completion session. A split task retains its original number with a/b suffixes
(for example T2a and T2b); preserve stable references when refining a plan. IDs are scoped to their
owning module/plan, so qualify them when discussing more than one plan.

Each plan includes a short identifier legend distinguishing work tasks, completion and acceptance
criteria. Keep acceptance criteria in their established requirements convention and map tasks to
them in the ledger; do not create a universal replacement for existing criterion IDs. Preserve
existing task IDs (including legacy prefixes) and explain them in the plan legend rather than
renumbering history, archived decisions or evidence. Owner-facing references follow the
[communication policy](17-communication.md#descriptive-names-and-identifiers-in-summaries).

### Structural readiness and build progression

Assess one coherent observable outcome; explicit included/excluded changes and affected consumers;
ready dependencies and resolved gates; named failure-sensitive verification and regressions;
specific bounded unknowns with an investigation method/stopping condition; and safe intermediate
states with immediate protection/cleanup. Use actual source, contracts and criteria as evidence.
Build when these establish an executable approach; certainty about every implementation detail is
unnecessary. A gap calls for proportional investigation or correction, not automatic decomposition.

Resolve ordinary mechanics, tests and bounded uncertainty inside the task. Reopen structural planning
only when material new evidence invalidates outcome, boundaries, dependency order, verification or
safe states, and explain why local correction is insufficient. Every split must resolve that failure
and preserve full criterion/check coverage in working increments. Detail only the next increment.
A checked task remains executable until such evidence invalidates it. More prose, another reviewer
or a new chat does not justify another planning-only pass. Carry blocker identity and exit conditions
across passes; no resolution and no new useful evidence means a specific blocker/pause, not nested
planning dispatches. Existing debugging allowances and all approval/review/safety gates remain.

Never use measured or inferred context fill, remaining capacity, window size or anticipated compaction
for task routing or decomposition. File/line counts and test duration alone are also insufficient.
Track long tests to completion. Preserve/reload evidence after interruption without changing task
structure merely because interruption occurred. A larger window does not justify broader tasks.

### Verification effort checkpoint

Across build phases and reviews apply [cumulative effort](#cumulative-effort-for-one-outcome) and [independent work selection](#progress-around-an-unresolved-dependency). Record the disposition at the existing checkpoint before further investment. At entry and checkpoints check [broader-use obligations](09-completion.md#assurance-before-broader-use) and evidence freshness. Reuse unaffected results only after checking impact on the candidate and environment. Re-establish invalidated results, honour fresh-run requirements and never describe reuse as a new run. Keep [long batch progress and health checks](13-debugging.md#long-batch-progress-and-execution-health). Reassessment alone neither starts structural replanning (step 3B) nor waives scope or criteria.

Reassess material inherited prerequisites under [verification proportionality](13-debugging.md#verification-proportionality), including their continuing purpose and authority, before further work solely to satisfy them.

Before budgeting for a new or failed test helper, [compare manual and automated support](13-debugging.md#automation-for-attended-tests) even when no effort threshold has been reached. Include the comparison in the existing assessment.

Apply the [verification contract](13-debugging.md#verification-contract) before substantial testing, including before building a large suite, custom test infrastructure or a costly batch. For routine checks use only applicable details in existing records.
Functional scope can remain fixed while verification effort grows. Independently of structural
decomposition, reassess proportionality when any of these default triggers occurs (explicit task
contract adjustments must be justified before use):

- Forecast construction/review effort or local execution exceeds twice its upper estimate.
- Generated cases exceed the declared upper bound by 50 percent.
- An unplanned verification framework, recovery protocol, native helper or durable journal is needed.
- Without an initial estimate, a planned batch is forecast above 30 minutes, or verification
  construction reaches 60 minutes of observed work without a bounded remaining inventory.

Apply [evidence sufficiency](13-debugging.md#evidence-sufficiency) before adding discretionary verification or owner work, even below these thresholds.

These are engineering signals, not permission limits, token measurements or cancellation deadlines.
Use available evidence; disclose uncertainty instead of inventing unavailable active-time data.
Preserve in-flight work and let safe bounded commands reach a safe boundary. Before adding verification
infrastructure or dispatching further expensive batches, record baseline versus actual/forecast,
cause, additional value, alternative and disposition in existing STATE. Choose continued work with
a finite revised bound, narrower equivalent evidence, attended recovery, deferral with a revisit
condition, or structural replanning when readiness actually failed. Preserve all existing mandatory
criteria/checks and security/data-integrity obligations until an applicable approved amendment.

Within-authority engineering adjustments proceed autonomously. A brief is required only for an
existing approval trigger or changed approved scope/criteria/permissions. Notify the owner once when
growth materially affects delivery; unchanged growth needs no repeated alert. A further breach of
the revised bound needs a new evidence-based assessment, never a reset of history or retry allowances.
Test duration may trigger this checkpoint without forcing a split. Context capacity still cannot
determine task structure. Repeated assessment without useful new evidence follows the existing
progress/blocker rules; it does not authorise endless planning or expanded verification.

### Cumulative effort for one outcome

Apply [engineering judgement](#engineering-judgement-and-proportionality) when choosing or revisiting the route.

For work spanning tasks or repeated attempts, use the [selected parent outcome](#choose-the-next-outcome). Include related discovery and supporting work even without a ledger. Name the smallest observable result that makes the work useful, the milestone it serves, and the evidence that ends it. Include development, supporting tools, testing, repair, documentation, review, maintenance and owner interruptions. Include material token use or cost when available. Leave missing usage unknown without adding instrumentation. Follow the result across task splits, replacement approaches, reopens, chats and runs. Distinguish newly approved functionality and independently usable results. Do not pool the entire project or charge shared work twice.

When estimating, use the smallest useful forecast in the existing plan or reply. Give a rough elapsed range to the result including checks, flag likely waits and uncertainty, and separate time awaiting replies from execution. Show the owner’s active time and number of interruptions separately. Include relevant measurable resource use, cost or limits, the outcome and the evidence that ends the work. Use comparable observations when available. Name the basis for an elapsed range. If no defensible forecast is available, say unknown and give observed timing at the next existing checkpoint. Give human-equivalent hours only for an explicitly requested comparison.

When comparable work finishes, revise the remaining estimate using its actual elapsed time and [observed administrative effort](OUTCOMES.md#8-measure-administrative-effort-proportionately). Explain why an earlier forecast still fits if carrying it forward. Do not extrapolate a complete trial from the duration of a command or a safety cutoff.

At existing reviews, extensions, reopens and unresolved handoffs, keep the original scope and baseline beside observed use plus remaining forecast for each relevant measure. Count owner demands across the whole outcome. Replace superseded forecasts, avoid double-counting overlapping time and distinguish waits from slower work. Compare like units only. Keep legacy estimates and binding limits in their original units. Never convert them by assumption or reset a trigger. Use a labelled planning proxy or unknown for missing actuals. No combined score, timesheets or new tracker.

Reassess at the earliest existing trigger, when a comparable cumulative upper forecast exceeds twice its original upper estimate in any bounded dimension (including unplanned owner work against an explicit zero), or on a second unplanned extension for the same unresolved result, even without a reliable estimate. Count extensions of effort or new enabling work, not planned increments or administrative handoffs. A further breach of a revised bound or changed consequence reopens assessment. An unchanged threshold crossing does not repeatedly trigger the same review. Retain all earlier task limits and debugging counts.

At the next safe boundary before committing more effort, record briefly in existing module STATE or the current planning assessment:

- Original outcome and baseline, cumulative evidence, remaining uncertainty and reason for growth.
- Compare continuing with simplifying the implementation and revisiting the approach itself. Challenge accumulated assumptions and bespoke tools. Identify the least costly credible way to meet the same outcome and protections, what extra work would prove, what would remain blocked and why any added complexity is justified. Recommend an amendment if a better route needs changed authority. Keep existing conditions until approved.
- Which approved work could progress independently, the relative benefit and cost of switching, and the chosen action with its bound, completion evidence and return trigger.

When a simpler route emerges, compare remaining cost, risk and evidence from today, including switching and safe closeout. Set aside even a nearly finished approach when the alternative better meets the same need within authority. Preserve reusable evidence, outstanding duties and attempt counts. Past investment is not a reason to continue. Prefer a useful independent result when further work cannot close the gap within a credible bound. Continuing requires a specific remaining question, new evidence or a testable approach, a finite allowance and a stopping condition. Repeated extensions without useful progress must stop. Preserve safe closeout, required safeguards and unresolved blockers. Notify the owner once per material delivery change, including what can still move forward. Apply existing approval triggers only.

### Progress around an unresolved dependency

Apply [quality dispositions](MILESTONE_REVIEW.md#preserve-quality-before-claiming-progress) before selecting a shortcut or delay. Record [milestone triggers](MILESTONE_REVIEW.md#one-source-of-evidence) for material growth or an exhausted independent route.

When a dependency blocks progress, distinguish a restriction on the affected path from one on the whole activity, run or project. Identify what actually depends on the missing evidence. Before declaring the milestone blocked or automatically continuing another expansion, inspect the approved plan for useful work that can finish without assuming a favourable answer.

1. Protect in-flight work, external resources, recovery and deadlines first. Save the blocked outcome, evidence and attempts, exact blocker, responsible party, release condition and first resumption check in their existing homes. Keep blocked work open.
2. Check any alternative against current authority and milestone, owner limits, prerequisite outputs, shared contracts, files, runtime, data, staff or agent ownership, review and backup requirements. It must leave a useful result under either dependency outcome or clearly isolate reversible assumptions. A different file or task ID alone proves nothing. Exclude work that creates significant avoidable rework or requires a new permission.
3. If permitted, select the smallest ready result that advances the milestone or removes another uncertainty. Use normal task refinement, the correct entry skill, planning transition and handoff. Keep one next action in STATUS and a return pointer in HANDOVER. This is sequential selection, never permission for simultaneous writers or extra agents. A material roadmap reorder or a binding change still requires the applicable brief.
4. If nothing qualifies, report why and what will unblock work. At a real change in the dependency or completion of the independent work, recheck evidence, affected assumptions and priority. Resume only when the relevant conditions and authority hold. Do not poll unchanged blockers, manufacture planning cycles or count unrelated housekeeping as progress.

An owner stop, a run-wide hold, uncertain execution, required immediate safety action or mandatory stop takes precedence. Never bypass a pending approval, a required Blocked brief, a debugging limit, an unanswered question that suspends the run or an independent review. A local dependency does not itself create a global hold. Separately authorised independent work outside a stopped run must respect the actual scope of the stop.
