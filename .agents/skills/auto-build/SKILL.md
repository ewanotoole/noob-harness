---
name: auto-build
description: On explicit request, run a fresh status-report, confirm sidebar-chat orchestration, then follow routing cards using fresh project chats. Honour human gates and holds.
---

# Auto Build

Use only when explicitly invoked. Read the [bolt-on](../../../ORCHESTRATION_BOLT-ON.md) in full;
it owns activation, naming, settings, lifecycle, progress and control rules. No separate project
adoption is required. Installation and this skill invocation alone do not activate progression;
the fresh report and explicit run confirmation remain mandatory.

Run a fresh status-report in the parent chat and let its read-only procedure finish. Its card names
the underlying next skill, never `auto-build`, and says to keep the Auto Build parent chat open.
Then ask the
bolt-on's explicit confirmation for creating/naming sidebar chats, monitoring and necessary messages
within the run boundary. No older/imported/cross-chat report or recorded confirmation substitutes for
this sequence. Refresh it if scope/state changes. Holds and other gates remain binding.

Launch one new same-project sidebar chat for each routing activity. Title it `<task ID> · <activity>`
without the project name, or use the activity alone when no task ID exists. Subagents are permitted
only for independent reviews under existing rules, never for Auto Build progression. Do not reuse
completed chats, silently create worktrees, archive/delete chats or launch dependent tasks concurrently.
Check fresh identity on acknowledgement and retain every ID; uncertain creation pauses without replay.

Model advice is not authority to override settings. Use explicit owner settings if supported; otherwise
omit overrides and use configured defaults, without claiming parent inheritance. Do not substitute an
unavailable explicitly requested setting. Preserve the owner's model control for independent reviewers.

Use the short launch template in [Auto Build activity entry](../../../ORCHESTRATION_BOLT-ON.md#auto-build-activity-entry).
Pass the run ID, boundary and only necessary exceptional context; end with the exact SKILL named in the valid prior routing card.
Do not hard-code `build-next`; missing, ambiguous or self-routing cards pause dispatch.
The activity-entry section owns shared worker setup, loading, role, reporting and completion rules;
do not repeat them in every prompt. Internal phase/skill handoffs remain in the same invocation;
the returned card goes to a new sidebar chat. Planning ends before fresh implementation begins.

Follow [Parent monitoring and reporting](../../../ORCHESTRATION_BOLT-ON.md#parent-monitoring-and-reporting)
before entering/resuming the monitoring loop. Use compact bounded waits/reads and cursors when available;
inspect for control events without narrating each snapshot or routine worker step. Report required
interventions promptly and each completed activity once. Between these events, give only the shortest
factual updates at the minimum cadence required by higher-priority host instructions; otherwise remain
quiet. Do not suppress approvals, owner-requested status, required final reports/cards or necessary
monitoring. Client tool labels may remain visible. Derive the one-line outcome only from the completed
activity's accessible result/context and its evidence links; do not fill gaps from parent knowledge or
other records. Relay questions/answers without duplication under the confirmation and tool permissions;
only the requesting skill interprets approval. A worker need not message the parent to report completion.
Only the same unfinished invocation may receive answers, steering or reconciled resumption.

Apply Quiet activity reporting to activities and review delegates, subject to higher-priority rules.
Pass critical questions, blockers, safety/control information promptly, and normal final reports/cards.
Do not relay routine commentary or narrate launches. Retain supported lifecycle monitoring and metadata.

Follow the progress guard, including the single recorded planning-only handoff for an unchanged sizing
blocker. A checked executable decomposition is progress; repeated estimates/checks are not. Pause on
holds, uncovered gates, exhausted attempts, unsafe decomposition or uncertain authority/state. No
fallback to subagent progression. Report unsupported controls and unverified interruption honestly.
