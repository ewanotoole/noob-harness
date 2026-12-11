---
name: go-live
description: Verify an agreed initial release or later update, obtain explicit release approval, deploy within that approval and verify the result. Use connect-pieces for unfinished connections.
---

# Go Live

The rules in `AGENTS.md` apply. Use for initial release and every later release, including bug fixes,
feature changes and maintenance updates. This includes a local operational handover; hosting is
optional. Passing tests or a standing approval never permits delivery into operational use.

## Procedure

### 1. Establish the release scope

Load session context under section 16. Read the roadmap, module evidence, owner guide and relevant
contracts, decisions and maintenance history. Identify the candidate commit/version, target environment,
changes since the last live release, and explicit release scope. Later roadmap work outside this release
may remain incomplete; do not silently waive anything within the release scope. If this is local-only
software, explain the delivery/install target instead of assuming hosting is needed. Establish actual
use under section 9. If the owner already uses a preview for real work, preserve that installation and
data, report the missing handover, and assess the actual version without claiming prior approval.

For a lightweight local handover, use the same release gate and one short Release brief, with only
applicable sections: exact version/install location, startup/stop, working data, backup/recovery,
acceptance and maintenance responsibility. Mark hosted-only checks Not applicable. Do not require
hosting, a new service or a separate handover skill. Deliver only after approval; section 9's protection
applies immediately to an already used installation, even while that approval is pending.

### 2. Verify the release gate

- Every milestone in this release scope is complete with evidence, or explicitly waived/deferred by
  the owner with consequences recorded. The M1 owner checkpoint is resolved before later milestones.
- Required contracts and connected boundaries are reconciled and tested. Unfinished connections
  go through `connect-pieces`; defects go through `fix-bug`, then return here for renewed checks.
- Required unit, boundary, integration, critical user-journey and regression checks pass. Examine
  actual results for the candidate, not roadmap checkboxes. Critical/high defects block release.
- Applicable migration, backup, restore and recovery checks are completed safely. Use isolated
  restore targets; never overwrite live data to test recovery without explicit approval.
- The code backup is current, or the owner's accepted risk is recorded. Check security, privacy,
  dependencies, operational readiness and relevant regulation flags without claiming an audit.
- Estimated costs are within approved limits; any new service, recurring charge or other approval
  trigger is explicitly covered. Check account ownership and necessary access without exposing secrets.
- The owner has tried the critical workflows or explicitly chosen in writing to rely on test evidence.
- `OWNER_GUIDE.md` explains operation, local versus live versions and recovery. Known limitations
  and residual risks are presented. Record unperformed owner checks honestly.

If no release can yet be made, record the blocker and next skill; do not proceed to approval as if ready.

### 2a. Offer independent whole-release verification

For important releases, explicitly offer an optional independent review: important calculations,
access controls, sensitive data, migrations, broad changes or substantial integrations are examples.
Explain the benefit and likely time/usage trade-off. Recommend a fresh review session/context. Do not create a new
user chat or switch a delegated reviewer's model automatically. For routine releases, record Not
requested unless offered or requested; this option need not block a routine release by default.

Record the owner's choice in the lead module `STATE.md`: Not requested / Awaiting owner choice /
Accepted, pending / Complete / Declined, with reason/response and scope/candidate links. For an
important release where a choice has been requested, resolve that choice before deployment. Once
accepted, the review is an outstanding release checkpoint until completed, or explicitly cancelled
by the owner with the reason recorded. Never silently downgrade it to self-review or Not requested.

For an accepted review:

- Prepare a fresh reviewer context and short opening prompt pointing to approved requirements,
  decisions, release scope, exact candidate and primary evidence. Supply only the relevant records;
  do not preload the implementation chat or lead with the implementer's conclusions.
- The reviewer independently loads requirements/decisions, inspects the actual candidate code,
  tests, results and relevant configuration, and checks the release across component boundaries.
  Treat implementation summaries as claims to verify. Same-model fresh review is valid; a different
  model is optional and does not guarantee correctness or independence.
