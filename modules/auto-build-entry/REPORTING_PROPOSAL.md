# Proposed clarification — task completion summaries only

4 December 2026. Reviewed proposal approved by the owner with "Proceed"; installation
and verification are recorded in STATE under decision DB-042.
Scope: bare-harness Auto Build parent reporting only. No other installation or active
agent is changed or messaged. Preparation originally left pending question recovery
decision DB-039 untouched; it has since been approved and installed separately.

## Request and intended result

Owner request, verbatim:
> Can we strengthen the instructions for the parent agent to not report on subagent progress during auto-build mode? its eating up context and I don't really care about it. I just want it to report the final outcome, as already specified

Owner clarification, verbatim:
> I don't need any of this commentary while the subagent is working. Just give me the completion summary after a task has finished, as I've already asked for

Retain one summary per completed task/activity. Do not replace this with one summary
for an entire multi-task run. DB-034 and DB-036 already establish the reporting intent;
the proposed clarification makes its exclusions explicit. Section 10(11) governs any
installation of changed operating-rule wording. DB-042 records explicit installation approval.

## Exact proposed wording

Insert at the start of ORCHESTRATION_BOLT-ON.md's Parent monitoring and reporting:

> **Task completion summaries only.** While an activity is unfinished, do not report
> subagent progress to the owner. Omit launch announcements, running/waiting notices,
> "no blocker/no decision/no new result" messages, partial review or test findings,
> diagnostic updates, checkpoint preparation, and routine backup/recovery narration.
> A new worker message, elapsed time, a changed snapshot, a passed check or a completed
> internal phase does not by itself justify parent commentary. Continue coordination
> and required record keeping without relaying that stream into the parent chat.
>
> Send one short completion summary only after the activity's required work and
> closeout have finished. Retain required reports, evidence links and the routing card;
> do not announce the next launch or add progress commentary after the summary.
>
> Before completion, surface only a required owner question/approval, an actionable
> blocker preventing authorised continuation, a safety/authority concern, uncertain
> execution requiring intervention, or a necessary stop/hold acknowledgement. Routine
> diagnosis within the worker's existing authority is not automatically a parent
> reporting event. Report an intervention once; do not follow it with repeated status
> or boundary reminders. Respond when the owner explicitly requests status.
>
> Higher-priority host instructions still apply. If they require an interim update,
> use the shortest factual sentence at the least frequent permitted cadence, without
> a subagent progress recap. This exception is not permission for optional commentary.
> Client-generated tool labels may remain visible. Never promise absolute silence.

Replace the skill's parent-reporting paragraph with:

> Read and apply Parent monitoring and reporting before monitoring. Default to no
> owner-facing commentary while a subagent activity is unfinished: no progress relays,
> keep-alives, "no change" notices or routine diagnostic/test/backup updates. Monitor
> through supported bounded waits/inventory and available cursors. Surface only the
> section's required interventions, explicit owner status requests and higher-priority
> host-required updates. Give one short sourced summary after the activity completes
> its required closeout; retain required reports/cards. Do not announce the next launch.

## Installation and checks after approval

Preserve original bytes; insert the bolt-on text and replace the skill paragraph;
reconcile the existing four reporting cases with this explicit filter. Update version
and factual evidence references under the existing harness procedure. Preserve all
monitoring, backup, recovery, question, stop and routing duties. No new services,
dependencies, spending, external transfer, product work or run activation.

Check the owner's examples: launch/wait/no-change messages, partial review counts,
diagnostic findings, test reruns and routine recovery steps produce no optional parent
commentary. A worker completing an internal planning phase is not task completion.
A required permission question or genuinely blocking failure is prompt and appears
once; a stop-after-task request is acknowledged once. A fully closed-out task receives
one sourced summary, then the next activity proceeds without launch narration.
Host-required updates remain a documented limitation, not a silence guarantee.

Small reversible prose amendment with no new monetary commitment. Declining leaves
the current wording. If the recommendation turns out to be wrong, restore the preserved
wording through the harness approval procedure. Static consistency checks cannot prove
live parent compliance; verify that separately during an owner-authorised run.
