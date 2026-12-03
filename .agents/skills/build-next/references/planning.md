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

### 3B. Refine an oversized existing task

A sizing failure within approved scope is an engineering planning issue, not by itself an owner
decision. Load this phase and switch the current invocation to planning before returning a pause.
Write no application code in this phase. If implementation already began, preserve/reconcile its
actual changes, failures and safe state first; do not mark incomplete work Done or erase attempts.

1. Assess the complete session workload: required reading, implementation, checks, independent
   review where applicable, regression and closeout. Distinguish an intrinsically oversized task
   from a viable task that exceeds this chat's remaining context. Investigate a smaller implementation
   approach or safe decomposition; line counts alone do not prove feasibility or impossibility.
2. Refine the existing ledger within approved scope, criteria, contracts and limits. Preserve completed
   tasks/evidence, stable IDs and historical cards; do not restart at T1 or renumber history. Give each
   resulting task an observable working increment, dependencies, scope and named checks. Map every
   original criterion to a resulting task/check. Cleanup and other first-mutation protections must
   already exist for every effect introduced by each increment; do not defer safety to a later task.
3. Fully detail the first executable task; outline later tasks. Check coverage, dependency order,
   safe intermediate states and credible one-session size, including verification/review/closeout.
   Reapply 3A's task-count/thin-slice assessment if the ledger grows; more tasks alone do not justify
   bypassing it. Keep all caps, exclusions, unresolved gates and cumulative debugging history.
   If a changed scope/contract or uncovered approval trigger is necessary, use the existing procedure.
4. Record the checked breakdown in the existing plan, evidence in STATE, next action in STATUS and
   preserved resumption snapshot in HANDOVER. Checkpoint under section 12. Report planning completed,
   not implementation completed, with one plain line per task and evidence links. End this invocation;
   do not implement the first new task in its remaining context. Under Auto Build, return Continue
   for the next ready task only when all applicable gates/holds permit it. The parent launches a fresh
   sidebar chat; the repository plan remains authoritative, not the parent's copied breakdown.
5. If remaining context prevents safe completion of planning, preserve a concrete planning handoff:
   blocker identity, inspected evidence/estimates, approaches considered, constraints, remaining
   questions, exact next planning outcome and prior allowance use. Record the next phase as planning
   in plan/STATE/STATUS. During Auto Build only, permit one fresh planning-only chat for this same
   unchanged blocker; record allowance consumption before dispatch in run metadata. It must produce
   an executable checked plan or report the specific constraint and pause. Do not repeatedly hand
   off unchanged planning or reset this allowance through a new chat/run/ID. This allowance never
   overrides a human hold, approval gate or exhausted debugging limit. Outside Auto Build, report
   the planning handoff under normal owner-controlled fresh-chat guidance.

Planning-only work does not rerun unchanged application baselines merely to create activity. Read
relevant evidence and run planning/document checks; targeted safe investigation remains permitted.
Before implementation the new task session still performs its required baseline/previous-task entry
review. Evidence invalidated by changes must be re-established; do not claim historical checks are fresh.
