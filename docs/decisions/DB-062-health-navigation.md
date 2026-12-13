# Decision Brief — Health checks and navigation

- **Decision ID:** DB-062
- **Brief type:** Change request
- **Presentation:** Permission request
- **Date:** 2026-12-13
- **Status:** Approved
- **Related module:** Harness document maintenance, paired with MealMind decision DB-141

## 1. Decision required

Approve one local reporting and navigation update for MealMind and noob-harness under section 10(11). Existing reporting, navigation and internal routing approvals cover earlier behaviour only.

## 2. Why this is needed now

> The new project-health-report skill could then just be called health check.

> Then implement the navigation compliance checks in both and retrospectively fix the issues in MealMind.

Recent edits displaced indexes and left historical work marked active. The detailed review also inherits an unwanted status reminder.

## 3. Recommendation

Use health-check for the six-section read-only review, including navigation compliance, and maintenance-check for operational maintenance including backups and costs. Retire the project-health-report name. Keep the review independent of status-report. End it with one action and no routing card. Preserve actual status reports, milestones, ledger-session and Auto Build rules.

## 4. Consequence of declining

Current names and reminder behaviour continue. Navigation would still depend on manual review.

## 5. What it means for you

Use the new names going forward. Check selected records at updates and during reviews. No new dependency, service, cost or scheduled work.

## 6. Risks and reversibility

Older prompts may use the former names. Update active instructions, preserve archives and require human judgement about link meaning. If this recommendation turns out to be wrong, restore prior guidance from Git through an approved correction.

## 7. How you'll know it worked

Both copies route reviews and maintenance separately. Tests flag missing or displaced indexes and suspect stale pointers. MealMind’s corrected navigation leads to current guidance without losing history or changing approval gates.

## 8. What approval covers

Local version 1.53, skill and reader updates, validator, tests, documentation, MealMind navigation repairs, verification and Git checkpoints in both copies. Preserve owner settings and project adaptations. No product changes, service access, uploads, scheduling, run activation or change to other reminder triggers.

## 9. Your response

13 December 2026. Original proposal used security-update-check. Owner reply, no redactions

> I'd prefer the security-update-check skill to be 2 words only - what is something else more appropriate?

Revised to maintenance-check for the full operational scope. Other terms unchanged.

13 December 2026. Final reply, verbatim, no redactions

> Approve with maintenance-check

The owner approved the revised paired local change in section 8 with maintenance-check, excluding uploads and changes to other reminder triggers.
