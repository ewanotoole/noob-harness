# Planning

### 3. Plan

Single-session work uses this step. Longer work uses 3A, and in a later task session the active card is the plan.

Create or update an implementation plan from `templates/IMPLEMENTATION_PLAN.md`. List intended files,
changes, tests, risks, shared-file impacts and any routine dependencies to be added.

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

### 3A. Planning session (work that needs more than one session)

Write no application code.

1. **Divide.** In the plan's ledger, list ordered, small tasks that each fit one session and leave a working, tested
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
