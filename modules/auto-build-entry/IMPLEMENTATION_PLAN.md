# Implementation plan — Task completion reporting clarification

4 December 2026 · Single-session changed feature · change-feature → build-next → change-feature.
Authority: [DB-042](../../docs/decisions/DB-042-task-completion-reporting.md).
Outcome, exact wording and scenario criteria: [reviewed proposal](REPORTING_PROPOSAL.md).

Starting branch: maintenance/privacy-cleanup-20261203, commit 5a33812.
Pre-existing reporting STATE/proposal edits and untracked check-harness skill are preserved;
exclude the unrelated skill from this checkpoint. Bare reusable harness, no application
runtime or real-data mutation. Initially no other installed project was in scope; see the subsequent explicit MealMind
extension below. Preserve actual
originals in ignored .local/reporting-042/original before edits; no new upload authority.

1. Record existing explicit approval; install the exact bolt-on insertion and skill paragraph.
2. Reconcile the four reporting cases: actionable intervention filter, task closeout boundary,
   no optional host-exception progress recaps; preserve monitoring/routing/backup controls.
3. Update version and factual records. Check changed links, diff/whitespace, all owner examples,
   question recovery, holds, uncertain execution and completion/host-precedence regressions.
4. Obtain independent review under build-next completion step 9, with inherited settings.
   Preserve report, approval and evidence in a focused local commit. No upload authorised here.
5. Return to change-feature; next action is observed compliance in a future authorised run.

No dependencies, API/contracts, data model, spending or application tests apply. Existing
historical attempts remain in STATE; no product correction or retry is started here.

Concurrent check-harness creation advanced HEAD through 6484c20 to ef923fc during this
work. Its changes are retained as baseline; the initially untracked skill is now committed
by that activity. Reconcile shared records against ef923fc before this focused checkpoint.
Owner later explicitly extended the reviewed reporting installation to MealMind; its own
DB-105 and project-local records own that separate installation and preserve product work.
