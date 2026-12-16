---
name: auto-build
description: On explicit request, run a fresh status-report, confirm sequential fresh subagents with routing-card model and reasoning selection, then follow cards. Honour human gates and holds.
---

# Auto Build

Use only when explicitly invoked. Read the [bolt-on](../../../ORCHESTRATION_BOLT-ON.md) in full;
it owns activation, settings, worker entry, lifecycle, quiet reporting, recovery and progress rules.
No separate adoption brief is needed. Installation/invocation alone does not enable progression.
Apply the bolt-on's [milestone progression boundary](../../../ORCHESTRATION_BOLT-ON.md#milestone-progression-boundary):
default to permitted activities throughout the current approved milestone, including plan-project;
honour narrower owner limits and genuine gates. Do not end a run merely because one activity finished.
Verify the provenance of narrower owner limits. Pending approval is not a permanent run exclusion;
ordinary start confirmation does not establish an agent-added independent restriction. Recheck newly
approved same-milestone work for continuation under the bolt-on before accepting Finished.

The parent completes a fresh read-only status-report itself, with the underlying next skill (never
auto-build) and parent-open reminder. Then ask only: "Do you approve starting this Auto Build session?"
The preceding fresh report/card establishes the boundary and includes covered recurring backups
briefly in its existing backup line when applicable. Follow the bolt-on's Backup scope in the run
confirmation for complete authority checks and consent records. Do not repeat the context, append
permission boilerplate, relocate the long question into a separate paragraph, or add a routine
"awaiting confirmation" summary. Older/imported consent cannot substitute. Only an explicit reply
starts this described session; holds, platform confirmations and action approvals remain binding.

## Explicit progression-worker settings instruction

For each permitted routing card in this confirmed run, this skill explicitly instructs the parent to
set BOTH the subagent model and reasoning_effort to the card's exact pair under harness/18.
Recommend GPT-6.1 Sol Medium for the owner-selected parent. Ordinary build cards use GPT-6.3 Astra Low unless a higher row applies.
Current mappings: GPT-6.1 Sol -> gpt-6.1-sol; GPT-6.3 Astra -> gpt-6.3-astra; Low or Light -> low; Medium -> medium;
Extra High -> xhigh; Max -> max only for its separately approved bounded diagnostic pass.
Verify current tool support and card consistency first. Use fork_turns="none" with these overrides;
full-history forks inherit settings and cannot implement this model-selection route. Missing,
contradictory or unavailable pairs or changed tool restrictions pause; never silently use defaults,
substitute versions/effort, select Ultra or fall back to sidebar chats. Parent settings and review
delegate inheritance remain unchanged. Do not add routine per-activity approvals for covered pairs.

## Dispatch and control

