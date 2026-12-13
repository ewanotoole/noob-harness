# Planning

### 3. Plan

Work without a ledger and with one coherent outcome uses this step. Multiple coherent increments use 3A, and in a later task session the active card is the plan.

Create or update an implementation plan from `templates/IMPLEMENTATION_PLAN.md`. List intended files,
changes, tests, risks, shared-file impacts and any routine dependencies to be added.

For ledger plans, create or reconcile [plan navigation](../../../../harness/05-records.md#plan-navigation)
when preparing/refining the ledger and current card; retain shared boundaries and historical anchors.

For a bounded trial, complete the whole-trial allowance reconciliation in AGENTS section 8
before seeking execution approval. Later refinements keep approved caps and cleanup headroom.

Assess new engineering steps against the complete approved outcome before treating them as new scope.
Use the [brief necessity test](../../../../harness/03-approvals.md#before-creating-a-brief); a task split,
session boundary or internal handoff is not a new owner decision. Preserve explicit exclusions.

Check the plan against the "Approval always required" list (`AGENTS.md` section 10) and the existing
approval evidence. Obtain a brief only for an uncovered trigger or changed scope; do not ask again
for an action already explicitly approved. Ask one focused question for material ambiguity, and
prepare a brief before any resulting gated action. For shared files or another module, follow
"Scope changes" in section 10.

<a id="3a-planning-session-work-that-needs-more-than-one-session"></a>
### 3A. Planning session (multiple coherent increments)

Write no application code.

1. **Divide.** In the plan's ledger, list ordered, small tasks that each deliver one coherent working, tested
   increment (`AGENTS.md` section 8; thinnest end-to-end path first), ending with the completion task. For each: an
   observable outcome, the criteria or requirement IDs it advances (use existing stable IDs; label unnumbered roadmap
   criteria in the ledger rather than editing the roadmap), checks named before any code, dependencies, and files in
   and out of scope. Write task 1's card in full; leave the rest as outlines.
2. **Coverage.** Every criterion in scope is advanced by a task with a named check; every task traces to a criterion
   or states why it is enabling work, and the outline does not contradict the approved architecture or contracts
   (step 4). Record the result.
3. **Gates and open details.** Note each task's section 10 triggers and unsettled product details. Raise what blocks
   task 1 now, one at a time under `AGENTS.md` section 3; schedule the rest to be raised before the first task that
   needs them. Start no gated work.
4. **Size.** If the outline exceeds about eight tasks, or the first owner-checkable result is far off, propose a
   thinner first slice (a Change request brief if it materially changes the roadmap) instead of proceeding.
5. **Record and present.** Update the plan, `STATE.md` (Active task T1) and `STATUS.md` (next action:
   build task T1 using `build-next`); replace `HANDOVER.md` with the current resumption snapshot and
   checkpoint under section 12. Show the owner one plain line per task on what
   they will be able to try afterwards (or that there is nothing yet). They do not approve tasks but may say if
   something sounds wrong; revise if so. End with the next action and the reminder.

### 3B. Refine an oversized existing task

Apply structural readiness in harness/08-modules.md. Ordinary mechanics, bounded investigation
and local card corrections remain in execution; they do not require a planning-only activity.
Context capacity or anticipated compaction never selects planning or decomposition.

1. Name material new evidence, the failed readiness condition, why local correction is insufficient
   and the exact planning exit. Preserve actual work, safe state and cumulative attempts.
2. Refine only affected structure within approved boundaries. Each split must resolve that failure,
   deliver a working tested increment and include immediate protection/cleanup. Map every original
   criterion/check; preserve stable IDs, completed evidence and historical cards.
3. Detail the next increment and outline later work. Verify dependencies, coverage, safe states and
   meaningful checks. Retain 3A's thin-slice assessment, all limits and approval/debugging gates.
4. Record resolution in plan/STATE and reconcile STATUS/HANDOVER. Structural planning writes no
   application code. Once checked, checkpoint and return to build; confirmed Auto Build launches
   the next fresh implementation activity with required entry checks. Local implementation details
   and card clarifications do not impose this phase or a new launch.
5. Retain blocker identity, exit condition, evidence and prior passes across activities. More prose,
   unchanged estimates or another reviewer/chat/ID are not progress. Without executable resolution
   or new useful evidence, report a specific blocker and pause automatic progression; no further
   unchanged planning descendant. Recover genuine interruption by reconciling execution state and
   resuming the same unfinished phase, with no context-based extra planning allowance.

Planning-only work does not rerun unchanged application baselines merely to create activity. Read
relevant evidence and run planning/document checks; targeted safe investigation remains permitted.
Before implementation the new task session still performs its required baseline/previous-task entry
review. Evidence invalidated by changes must be re-established; do not claim historical checks are fresh.

### Verification scope and effort

Apply [cumulative effort](../../../../harness/08-modules.md#cumulative-effort-for-one-outcome) and [independent work selection](../../../../harness/08-modules.md#progress-around-an-unresolved-dependency) across tasks and reviews. Record the disposition at the existing checkpoint before further investment.

Apply the [verification contract](../../../../harness/13-debugging.md#verification-contract) before
substantial suite construction and the [effort checkpoint](../../../../harness/08-modules.md#verification-effort-checkpoint)
before further expensive work when its triggers occur. Keep local progress and worker health evidence
under [long batch monitoring](../../../../harness/13-debugging.md#long-batch-progress-and-execution-health).
An effort checkpoint is distinct from structural planning3B and grants no scope or criterion waiver.
At entry/checkpoint assess evidence freshness and [broader-use obligations](../../../../harness/09-completion.md#assurance-before-broader-use).
Reuse unaffected bound results after impact assessment; re-establish invalidated results and honour
explicit fresh-execution requirements. Never describe reuse as a newly run check.
