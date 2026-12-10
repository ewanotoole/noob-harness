# Project Roadmap

> The agreed delivery plan. Update it when scope or dependencies change, and obtain approval where
> required (`AGENTS.md` sections 7 and 10). Milestones after M1 are **provisional** until the user has
> tried the thinnest working slice and confirmed direction.

## Status definitions

Use the [roadmap status definitions](harness/05-records.md#roadmap-status-definitions).
Apply [record preservation](harness/05-records.md#preserving-records-during-updates) when filling
or updating this plan. Keep its applicable gates, criteria, dependencies and history; link completed
checks to durable evidence rather than a replaceable handover.

## Milestones

### M0 — Discovery and project setup

- [ ] Requirements documented, prioritised and approved.
- [ ] Project tier, spending limits and regulation flags recorded in `PROJECT_RULES.md`.
- [ ] Architecture, technology and delivery plan approved.
- [ ] `TECH_STACK.md` and `TESTING_STRATEGY.md` recorded (plus `ARCHITECTURE.md` and ADRs in the
      Standard tier).
- [ ] Setup checks have observed evidence; limitations and the supported loading route are recorded.
- [ ] Git or the disclosed alternative recovery method, and the approved local structure, established.
- [ ] `OWNER_GUIDE.md` created; any not-yet-runnable instructions labelled honestly.
- [ ] Remote backup and account ownership decided (approved, or risk accepted and recorded).

### M1 — Thinnest working slice

- **Outcome:** The smallest end-to-end version of the most important workflow, running for real
  (it may be rough), so the owner can see and try it.
- **Dependencies:** M0.
- **Module:** [module-name]
- **Acceptance criteria:**
  - [ ] [Observable criterion]
  - [ ] [Observable criterion]
- **Evidence:** [Link to module STATE and Module Report]
- **User checkpoint:** The owner tries the slice using the "How you can check this yourself" steps and
  chooses: continue as planned / adjust the plan (Change request brief) / stop.
  - [ ] Checkpoint completed and recorded; later provisional milestones remain blocked until then.
  - **Owner response and date:** [Exact choice/feedback, or Awaiting owner]
  - **Guide/report instructions verified:** [Evidence; owner steps Not yet tried until feedback]
  - **Lite usability observations, if trialled:** [Use `LITE_TRIAL.md`; actual participant feedback, help needed and friction; Not run until observed]
  - **Intended use after M1:** [Continue preview / Request local handover or hosted release before operational use]

### M2 — [Name] (provisional)

- **Outcome:** [User-visible outcome]
- **Dependencies:** [Milestone or contract dependencies]
- **Module:** [module-name]
- **Acceptance criteria:**
  - [ ] [Observable criterion]
- **Evidence:** [Links]

### Final system integration and release verification

Use `connect-pieces` for ready boundaries. The final release gate is in `.agents/skills/go-live/SKILL.md`.
Record each release's agreed scope below; future work may remain outside it without silently
waiving anything promised for that release.

- **Current release scope / candidate:** [Milestones or changes, candidate and target]
- **Release history:** See `MAINTENANCE.md` once created

- [ ] Required module contracts reconciled (where applicable).
- [ ] All milestones in this release scope complete, or explicitly waived by the user.
- [ ] Required integration tests pass.
- [ ] Critical end-to-end workflows pass.
- [ ] Regression tests pass.
- [ ] Security, privacy, backup/restore and operational checks completed as applicable.
- [ ] Owner has tried the critical workflows, or has chosen in writing to rely on test evidence.
- [ ] Known risks and limitations presented to the user.
- [ ] Independent whole-release review offered when warranted; choice resolved and any accepted review completed, with lead module STATE evidence (or explicitly cancelled by the owner).
- [ ] Owner guide usable; check-up owner/interval/reminder arrangement agreed.
- [ ] This release/deployment explicitly approved for its candidate and target.
- [ ] Deployed result verified or failure/rollback clearly reported and recorded.

### Maintenance (recurring during operational use, including local use)

Use `health-check` on the interval in `MAINTENANCE.md` (monthly by default). A recorded due date is
not a scheduled task. Every update to an operational installation uses `go-live` before reaching users.
Local operational use has the same protection and update gates; a local handover does not require hosting.

## Dependencies and sequencing

[Explain important dependencies. Do not assume that roadmap order alone defines readiness.]

## Scope changes

The change-request log (`AGENTS.md` section 7).

| Date | Request (user's words) | Change and impact | Class (Contained / Material) | Brief / approval |
|---|---|---|---|---|
| 2026-12-04 | “Feel free to prepare a brief unless you think it needs refining following inspection of mealmind.” Full request with local-path redaction in linked SPEC. | Evidence-based task readiness and bounded replanning; read-only backend-history inspection, preparation only. | Material: operating rules, section10(11) | [Queued draft](modules/focused-planning/DRAFT_BRIEF.md), no decision ID or approval; DB-044 remains current. [Scope](modules/focused-planning/SPEC.md), [evidence](modules/focused-planning/STATE.md). |
| 2026-12-04 | “I'm pretty sure I've seen a subagent spawn a subagent, e.g. for reviewing entry check, is that evidence enough that this would work? I like the idea though. Lets go ahead with a decision brief” | Proposed bounded Investigator/Verifier delegates, one accountable worker and finite synthetic trial; no rules changed. | Material: operating rules, section10(11) | [DB-044](docs/decisions/DB-044-bounded-specialists.md), Option A approved; [scope](modules/specialist-delegation/SPEC.md) |
| 2026-12-04 | “Just give me the completion summary after a task has finished, as I've already asked for” | Prepared explicit parent progress exclusions; retains task summaries, required interventions and host precedence. | Material: operating-rule clarification | Historical proposal status; subsequently approved and installed under [DB-042](docs/decisions/DB-042-task-completion-reporting.md); question recovery resolved separately under DB-039 |
| 2026-12-03 | “can we remove all private information from the files so backups can proceed unrestricted?” | Assessed current/outgoing privacy findings; proposed exact archived-path redaction, cleaned unpublished continuation and neutral metadata, retaining all backup/platform checks. | Material: bounded archive/history exception | [DB-038](docs/decisions/DB-038-backup-privacy-cleanup.md), approved; [evidence](modules/privacy-cleanup/STATE.md) |
| 2026-12-03 | “fix-bug” following repeated backup-approval interruptions; redacted report in linked STATE | Assessed consent/context gap; proposed combined run backup consent and parent-owned transfers, retaining cadence and platform checks. | Material: operating rules | [DB-037](docs/decisions/DB-037-auto-build-backup-consent.md), approved; [assessment](modules/backup-run-consent/STATE.md) |
| 2026-12-02 | “Okay please prepare the amendment” | Prepared and subsequently installed the approved narrow routine-backup platform-confirmation exception in both harness copies. | Material: operating rules | [DB-030](docs/decisions/DB-030-routine-backup-confirmations.md), approved and installed; [specification](modules/backup-confirmations/SPEC.md) |
| 2026-12-03 | “Please produce a proposal to amend the bare harness here and mealmind.” | Proposed fresh subagents, automatic routing-card model/effort adherence and minimal commentary; complete request and scope in [SPEC](modules/auto-build-subagents/SPEC.md). | Material: operating rules | [DB-036](docs/decisions/DB-036-subagent-auto-build.md), approved; installation evidence in [STATE](modules/auto-build-subagents/STATE.md) |

## Sidebar Auto Build and replanning amendment — 3 December 2026

Approved request and exact owner wording: [DB-031](docs/decisions/DB-031-sidebar-auto-build-replanning.md). Material operating-rule amendment;
criteria and verification: [modules/sidebar-auto-build/SPEC.md](modules/sidebar-auto-build/SPEC.md). No product milestone, approval,
availability or owner hold changed. Titles omit the project name.

## Auto Build permission amendment — 3 December 2026

Material operating-rule request and exact owner wording: [DB-032](docs/decisions/DB-032-auto-build-permission.md).
Criteria and checks: [SPEC](modules/auto-build-permission/SPEC.md), [STATE](modules/auto-build-permission/STATE.md).
Remove separate adoption only; preserve fresh-report run confirmation and every product gate.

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

## Proposed consistency amendment — 3 December 2026

Owner request: “Please prepare the consistency amendment for both harnesses, covering the issues you found while preserving MealMind’s project-specific rules and archived approvals.”
Material operating-rule change, section 10(11). [DB-035](docs/decisions/DB-035-harness-consistency.md) approved; installation evidence is in module STATE; [scope and checks](modules/harness-consistency/SPEC.md). Existing backup obligations remain.

## Question waiting and recovery proposal — 4 December 2026

Material operating-rule amendment, section 10(11). Preparation request and exact scope are retained
in [SPEC](modules/question-persistence/SPEC.md); [DB-039](docs/decisions/DB-039-question-waiting-recovery.md) approved installation.
Both-target rules installed; checks and limits are in module STATE. No optional timeout or assumed answer.

## Read-only harness review skill — 4 December 2026

Owner request: “Can you please write a new harness skill to perform these checks?” Material harness-rule extension, directly authorised in [DB-041](docs/decisions/DB-041-check-harness-skill.md). Auxiliary check-harness retains nine lifecycle entry points; [scope](modules/harness-review-skill/SPEC.md). No MealMind installation or automatic review.

## Task completion reporting clarification — 4 December 2026

Request, exact wording and scenario criteria: [reviewed proposal](modules/auto-build-entry/REPORTING_PROPOSAL.md).
Material operating-rule amendment, section 10(11), approved by "Proceed" in
[DB-042](docs/decisions/DB-042-task-completion-reporting.md). Bare-harness installation only;
[evidence](modules/auto-build-entry/STATE.md). No product milestone, active run, question
recovery rule, other installation or backup permission changed.

## Verification quality and record validation — 4 December 2026

Approved harness maintenance [DB-043](docs/decisions/DB-043-verification-record-validation.md).
Request (personal installation path redacted): “Lets build these recommendations into bare noob-harness
and the MealMind installation - [local installation path redacted]”.
Material section10(11) change; reviewed scope already approved. [SPEC](modules/record-validation/SPEC.md)
and [evidence](modules/record-validation/STATE.md). Preserve all product/M0/M1/release gates.


## Focused planning amendment — 4 December 2026

Selective harness 1.37 approved in [DB-045](docs/decisions/DB-045-focused-planning.md). Structural readiness replaces context-based sizing; checked tasks proceed to build unless new evidence invalidates them. [Evidence](modules/focused-planning/STATE.md). Existing owner holds, pending decisions, product next action and recovery restrictions remain. No run resumes through installation.


## Bounded specialist support — 10 December 2026

[DB-044](docs/decisions/DB-044-bounded-specialists.md) authorises harness1.38 / Auto Build1.19:
read-only Investigator/Verifier roles, one accountable worker and existing control boundaries.
[Evidence](modules/specialist-delegation/STATE.md) owns the bounded trial, checks and local recovery.
No product change, model override, new run/resume, external upload or relaxation of backup scope.
