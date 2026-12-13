# Task entry and checkpoint

### 2A. Task session start: baseline and entry check

Read the ledger table, active card and previous task's card/commits. Before expensive baselines,
confirm structural readiness under harness/08-modules.md. A checked plan stays executable unless
material new evidence invalidates it. Ordinary implementation details remain within the task;
only demonstrated structural failure routes to planning3B. All baseline and review duties remain.
Before changing implementation files:

1. **Baseline.** Establish current passing evidence for the applicable existing checks in `TESTING_STRATEGY.md` (none yet: record Not applicable). Run checks without valid reusable candidate/environment-bound evidence, and honour explicit fresh-execution requirements. If they fail
   or cannot run, do not build on them: reopen the previous task (for the first task, treat it as a blocker) and
   apply `AGENTS.md` section 13 with the cumulative history.
2. **Entry check.** Apply the evidence-reuse rule below; a new task alone does not invalidate existing results. First task: re-run the coverage check in 3A and read the plan as a reviewer (oversized tasks,
   horizontal layers, criteria without a check, unscheduled gates). Later task: verify the previous task's named
   checks and compare its diff with its card, asking whether tests would still pass if the feature were broken,
   criteria lack tests, or changes exceed scope (step 9's review questions), plus stubs shown as working and
   traces that do not show what they claim. Record reviewer, findings and resolution in `STATE.md` (Task entry
   checks). It is independent only in a fresh session that did not write the code; otherwise record structured
   self-review. Critical or high findings reopen the task and block the active one.
3. **Readiness.** The card is complete, its dependencies are Done, its open product details are settled (ask one
   focused question per gap; never guess) and its gated triggers have approval evidence. If only this task is
   blocked, select eligible independent work under section 8 after safe closeout. Keep the blocked task open and respect mandatory stops.

### 10A. End of a task session

1. Mark the task Done only with its evidence trace in `STATE.md` (by task ID); a ticked box is not evidence.
   Otherwise reopen or block it.
2. Replace `HANDOVER.md` with what the next session must know: relevant decision pointers, unresolved
   assumptions, deviations from the card and why, and fragile areas. Preserve lasting facts in their
   authoritative records and the previous handover in Git or a verified local copy.
3. Write the next task's card in full and adjust later outlines within approved boundaries; repeat the 3A size
   check if the outline grew.
4. Update `STATUS.md` (active task; next action naming the next task, or the completion session) and, where they
   changed, `ROADMAP.md`, contracts, ADRs and the owner guide.
5. Commit as a verified checkpoint, excluding secrets and unrelated user changes, and push to the approved remote
   if configured (never force); record the result.
6. Tell the owner in plain sentences what now works, how to check it (or that there is nothing to try yet), anything
   needing their decision, and the next action naming the skill. This is not a Module Report. End with the
   fresh-chat reminder.

At entry use and verify [plan navigation](../../../../harness/05-records.md#plan-navigation).
At checkpoint refresh its pointers against the resulting ledger/card/obligations, including a pause
or completion transition; navigation neither marks a task Done nor makes paused work runnable.

### Record validation at task closeout

Apply [record validation](../../../../harness/RECORD_VALIDATION.md) before marking Done and
checkpointing. Link the observed STATE evidence, identify its candidate, review changed inputs
and reconcile affected summaries without changing requirements, approvals or historical results.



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
