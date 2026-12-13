# Whole-piece completion

### 9. Verify completion and review independently

Single-session work and the completion session (the whole piece of work, not only the last task) use this step;
a task session uses 10A.

- Check every acceptance criterion against the Definition of Done (`AGENTS.md` section 9). Classify each as
  passed, failed, blocked, not run or not applicable, with evidence in `STATE.md`.
- **Independent review:** use a separate review agent or fresh session if the platform supports it.
  Otherwise do a structured self-review: re-read the acceptance criteria and the diff as if reviewing
  someone else's work, and look for tests that would still pass if the feature were broken, criteria
  without tests, and changes outside scope. Record the reviewer, findings and resolutions. A completion session
  in a fresh chat counts as a fresh session if it did not write the code under review.
- Apply section 4's user-controlled model policy to reviewers too: inherit the current user-selected
  settings unless the user chooses otherwise; do not secretly upgrade a delegated reviewer. A fresh
  reviewer context is separate from a model change. This build review does not replace an accepted
  whole-release review in `go-live`.
- Do not mark the module complete if critical acceptance criteria are unmet or critical/high defects remain.

### 10. Record and checkpoint

- Update the module `STATE.md`, then `ROADMAP.md` and `STATUS.md` (including the single next action).
- Update contracts, ADRs and architecture documents where required.
- Replace `HANDOVER.md` with the latest resumption snapshot; update `OWNER_GUIDE.md` where operation
  or owner checks changed.
- Perform the cross-record consistency check in AGENTS section 16.
- Apply [record preservation](../../../../harness/05-records.md#preserving-records-during-updates):
  inspect removed content and evidence references, including links into replaced summaries.
- Review the changes for the checkpoint, excluding secrets and unrelated user changes. Save the
  report and internal return result in step 11 before the final commit/push so they are recoverable too.

If Git is unavailable, record that limitation and the recovery approach.

### 11. Report to the user

Single-session work and the completion session use this step.

Write a **Module Report** from `templates/MODULE_REPORT.md`. It must include "How you can check this
yourself" in plain steps, what passed, failed, was not run or blocked, what is not done, and any routine
dependencies added or costs incurred.

State availability using `AGENTS.md` section 9, where the owner can try the candidate, and the
existing live version if different. A tested local change is not a deployed update. If this changes a
released or operationally used application, record `go-live` after any required caller verification;
never deploy here or reuse a previous Release approval.

If this was M1, ask the owner to try it using the owner guide/report and choose continue, adjust the
plan (a Change request brief if material), or stop. Record the outcome in `ROADMAP.md`; later
provisional milestones stay blocked until that response. Do not claim the owner tried it without evidence.
For Lite projects, use the optional observation procedure in `LITE_TRIAL.md` during the existing
checkpoint; record actual feedback and help needed, not an assumed usability pass. Explain that real
operational adoption needs the lightweight local handover in `go-live`, even without hosting.

For an internal handoff (for ledger work, in the completion session), record the result, evidence, unresolved issues and return destination in the
implementation plan, then return to the calling skill for its remaining checks. Do not recursively
start the same task or treat a return as deployment approval. Keep the single next action in `STATUS.md`.

After saving the report and return result, complete the verified checkpoint and push to the approved
remote if configured (never force). Record the actual recovery/backup result before the final response.

Present the next skill. At completion of a substantial milestone, and at the end of the planning and
completion sessions of a task ledger, finish the message shown to the owner in the chat window with the
fresh-chat reminder specified in AGENTS.md section 4. The reminder
must appear in chat, not only in the saved Module Report or project records.

Keep project records ready for resumption at meaningful checkpoints and before a planned pause,
following section 4. Do not wait for a handover request or require the owner to paste context into
the next chat. Preserve approvals, debugging history and any calling skill's return destination.

Reconcile [plan navigation](../../../../harness/05-records.md#plan-navigation) with the completed
ledger, retained constraints and unresolved duties. Point to the completion result where no current
card remains; do not erase history or imply that remaining release/recovery gates are closed.

### Record validation before completion

Use [record validation](../../../../harness/RECORD_VALIDATION.md) on affected current records:
supported mechanical checks plus semantic criterion/task/evidence/summary review. Resolve material
contradictions within permission and disclose legacy coverage; a clean checker is not completion.

### Specialist evidence and independence

Apply [specialist support](specialists.md): account for every delegate and unresolved duty before
completion. A specialist who authored or materially shaped implementation cannot independently
review that same implementation. Inspect primary evidence; a helper's verdict never replaces tests,
owner acceptance or release authority. Keep settings inherited and disclose unsupported controls.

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
