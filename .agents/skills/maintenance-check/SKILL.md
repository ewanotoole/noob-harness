---
name: maintenance-check
description: Check security updates, backups, renewals, errors and costs for released or operationally used software, including local installations. Pass updates to build-next and releases to go-live; never deploy here.
---

# Maintenance Check

The rules in `AGENTS.md` apply. Use during operational use, including local use, or when the owner reports a
security notice. This is a check-up, not a promise of continuous monitoring or an automatic schedule.

## Procedure

1. Load context under section 16. Read `PROJECT_RULES.md`, `MAINTENANCE.md`, `TECH_STACK.md`,
   `TESTING_STRATEGY.md`, the owner guide and relevant module states. Identify the verified live
   version, check-up scope and available access. Establish actual use under section 9. For an already
   used local preview with no handover, protect its installation/data, record the gap and perform only
   authorised safe checks; recommend `go-live` for the missing local handover. If there is neither a
   release nor operational use, recommend a development/release skill without inventing an installation.
2. Use the project's actual audit tooling to inspect runtime and dependency security notices and
   available updates. Distinguish security patches, other patches, minor and major/breaking updates.
   Record unavailable checks; an unavailable audit is not a clean result.
3. Check backup evidence and perform an isolated restore check at the agreed interval, under the
   permissions in section 10. Inspect renewals, actual costs against `PROJECT_RULES.md`, and existing
   error logs/alerts where accessible. Do not subscribe, renew, send data to a new destination or
   touch live data without the required approval. Highlight urgent findings promptly.
4. Propose updates with impact and recommendation. Routine reversible local security/patch updates
   may proceed within the approved scope and autonomy rules; major/breaking updates and any other
   section 10 trigger need a decision brief. A patch label never overrides an approval trigger.
   For approved updates, prepare the internal handoff in `templates/IMPLEMENTATION_PLAN.md`:
   request type **Maintenance update**, return to **maintenance-check**, on an appropriate branch in
   an isolated workspace/runtime with safe data (a branch alone is insufficient), with full-suite
   regression checks and rollback considerations. Invoke `build-next` from its
   request check and resume here with its evidence. Defects use `fix-bug`; changed requirements
   use `change-feature` or `add-feature`, with the relevant return destination.
5. **Never deploy from this skill.** Updates to a released or operationally used application require `go-live`,
   regression verification and a new explicitly approved Release brief. Standing approvals cannot
   cover deployment. State what remains live and what is only prepared locally.
6. Record the check date, actual checks/results, gaps, findings, update evidence and next due date in
   `MAINTENANCE.md`. Confirm who will initiate the next check and whether a requested reminder is
   actually configured. Do not create or reschedule reminders without the owner's request.
7. Update status and handover, preserve recoverability under section 12, and report in plain English:
   checked / not checked, urgent concerns, decisions with recommendations, local versus live changes,
   and one next action. Use `go-live` when a tested update awaits release; otherwise point to the next
   check-up. A check-up can finish with disclosed gaps; do not describe unchecked areas as healthy.
   Apply section 4 fresh-chat guidance where appropriate and section 13 to repeated diagnosis failures without
   resetting attempts when returning from another skill or session.
