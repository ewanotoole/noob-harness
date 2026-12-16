---
name: build-next
description: Build the next approved milestone or task, or continue an assessed change, defect, connection or maintenance handoff. Select planning, task execution, single-session work or completion; preserve evidence and report local availability separately from release.
---

# Build Next

The root `AGENTS.md` rules and [loading protocol](../../../harness/LOADING.md) apply. The owner still asks:
"Use build-next for the next action in STATUS.md." Say which session type this is.

## Route the request

Apply [milestone checks](../../../harness/MILESTONE_REVIEW.md) at entry and closeout. Verify due protections before dependent tasks. Never start ordinary delivery over a due assessment. Only the matching [one-use exception](../../../harness/MILESTONE_REVIEW.md#owner-directed-review-exception) permits the exact intervening task. Keep every other gate.

At entry and before routing an extension, reopen or blocked handoff, [choose the next outcome](../../../harness/08-modules.md#choose-the-next-outcome) or reuse the verified choice. Then apply [cumulative effort](../../../harness/08-modules.md#cumulative-effort-for-one-outcome) and [independent work selection](../../../harness/08-modules.md#progress-around-an-unresolved-dependency). Apply [evidence sufficiency](../../../harness/13-debugging.md#evidence-sufficiency) before new checks or owner exercises. Preserve existing gates and use the matching entry skill for the selected result.

Planned milestone work starts here. New capability, changed behaviour, defect, connection or maintenance
starts with `add-feature`, `change-feature`, `fix-bug`, `connect-pieces` or `maintenance-check` respectively.
A complete existing implementation-plan handoff is entry evidence: continue here and load the originating
skill's applicable task-specific constraints, not completed assessment/setup steps again. Incomplete
evidence returns to that entry skill before code changes. A handoff grants no permission or deployment.

Load [entry and safety](references/entry.md) for every build session, then select one row:

| Situation | Session and required procedure | Finish |
|---|---|---|
| No ledger exists and work has one coherent executable outcome | **Single-session:** [planning step 3](references/planning.md#3-plan), [work steps 4–8](references/work.md), [completion steps 9–11](references/completion.md) | Module Report and next skill |
| Multiple coherent increments are needed and no ledger exists | **Planning:** [step 3A](references/planning.md#3a-planning-session-work-that-needs-more-than-one-session), [prerequisites step 4](references/work.md#4-verify-prerequisites-and-contracts) | Outline, next action, reminder; no application code |
| Material new evidence invalidates structural readiness, or unfinished structural planning is next | **Planning refinement:** [step 3B](references/planning.md#3b-refine-an-oversized-existing-task); finish before implementation | Checked breakdown or specific blocker, next action, reminder |
| Ledger has an executable open task | **Task:** [entry step 2A](references/task.md#2a-task-session-start-baseline-and-entry-check), [work steps 4–8](references/work.md), [checkpoint 10A](references/task.md#10a-end-of-a-task-session) | Task summary, next action, reminder |
| Every build task is Done | **Completion:** [previous-task entry check](references/task.md#2a-task-session-start-baseline-and-entry-check) for the last increment, [checks step 6](references/work.md#6-test-continuously), [steps 9–11](references/completion.md) for the whole piece of work | Module Report, next skill, reminder |

Read the selected complete sections, not all referenced files by default. Before changing session type
or taking an action from another phase, load that phase's governing instructions. Completion deliberately
broadens review to the whole piece of work; a task-sized reading set cannot certify whole-piece completion.

The ledger and cards remain in `modules/<module>/IMPLEMENTATION_PLAN.md`; evidence remains in the module
`STATE.md`. Add no parallel task database or task files, extra skills or task approval steps. Tasks may be
refined within approved criteria, contracts and boundaries. Each is a working, checked increment small
in scope with a credible verification approach, starting with the thinnest useful end-to-end path.

Use the [task naming policy](../../../harness/08-modules.md#task-identifiers) for ledgers and the
[descriptive identifier guidance](../../../harness/17-communication.md#descriptive-names-and-identifiers-in-summaries)
for each standalone owner-facing summary. Preserve existing identifiers and distinguish task status
from acceptance-check results.

Before handing off, apply [one accountable worker](../../../harness/OUTCOMES.md#1-one-accountable-worker), [verified references](../../../harness/OUTCOMES.md#4-carry-verified-references-forward) and [the new-activity test](../../../harness/OUTCOMES.md#7-justify-a-new-activity). Keep ordinary investigation and correction in scope. Use the existing outcome closeout for internal advice. Planning-only, ledger and mandatory review boundaries still apply.

## Task reading map

Start with the plan's shared handoff/boundaries and ledger, active and previous card, then follow the
optional reading map to authoritative criteria, specifications, contracts, complete applicable decisions,
current obligations and checks. The map is an index, not authority or an exhaustive file allowlist.
Inspect callers/consumers and regression boundaries before deciding a change is local. Include applicable
originating-skill constraints and cross-cutting duties such as backup recovery. Follow the loading protocol
for complete approval units, current/cumulative history, legacy cards, stale/missing links and duplicate
or truncated reads. Never narrow mandatory evidence or checks to meet a token target.

Maintain and verify [plan navigation](../../../harness/05-records.md#plan-navigation) during
planning and task/continuation transitions. It locates authoritative records without copying their
status or narrowing the required reading set.

## Compatibility and completion

Original step numbers remain in the linked references: 1–2 entry; 2A/10A task; 3/3A planning; 4–8 work;
9–11 completion. A reference from an older handoff to a step resolves through this map.

A module is complete only with acceptance/test evidence, independent review, current contracts and
records, recoverable changes and an owner Module Report. A ledger task is complete only under 10A and
the task Definition of Done in AGENTS section 9. Report only evidence-supported availability. Keep
the caller's return destination, approvals and debugging history across sessions; never deploy here.