- Permit only the agreed review and safe checks in an isolated environment. Do not fix application
  code, deploy, change settings or use unapproved live data/services. The reviewer may record its
  review evidence. Distinguish inspected prior results from tests actually rerun and unavailable checks.
- Save the reviewer/session identity, model/effort if observable, reviewed candidate/scope, criterion
  coverage, commands/checks and results, gaps, findings and resolutions in the lead module `STATE.md`.
  Link other module evidence rather than duplicating it. Self-review is not independent verification.
- Resolve critical/high findings before release. Route fixes through `fix-bug` and `build-next`,
  retaining cumulative debugging history. If the candidate changes, obtain the reviewer's confirmation
  of coverage for the new candidate and repeat affected checks; do not reuse an old review as if
  it covered a different version. A narrow build review cannot be relabelled as whole-release review
  unless its independence, final candidate and full release coverage actually meet these requirements.

Summarise the review choice, outcome/gaps and evidence link in the Release brief. Declining/cancelling
this optional review never waives required build review, tests, owner acceptance, defect thresholds
or explicit approval for this release. If independent review cannot be provided after acceptance,
report it as blocked and seek the owner's decision; do not claim it occurred.

### 3. Prepare the release and obtain approval

At first release/local handover, draft `MAINTENANCE.md` from its template (or preserve the record
created when earlier operational use was discovered). Agree the maintenance owner, interval,
next due date and reminder arrangement. A date is not an automation. Ask whether a reminder is
wanted; configure one only on request using an available scheduling capability. If unavailable,
explain how the owner can arrange it and record it as not configured. Do not block release solely
because the owner prefers manual check-ups; record that choice.

Prepare a one-page **Release brief** using `templates/DECISION_BRIEF.md`. Identify the exact candidate,
target, costs, accounts, data movement, checks and risks, backup and rollback method, and ongoing
responsibilities. Obtain explicit approval for this release and record it under section 3. Approval
for an earlier deployment or standing permission is insufficient. Any change to the candidate or
target requires fresh release approval. Material changes to data movement, costs or risk also require
renewed approval. Renew affected checks and any accepted independent-review coverage before treating
the changed release as ready; an old approval never authorises a different candidate or target.

### 4. Deploy and verify

Deploy/install only the approved candidate to the approved target. For local handover, verify the
agreed operating steps and safe data location; never overwrite working data as an installation shortcut.
Record **Deployed, verification pending**
until deployed checks actually pass. Verify critical workflows in that environment without
unapproved communications, charges or use of personal data. If verification fails, stop further
rollout, explain the impact and execute only recovery actions already authorised in the Release
brief; seek approval for additional destructive or otherwise gated recovery actions. Record failure
or rollback honestly. A previously successful release must remain distinguishable from a failed update.

### 5. Record and report

Record every deployment attempt in the `MAINTENANCE.md` release history: candidate, target, approval,
outcome, evidence and resulting verified live version. Keep test detail in module `STATE.md`.
Update the owner guide if operation changed, plus `STATUS.md`, `ROADMAP.md` and `HANDOVER.md`.
Checkpoint these records under section 12. Set the stage to Maintenance after a successful release.
Give the owner a plain-English result with availability, where to open it, what was checked,
limitations and the single next action. Never call a failed or unverified deployment Live and verified.
For local-only software, say "local operational installation"; Live and verified does not imply a website.
Include relevant fresh-chat advice under section 4. Prepare any agreed
handover during this authorised work and preserve decisions, release evidence and debugging history.

## Assurance promotion check

Before release approval, apply [assurance before broader use](../../../harness/09-completion.md#assurance-before-broader-use)
to the exact candidate, target and exposure. Reconcile due deferred verification and its criterion
mapping. A budget overrun or prior preview pass cannot waive mandatory security/data-integrity checks,
critical/high defects, required review, recovery, owner acceptance or release approval.