Enforce [milestone review routing](../../../ORCHESTRATION_BOLT-ON.md#milestone-review-routing) before every dispatch and at closeout. The dedicated milestone-review worker is a fresh sequential activity using the review row and the same explicit progression overrides and controls. No nested delegation or routine extra model call for counting. A reserved interrupted review follows [same-review recovery](../../../harness/MILESTONE_REVIEW.md#interrupted-review-replacement) under all ordinary launch gates.

Apply the [outcome boundary](../../../ORCHESTRATION_BOLT-ON.md#outcome-and-handoff-boundary) before a new card. For a challenge inside an unfinished proposal apply the [review routes](../../../harness/MILESTONE_REVIEW.md#independent-review-within-an-outcome). The accountable writer records the fresh non-author's judgement. No nested reviewer delegation or duplicate full closeout. A [review exception](../../../harness/MILESTONE_REVIEW.md#owner-directed-review-exception) is a single explicit reservation for the named launch only. All other gates remain binding.

Check the [technical stop challenge](../../../harness/MILESTONE_REVIEW.md#challenge-a-technical-stop) before accepting a technical Finished. Apply [bounded handoff recovery](../../../ORCHESTRATION_BOLT-ON.md#recover-a-premature-handoff) only for a verified internal error in a still-confirmed run. Use the corrected card as the prior card only under that procedure. No restart, new permission or extra attempt. Use [plain-language waits](../../../harness/17-communication.md#blockers-and-waits) at material changes.

Before the first launch and each Continue, verify the [outcome choice and parent evidence](../../../ORCHESTRATION_BOLT-ON.md#outcome-and-handoff-boundary). Before accepting Continue or a milestone blocker, check the worker’s disposition under [cumulative effort](../../../harness/08-modules.md#cumulative-effort-for-one-outcome) and [independent work selection](../../../harness/08-modules.md#progress-around-an-unresolved-dependency) and the [progression boundary](../../../ORCHESTRATION_BOLT-ON.md#milestone-progression-boundary). Only the parent may dispatch sequentially after closeout. An alternative cannot bypass a stop, hold, required review, backup or Waiting for human.

Spawn one new worker for each next routing-card invocation, with the short project/run/launch/record
entry from the bolt-on; end with Use <exact SKILL from the valid prior card>. Never hard-code
build-next, copy ACTIVITY as an implementation plan, create a sidebar chat/worktree or delegate
nested progression. Independent reviews and bounded read-only specialists remain permitted under
[the specialist procedure](../build-next/references/specialists.md), with inherited settings. Verify identity
against every earlier worker; reconcile uncertain launches rather than replay them.

Before every progression-worker launch, including the first after confirmation, apply the bolt-on's
[parent context boundary gate](../../../ORCHESTRATION_BOLT-ON.md#parent-context-boundary-gate).
Use separate mark/check tool round trips and the editable PROJECT_RULES percentage. Only a valid
ALLOW plus all ordinary gates permits dispatch; STOP ends the run with the distinct context
termination card and fresh-chat restart instructions. BLOCK prohibits dispatch with its actual
cause. Never silently bypass unavailable telemetry or treat the stopped card as another activity.

A finished tool turn can still be an unfinished invocation waiting for a human. Only that same
unfinished invocation can receive answers, steering or reconciled resumption. Never reuse a completed
invocation for another card. No assumed close operation/capacity release; pause if fresh creation or
necessary review capacity is unavailable. Planning ends before a fresh implementation worker starts.

Apply [planning transitions](../../../ORCHESTRATION_BOLT-ON.md#planning-transitions) before dispatch
for a new planning topic and at any such switch within an activity. This is a required exception
to quiet reporting for parent and worker.

Apply [parent monitoring](../../../ORCHESTRATION_BOLT-ON.md#parent-monitoring-and-reporting) before monitoring, including deadline warnings and timed readiness checks. Default to no
owner-facing commentary while a subagent activity is unfinished: no progress relays,
keep-alives, "no change" notices or routine diagnostic/test/backup updates. Monitor
through supported bounded waits/inventory and available cursors. Surface only the
section's required interventions, planning transitions, explicit owner status requests and higher-priority
host-required updates. Give one short sourced summary after the activity completes
its required closeout. Keep the worker report and full routing card internal for validation
and dispatch. Never repeat the card, its fields or extra completion details in routine parent
updates. Preserve planning transitions, decisions with consequences in the linked brief when required, the initial report
and confirmation, and required stop or restart guidance. Do not announce the next launch.

Workers and reviewers apply Quiet activity reporting: no routine parent message stream. Deliver
critical interventions promptly and normal final reports/cards. Apply harness/17 question waiting and disappeared-question recovery; do not duplicate still-answerable native questions;
relay answers only to the requesting unfinished invocation, whose skill interprets approval.

Preserve the progress guard and build-next3B structural readiness/replanning rules; no context-based extra planning allowance.
Holds, uncovered gates, exhausted debugging and uncertain execution override Continue. Old sidebar
work is reconciled under the transition rule; installation never reopens chats, releases holds or
activates a run. Report unavailable controls and unverified interruption honestly.

## Covered backup control handoff

Follow the bolt-on's [Parent-owned routine backups](../../../ORCHESTRATION_BOLT-ON.md#parent-owned-routine-backups)
when the run explicitly includes backup scope and [backup is due](../../../harness/12-recovery.md#backup-timing). Workers prepare/review and freeze checkpoints;
the parent verifies and executes covered transfers and recovery in the consenting conversation.
Required backup requests/results are control messages, exempt from quiet-progress suppression.
No new activity or completion before mandatory recovery passes. Denials bind every agent;
never relocate a denied transfer. Existing stops, manual-work rules and short-confirmation fallback remain.

## Optional activity specialists

An activity worker may spawn one bounded Investigator or Verifier at a time under the linked
procedure. Specialists may not spawn descendants. Keep one accountable implementation worker,
required review capacity, independent-review criteria, existing holds/attempts and quiet reporting.
This grants no progression, model-override, implementation, backup or run-activation authority.

## Verification growth and execution health

Apply [verification effort and execution-health monitoring](../../../ORCHESTRATION_BOLT-ON.md#verification-effort-and-execution-health-monitoring).
Do not treat a waiting parent as proof a worker is still active. Reconcile worker/command state and
batch progress, preserve evidence and existing control/approval boundaries, and report unavailable
health evidence honestly. Growth assessment within authority is not an automatic owner gate or
another planning dispatch. Keep routine progress local under the quiet-reporting rules.
