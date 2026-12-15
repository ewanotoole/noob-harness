# Implementation Plan — [Task/module]

> Used for planned work and internal handoffs to `build-next`. The agent prepares and verifies this
> context; the owner does not transfer it. Link authoritative records instead of copying details.
> Save as `modules/<module>/IMPLEMENTATION_PLAN.md`; for a task spanning modules, use the lead
> module and link affected modules. Preserve relevant previous evidence in their `STATE.md` files.
> Lite plans may be a short applicable list with links; keep scope, approval evidence, tests,
> recovery and operational-use/isolation checks. Omit unused template sections.
> Work requiring multiple coherent increments also carries a task ledger and task cards (below); `build-next`
> says when. Single-session work omits them.

## Plan navigation

[Apply [plan navigation](../harness/05-records.md#plan-navigation); adjust this policy link for the
saved module path. Keep pointers only, maintain them as work changes and omit this section for
single-session work without a ledger. Missing legacy navigation does not block authorised work.]

- **Active continuation / main scope:** [Link]
- **Ledger:** [Link]
- **Current card / completion or pause record:** [Link; None where no card exists]
- **Previous relevant card and evidence:** [Links; None for the first task]
- **Shared handoff and boundaries:** [Links, including applicable earlier shared limits]
- **Current obligations:** [Module STATE index link]

## Shared handoff and boundaries

- **Milestone:** [Lead STATE, original obligations and due checks, stable activity and outcome IDs, latest assessment and return triggers.] Apply [quality safeguards](../harness/MILESTONE_REVIEW.md#preserve-quality-before-claiming-progress) before changing work. Adjust saved links.

- **Across tasks or extensions:** [For the parent below, retain original scope and forecast, observed and remaining effort, waits, owner interruptions, support costs, resource limits and unknowns. Link the assessment and return condition.] Apply [cumulative effort](../harness/08-modules.md#cumulative-effort-for-one-outcome) and [independent work selection](../harness/08-modules.md#progress-around-an-unresolved-dependency). Adjust saved-plan links.

- **Date:**
- **Request type:** Planned milestone work / New feature / Changed feature / Bug fix / Connection / Maintenance update
- **Originating skill and user request:** [Skill; request reference or ROADMAP change entry]
- **Parent outcome:** [Stable public key and roadmap link. What becomes possible or which decision changes? State the decisive evidence, negative result and inconclusive case here if absent from the roadmap.]
- **Why now:** [Best eligible alternative, consequence of deferring each, remaining effort and reason for choosing this result. Link an existing comparison or state the binding constraint.] Apply [outcome selection](../harness/08-modules.md#choose-the-next-outcome). Adjust saved links.
- **Requirements and acceptance criteria:** [IDs and SPEC/requirements/roadmap links]
- **Affected modules, boundaries and relevant contracts:** [Links]
- **Scope and approved limits:** [Links to approved plan and `PROJECT_RULES.md`]
- **Approval evidence:** [Complete approval units and boundaries; or explicit reason no trigger applies]
- **Approval assessment:** [For new work, covered outcome and authority; for a needed brief, exact trigger,
  new authority and why existing approval is insufficient. Tasks/sessions alone are not triggers.]
- **Starting branch / commit:** [Actual inspected state and prior edits. Pin reusable references, affected dependencies and next unresolved check. Explain any distinct worker boundary.]
- **Actual operational use / working installation and data:** [MAINTENANCE pointer, or Preview only / Unknown; local use counts]
- **Existing live version / environment:** [Pointer to `MAINTENANCE.md`, or None / Unknown]
- **Candidate isolation:** [Separate workspace/runtime/data from operational use and real owner data; a branch alone is insufficient]
- **Return destination:** [Calling skill and remaining check, or Owner report for direct planned work]
- **Fresh-chat advice / resumption:** See `HANDOVER.md`
- **Existing defect/attempt history:** [Module STATE pointer, or Not applicable; unknown history is not zero]
- **Accepted release-review checkpoint, if any:** [Lead module STATE pointer; handoff does not clear it]

## Intended changes

| File/path | Change | Reason |
|---|---|---|
| | | |

[Ledger work: list only changes that span tasks, such as shared files; per-task files go in the task cards.]

## Trial allowance (bounded trials only)

[Compare owner steps, repeated entry, precision, failure recognition and recovery. Test a valid input, a correctable pre-consumption mistake, interruption and an uncertain effect. Give target, actor, diagnostic and recheck limits, unchanged evidence, expiry and stop/cleanup conditions. Link the approved limits. No automatic replay.]

[Link one allocation covering every named check, setup/preflight and downstream calls,
owner-assisted/device steps, repeated prerequisite checks across sessions, interruption/recovery,
finite justified contingency, verification and reserved cleanup. State
assumptions, unknown fan-out, proposed/approved ceilings and remaining capacity. Omit for
non-trial work. Never raise limits or weaken checks to make the allocation fit.]

## Steps

[Single-session work: a short numbered list. Work requiring multiple coherent increments uses the task ledger
below instead; delete this section.]

1.

## Work shape (multiple coherent increments)

- **Increments:** [Ledger of N tasks, and why separate working increments are needed]
- **Coverage check:** [Each criterion has a task and named check. Each task inherits the shared outcome or names its own roadmap outcome in the existing Outcome cell. Explain the need for enabling work and its exit. Count shared work once.]
- **Size check:** [Task count; the task that gives the first owner-checkable result; or the thinner slice proposed]

## Refinement handoff (only when needed)

[Use build-next planning step 3B for oversized existing tasks. Preserve stable IDs, completed work
and historical evidence; map original criteria to the revised tasks and named checks. Record safe
intermediate states, first-mutation safeguards and the first task's structural readiness assessment.
Name the new evidence, failed readiness condition, why local correction is insufficient and
exact exit. Preserve blocker identity/prior passes in STATE. Checked resolution returns to build;
unchanged unresolved planning pauses. Interruption resumes the same phase after reconciliation,
without a context-based decomposition allowance. Omit when not applicable.]

## Identifier legend

[Define the plan's task, completion and criterion identifiers under
the [task naming policy](../harness/08-modules.md#task-identifiers). For new plans: T1, T2... = tasks;
TC = Completion review; criterion IDs = acceptance checks, using the existing requirements scheme.
For existing plans, explain their actual IDs without renumbering. Qualify the plan/module when needed.
Adjust this template link for the saved plan's location.]

## Task ledger (multiple coherent increments)

Ordered. Later tasks stay outlines until the task before them ends. Status: Outline / Ready / In progress / Done /
Reopened / Blocked. Done needs an evidence trace in the module `STATE.md` (verification log, by task ID). The last
row is the completion session.

[Mark the ledger active, historical or deferred as applicable under the record validation policy.]

<!-- ledger: active -->
| ID | Outcome (observable) | Criteria advanced | Depends on | Status | Evidence |
|---|---|---|---|---|---|
| T1 | | | None | Ready | [STATE result link when observed] |
| TC | Completion review: whole-piece criteria check, build review, Module Report, owner checkpoint | All | All | Outline | [STATE result link when observed] |

## Task cards (multiple coherent increments)

One current executable card per task, written in full when the task is next. On amendment,
reconcile it; retain superseded directions in a clearly labelled historical section with a
pointer back to the current card. Preserve still-applicable criteria, authority and checks. A fresh session must be able to start from the
records and this card alone. Keep file lists and checks here rather than repeating them elsewhere in this plan.

### T1 — [title]

- **Objective:** [Tested increment and how it advances the parent outcome. Preserve the link and earlier effort on splits.]
- **Criteria / requirement IDs:**
- **Checks, named before any code:** [Criterion → verified command/method → expected result → failure it detects; follow harness/RECORD_VALIDATION.md]
- **In scope (files, modules):**
- **Out of scope / do not touch:**
- **Open product details to settle with the owner first:** [Question and where it is recorded, or None]
- **Gated triggers (`AGENTS.md` section 10):** [None, or trigger and brief ID / when it will be raised]
- **Depends on / contracts used:**
- **What the owner can try afterwards:** [Plain English, or Nothing owner-visible yet]
- **Carried forward from earlier tasks:** [Decisions, deviations and fragile areas that matter here; link
  `HANDOVER.md` rather than copying]
- **Reading map (optional navigation, not authority):** [Exact path/heading or stable ID pointers to
  this task's criteria/specification, shared constraints/contracts, full applicable approval units and
  amendments, previous-task card/commit/evidence, current STATE obligations/attempt history, and verified
  baseline/task commands. Include originating-skill constraints and cross-cutting recovery duties.]

The reading map indexes existing authoritative facts; do not copy their wording here or treat its file
list as proof that other dependencies do not exist. The agent inspects callers/contracts and expands
reading before affected actions. Existing plans without this optional field remain valid: derive the
reading set conservatively from the handoff and current records. Missing, stale or ambiguous pointers
require broader reading, not a new approval or a history reset. A current full decision includes its
scope, conditions, exclusions, owner response and applicable amendments/supersession.

## Test and owner-check plan

| Check / criterion | Command or method | Expected result |
|---|---|---|
| | | |

[Include regression checks, owner steps and checks specific to the originating skill. Maintenance
updates require the full applicable test suite. Commands come from the verified project setup. Ledger work:
per-task checks live in the task cards; list here the regression and owner checks for the whole piece of work.]

## Risks, recovery and scope boundaries

- **Risks and dependencies:**
- **Recovery approach:** [Non-destructive local recovery; live rollback requires release approval]
- **Shared files potentially affected:**
- **Routine dependencies to be added:** [Name, purpose, licence]
- **Gated actions:** [Section 10 triggers, approvals or blockers]

## Return result

[Ledger work: completed in the completion session; per-task results are in the ledger and `STATE.md`.]

- **Outcome and availability:** [Task proof, capability or decision reached, remaining milestone checks. Use the states in `AGENTS.md` section 9.]
- **Evidence:** [Module `STATE.md`, review and `REPORT.md` links]
- **Unresolved issues:**
- **Attempt/diagnostic history preserved:** [STATE evidence pointer; no reset after this handoff]
- **Returned to:** [Caller and outstanding checks; next action is maintained in `STATUS.md`]

This handoff never authorises deployment. Later releases go through `go-live` and a new Release brief.

## Verification contract (compact, before substantial verification)

During proportionality review, identify material inherited prerequisites, their authority and present purpose, and recommend retention, equivalent evidence or an approved amendment under section 13.

Apply [verification contract](../harness/13-debugging.md#verification-contract) and the
[effort checkpoint](../harness/08-modules.md#verification-effort-checkpoint); adjust saved-plan links.
Ledger work keeps the applicable fields in each current card; do not duplicate shared facts.

- **Actual exposure and recovery:** [Data/use, resource value, permissions, financial exposure, attendance, recovery]
- **Coverage and method:** [Criterion/invariant, credible failure, decision the result affects, why existing/simpler evidence is insufficient; classes/boundaries/interactions and evidence limits]
- **Now versus later:** [Required current checks; any authorised deferral, consequence, owner, use trigger and gate]
- **Bounded inventory:** [Groups/cases or formula, batches/upper bounds; source-dependent inventory checkpoint]
- **Effort:** [Construction/review and execution estimated separately, uncertainty and justified trigger overrides]
- **Progress and completion:** [Candidate/environment binding, local progress location, deadlines/health inspection, acceptance/stopping condition]

Small routine tasks use applicable fields only. Record actual results and growth assessments in STATE.
