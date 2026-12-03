# Project Status

> Maintained during authorised work; read-only reports do not update it.
> Owns the single next action and concise owner-facing position. Detailed evidence stays linked.

- **Project and purpose:** [Name and one plain-English sentence]
- **Updated:** 2026-12-03
- **Stage / overall status:** Initialisation; Not started
- **Active milestone / task:** Backup privacy cleanup approved; isolated reconstruction checks passed. Auto Build1.16 / harness1.31 remains installed; live effectiveness unverified.
- **Availability:** [Not yet runnable / Ready to try locally / Awaiting release approval / Approved for release, not deployed / Deployed, verification pending / Live and verified / Release failed / rolled back]
- **What you can use / where:** [One sentence; OWNER_GUIDE.md or Not yet created]
- **Actual use:** Uninitialised template; verify actual use at entry
- **Operational version, installation/data and handover:** [MAINTENANCE.md or None established / Unknown; labels do not establish isolation]
- **Blockers / owner attention:** Privacy repair candidate passes; independent review, adoption and public recovery remain. Original private history stays local-only.
- **Pending decision:** None; [Privacy cleanup DB-038](docs/decisions/DB-038-backup-privacy-cleanup.md) approved. Prior DB-037 remains approved and installed.
- **Single next action:** Execute approved DB-038 in isolation, review the complete commit mapping, then adopt and verify the approved maintenance-branch backup. MealMind is outside this task; B3 remains separate.
- **Verification:** Auto Build1.16 independently reviewed and byte-verified in both copies; [checks and limits](modules/backup-run-consent/STATE.md). Live B3 not run.
- **Limits and backup:** [PROJECT_RULES.md and current recovery evidence]
- **Plan and gates:** [ROADMAP.md, including M1 acceptance; module STATE for accepted review checkpoints]
- **Resumption:** [HANDOVER.md]
- **Maintenance:** [MAINTENANCE.md or Not applicable; a date is not a scheduled reminder]



## Auto Build permission amendment — 3 December 2026

[DB-032](docs/decisions/DB-032-auto-build-permission.md) removes separate adoption; explicit confirmation
after a fresh report remains. [Current verification](modules/auto-build-permission/STATE.md).
No Auto Build run activated; product next action and existing gates remain unchanged.

## Auto Build activity-entry amendment — 3 December 2026

[DB-033](docs/decisions/DB-033-auto-build-activity-entry.md) installs Auto Build1.13 / selective harness1.27: short run-specific launches
load the shared activity-entry procedure. [Checks and limits](modules/auto-build-entry/STATE.md). Existing1.12
permission rules, product next action, active-run metadata and backup obligations remain unchanged.
This amendment does not activate, relaunch or steer an activity.

## Auto Build parent-reporting amendment — 3 December 2026

[DB-034](docs/decisions/DB-034-auto-build-parent-reporting.md) installs Auto Build1.14 / harness1.28 parent reporting rules.
[Evidence](modules/auto-build-entry/STATE.md#parent-reporting-amendment) owns checks and limits.
Product next action, current run control and backup/privacy obligations remain unchanged; no activity
was messaged or relaunched by this maintenance task. Host-required commentary still takes precedence.

## Consistency amendment — 3 December 2026

[DB-035](docs/decisions/DB-035-harness-consistency.md) installs revision 1.29 (selective in MealMind), retaining Auto Build 1.14 and project-specific rules. [Evidence](modules/harness-consistency/STATE.md). Existing product/run and backup gates remain.
