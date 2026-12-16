---
name: status-report
description: Give a short read-only status update on project progress, availability, backup status, pending decisions and the next action, including at the start of a new chat. Always stop after reporting.
---

# Status Report

The rules in `AGENTS.md` apply. This skill is strictly read-only. Apply the [descriptive identifier guidance](../../../harness/17-communication.md#descriptive-names-and-identifiers-in-summaries) to each report; explain legacy task/check IDs without renumbering or editing them.

## When to use

Use when the owner asks where things stand, opens a new chat without asking for work, or wants to
know what to do next. Other action skills load context themselves; this skill is optional before them.

For a detailed project health or alignment review use `health-check` directly. Loading status records inside another skill does not trigger the status-report reminder.

## Procedure

Check the [milestone position](../../../harness/MILESTONE_REVIEW.md#checkpoints-and-routing) read-only on initialised projects. Report gaps, never fix them here. Where eligible, name milestone-review on the card if due before delivery. Preserve blocking questions, holds and activation requirements.

1. Read `AGENTS.md`, `PROJECT_RULES.md`, `STATUS.md`, `ROADMAP.md`, `HANDOVER.md` and
   `DECISION_BRIEF.md`. Read the relevant module `SPEC.md` / `STATE.md`, and technology or testing
   records only as needed. If the project is uninitialised, say so and recommend `plan-project`.
   Apply `harness/LOADING.md`: load governing/current sections and all open-obligation pointers,
   then the evidence needed for this report. Scan headings and broaden the read for legacy records
   with no reliable current index. Do not load every historical task or decision by default.
2. Inspect local Git branch, changes and recent history without altering the working tree or index.
   Check existing backup evidence. Local commits or a configured remote do not prove a successful
   push; say when the last successful backup cannot be verified. Do not fetch/push Git or run application
   tests here. Read-only public documentation lookups for current model advice are permitted; do not
   upload project content or change model settings to make a recommendation.
3. Compare records with actual files and available verification evidence. Report inconsistencies;
   do not repair records or invent missing progress.
4. Check the current brief, blocked dependencies, defects and M1 owner checkpoint. A revised brief
   still awaiting approval is a pending decision. Read `MAINTENANCE.md` if it exists and mention a
   due check-up; report the current verified live version separately from unreleased work.
   Check actual local/hosted operational use under section 9; flag a missing handover or unknown
   installation/data protection without changing records, stopping services or running write-capable checks.
5. Give a short plain-English report: what works and where to open it (pointer to `OWNER_GUIDE.md`),
   what is built versus live, what was last verified, backup status, blockers or decisions, and one
   recommended next action naming the skill. If a task ledger exists, add one line of task progress (done, active
   and next task). Show [progress by level](../../../harness/17-communication.md#descriptive-names-and-identifiers-in-summaries) in the same short report, including setup decisions without a ledger. If `STATUS.md` is stale, explain the proposed correction.
   End every owner-facing status report with the existing four-part reminder in section 4,
   including when the owner asked only for status or the report is short. Read the selection guidance
   in `harness/18-model-selection.md`. Recommend the model, reasoning level and skill for the next
   activity identified in the report, with a concise reason. Keep ACTIVITY consistent with the body,
   including any evidenced correction to stale STATUS wording. Use the existing conditional,
   blocked-work and no-next-task handling. Cite relevant model evidence and uncertainty in the
   response. During explicitly invoked Auto Build setup or an activity in its run, use section 4
   of AGENTS.md's Auto Build reminder: keep the parent chat open. Recommend the underlying next
   work skill, never `auto-build`; the launcher handles confirmation after this read-only report
   finishes. In Auto Build setup, identify the milestone, permitted progression and actual gates under
   the bolt-on's [milestone boundary](../../../ORCHESTRATION_BOLT-ON.md#milestone-progression-boundary);
   do not silently scope the run to only the first activity. Invocation is not confirmation.
   Describe unapproved same-milestone work as awaiting its required approval, not permanently outside
   the run. Identify the owner's explicit wording/choice for any independent narrower run limit;
   generic confirmation of an agent-written report does not establish such a choice.
   The report remains read-only and ends after this block.
   Report existing handover readiness or gaps; do not write or
   repair a handover. An opening prompt may point only to records that actually exist.
6. **Stop.** Do not edit any file (including status or handover), install, build, commit, push, deploy,
   schedule maintenance or start another skill. An approved roadmap does not override this boundary.

If the owner separately authorises work after the report, use the appropriate action skill and its
approval rules. A combined request such as "tell me where we are, then build the next milestone"
authorises a separate action after this skill finishes; a request for a status report alone does not.
