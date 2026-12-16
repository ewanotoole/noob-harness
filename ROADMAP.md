# Project Roadmap

> The agreed delivery plan. Update it when scope or dependencies change, and obtain approval where
> required (`AGENTS.md` sections 7 and 10). Milestones after M1 are **provisional** until the user has
> tried the thinnest working slice and confirmed direction.

## Roadmap navigation

- **Milestones:** [Delivery milestones](#milestones)
- **Dependencies:** [Sequencing](#dependencies-and-sequencing)
- **Owner and release gates:** [M1 checkpoint](#m1--thinnest-working-slice), [Release gates](#final-system-integration-and-release-verification)
- **Scope-change history:** [Changes](#scope-changes)

## Status definitions

Use the [roadmap status definitions](harness/05-records.md#roadmap-status-definitions).
Apply [record preservation](harness/05-records.md#preserving-records-during-updates) when filling
or updating this plan. Keep its applicable gates, criteria, dependencies and history; link completed
checks to durable evidence rather than a replaceable handover.

## Milestones

### M0 — Discovery and project setup

[Identify the setup decisions that unlock the first usable result. Give each a short name,
dependency and decisive evidence. Include what would rule a route out. Use the existing checklist below.]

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
- **Intermediate outcomes:** [In dependency order, name each capability or decision, the first result the owner can try and the evidence needed to stop.] Apply [outcome selection](harness/08-modules.md#choose-the-next-outcome) here and in later milestones.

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

Use `maintenance-check` on the interval in `MAINTENANCE.md` (monthly by default). A recorded due date is
not a scheduled task. Every update to an operational installation uses `go-live` before reaching users.
Local operational use has the same protection and update gates; a local handover does not require hosting.

## Dependencies and sequencing

[Explain important dependencies. Do not assume that roadmap order alone defines readiness.]

## Scope changes

The change-request log (`AGENTS.md` section 7).

| Date | Request (user's words) | Change and impact | Class (Contained / Material) | Brief / approval |
|---|---|---|---|---|
| 2026-12-16 | “Go ahead and implement your four recommendations in both [application name withheld] and noob-harness. Keep both harnesses aligned and run the compatibility check afterwards. Can you also consider doing a retrospective clean up of the project documentation to align it with the generation principles of the new update? There is clearly considerable amount of bloat in the current documents which may be having an effect on outcomes.” | [Delivery controls](modules/document-maintenance/SPEC.md#delivery-controls), application name withheld | Material 10(11) | [Approved DB-085](docs/decisions/DB-085-delivery-controls.md) |
| 2026-12-15 | “Go ahead and implement your recommendations. Bring the missing procedures and skills into [application name withheld], align both harnesses at 1.68 and introduce the compatibility check for future amendments.” | Align local harnesses. Project name withheld. | Material 10(11) | [Approved DB-084](docs/decisions/DB-084-harness-compatibility.md) |
| 2026-12-15 | “Implement your recommendations in both harnesses” | [Milestone outcomes](modules/document-maintenance/SPEC.md#milestone-outcomes), local maintenance | Material, section 10(11) | [Approved DB-083](docs/decisions/DB-083-milestone-outcomes.md) |
| 2026-12-15 | “I approve Option A for both [application name withheld] and noob-harness. Please go ahead and implement the changes in both, including the migration of existing [application name withheld] records.” | Local reusable records, name withheld | Material 10(11) | [Option A](docs/decisions/DB-082-record-growth.md) |
| 2026-12-15 | “Please implement your recommendations in [project name withheld] and noob-harness. We also need to deal with documentation growth after this, specifically finding a more sustainable solution.” | [Delivery review](modules/document-maintenance/SPEC.md#delivery-review), local maintenance only. Project name withheld. | Material, section 10(11) | [Approved DB-081](docs/decisions/DB-081-delivery-review.md) |
| 2026-12-15 | “All reusable changes, including the brief format, approval rules and design skill (recommended)” | [Product design and approvals](modules/document-maintenance/SPEC.md#product-design-and-approvals) for local maintenance only | Material, section 10(11) | [Approved DB-080](docs/decisions/DB-080-product-design.md) |
| 2026-12-15 | "Proceed with implementation" | [Four techniques for the existing worker](modules/document-maintenance/SPEC.md#engineering-methods) | Material, sections 10(3), (4), (11) | [Approved DB-078 A](docs/decisions/DB-078-engineering-methods.md) |
| 2026-12-15 | "Noob harness should be aligned with the later version in mealmind" | [Keep a worker responsible for one useful result](modules/document-maintenance/SPEC.md#outcome-delivery) and publish the clean 1.61 starter | Material, sections 10(3), (4), (11) | [Approved DB-077 A](docs/decisions/DB-077-outcome-delivery.md) |
| 2026-12-14 | "Go ahead and bring public main up to version 1.60 using clean-harness, and make publishing the clean starter part of the normal harness amendment closeout going forward." | [Publish clean starter](modules/document-maintenance/STATE.md#starter-publication) | Section 10(4), (11) | [Approved DB-074](docs/decisions/DB-074-publish-starter.md) |
| 2026-12-14 | "Upload both 1.60 revisions including the 50% edit" | [1.60 backup](modules/document-maintenance/STATE.md#version-160-backup) | Section 10(4), (11) | [Approved DB-073](docs/decisions/DB-073-upload-160.md) |
| 2026-12-14 | "Go ahead and apply the consolidation, including those wording refinements, to both noob-harness and MealMind, without weakening any safeguards, adding bureaucracy or interfering with the current integration work." | [Proportionate engineering](modules/document-maintenance/STATE.md#proportionate-engineering) | Material section 10(11) | [Approved DB-072](docs/decisions/DB-072-proportionality.md) |
| 2026-12-14 | "Please include 1.59 in the integration and backups for both repositories once the current Auto Build finishes, and coordinate this with the other chat." | Include engineering judgement after the owner stop. | Material section 10(4) | [Approved DB-071](docs/decisions/DB-071-post-run-extension.md) |
| 2026-12-14 | "Make all seven of those amendments to both noob-harness and MealMind, without adding any more unnecessary bureaucracy or interrupting the current Auto Build session." | [Engineering judgement](modules/document-maintenance/STATE.md#engineering-judgement) | Material section 10(11) | [Approved DB-070](docs/decisions/DB-070-engineering-judgement.md) |
| 2026-12-14 | "Once the current Auto Build finishes, integrate the correction into MealMind main and perform the usual backups for both repositories." | Include the newer guidance with the fix. | Material section 10(4) | [Post-build approval DB-069](docs/decisions/DB-069-post-build-backup.md) |
| 2026-12-14 | "Make the harness amendments to noob harness and mealmind" | [Automation proportionality](modules/document-maintenance/STATE.md#attended-test-automation) | Material section 10(11) | [Approved DB-068](docs/decisions/DB-068-attended-automation.md) |
| 2026-12-14 | "Proceed with the identified correction" | [Fresh review evidence and navigation](modules/document-maintenance/STATE.md#fresh-review-evidence) | Material section 10(11) | [Approved DB-067](docs/decisions/DB-067-review-evidence.md) |
| 2026-12-14 | “Let's implement all seven changes in both noob-harness and MealMind, without interrupting the current Auto Build session. Keep the changes proportionate and avoid adding unnecessary bureaucracy.” | [DM14](modules/document-maintenance/SPEC.md#proportionate-verification) | Material section 10(11), approved. | [Proportionate verification (DB-066)](docs/decisions/DB-066-proportionate-verification.md) |
| 2026-12-13 | "Make the change in noob-harness and mealmind" | Link the full brief and keep approval questions concise in both copies. | Material under section 10(11) | [Concise approvals DB-063](docs/decisions/DB-063-concise-approvals.md) approved |
| 2026-12-13 | “The new project-health-report skill could then just be called health check.” “Then implement the navigation compliance checks in both and retrospectively fix the issues in MealMind.” | Separate project review and maintenance, check indexes and preserve other reminder rules. | Material under section 10(11) | [Health and navigation DB-062](docs/decisions/DB-062-health-navigation.md) approved |
| 2026-12-12 | “Please make the amendments to noob-harness and MealMind” | Keep worker cards internal during routine progression. | Material under section 10(11) | [Internal routing DB-061](docs/decisions/DB-061-internal-routing.md) approved |
| 2026-12-12 | “we need to propose a harness amendment so the consequences of a decision are better explained to the user - see the latest decision here. I wasn't sure if i was deciding something small for a test or a long term architecture decision. It doesn't need to be overly verbose, just clear.” “Please create a decision brief” | Explain immediate permission, intended duration and practical consequences in the question. | Material under section 10(11). | [Decision DB-060](docs/decisions/DB-060-decision-consequences.md) approved A |
| 2026-12-12 | “we need another harness amendment to ensure that switching to a new step within a milestone is much more clearly explained to the user before it happens. I was really confused by the unclear context switch between that login testing phase and data design planning” | Clarified to cover transitions between planning topics. | Material under section 10(11). | [Decision DB-059](docs/decisions/DB-059-planning-transitions.md) approved A |
| 2026-12-12 | “Can you replace all model references to GPT 6 Astra with GPT 6.3 Astra? Reasoning levels can stay the same. Apply to noob-harness and MealMind” | Exact current Astra model-pin replacement in both copies; historical evidence preserved; reasoning unchanged. | Material: section 10(11), explicitly requested. | [DB-057](docs/decisions/DB-057-astra-model-pin.md) |
| 2026-12-12 | “Can you update both noob-harness and MealMind to use 6.3 Astra (low) for build activities, keeping 6.1 Sol (medium) for the Auto Build parent and leaving all other model and reasoning recommendations unchanged?” | Ordinary build routing and parent guidance in both copies. | Material section 10(11), explicitly approved. | [DB-058](docs/decisions/DB-058-build-routing.md) |
| 2026-12-12 | “Please apply that targeted correction in noob-harness and MealMind, and check that pending approvals don’t become permanent run exclusions while genuine owner-imposed limits remain binding.” | Implemented pending-permission correction; [regression evidence](modules/auto-build-progression/GATE_REGRESSION.md). | Material: section 10(11), explicitly approved. | [DB-056](docs/decisions/DB-056-auto-build-pending-permission.md) |
| 2026-12-11 | “Please prepare a decision brief to make Auto Build continue through permitted activities in the current approved milestone, including plan-project, while preserving genuine approval gates.” | Approved and implemented in source and selectively in MealMind; [report](modules/auto-build-progression/REPORT.md). | Material: section 10(11). | [DB-055](docs/decisions/DB-055-auto-build-progression.md); [proposal](modules/auto-build-progression/PROPOSAL.md) |
| 2026-12-11 | “Can you prepare a decision brief for that targeted clarification, so proportionality reviews also reassess inherited prerequisites rather than just test volume and tooling?” | Initial preparation request; subsequently approved for both repositories and implemented. [Completion evidence](modules/proportionate-verification/REPORT_DB054.md). | Material: section 10(11). | [Inherited prerequisites decision DB-054](docs/decisions/DB-054-inherited-prerequisites.md); [assessment](modules/proportionate-verification/INHERITED_PREREQUISITES.md) |
| 2026-12-10 | “Can you prepare a decision brief for the following harness change discussed here?” “Or do you have any comments to amend what's been suggested?” | Maintained navigation within one module plan; preparation only, no implementation or MealMind installation authorised. | Material: section 10(11). | [Plan navigation change request DB-048](docs/decisions/DB-048-plan-navigation.md); [assessment](modules/plan-navigation/STATE.md) |
| 2026-12-10 | “I want the stopping threshold to be 75% of the current context window, rather than a hard-coded figure, but I want to have the 75% as an editable variable in a relevant file.” Also requested a routing-card-style stop explanation and fresh-chat restart instructions. | Parent-only percentage gate before Auto Build worker dispatch, editable configuration and termination card. Accepted subject to pre-implementation checks with a lower temporary threshold; no active rule yet. | Material: operating-rule change, section 10(11). | [DB-047 — conditional acceptance](docs/decisions/DB-047-auto-build-context-stop.md); [evidence](modules/auto-build-context-stop/STATE.md) |
| 2026-12-10 | “Apply the changes to noob-harness and MealMind” | Approves navigation amendment and selective MealMind installation; preserve active work and existing project rules. | Material: section 10(11). | [DB-048](docs/decisions/DB-048-plan-navigation.md) |
| 2026-12-10 | “Let proceed with approving all changes. Please implement when appropriate, perform a standard backups etc. as usual” | Fixed document treatments, MealMind harness-narrative cleanup and standard reviewed backup/recovery; retain activity timing and existing privacy boundaries. | Material: section10(11). | [DB-049](docs/decisions/DB-049-document-maintenance.md) |
| 2026-12-11 | “Approve DB-051” | Explicit routine harness-only application logging exception, current installation snapshot and normal product/source-development safeguards. | Material: section10(11). | [DB-051](docs/decisions/DB-051-harness-only-records.md) |
| 2026-12-14 | [Owner request for the same improvements and GitHub backup](docs/decisions/DB-075-delivery-and-records.md#10-owner-instruction) | [Reliable resumption, linked history, checks and clean starter](modules/document-maintenance/STATE.md#delivery-and-records) | Material, sections 10(4) and 10(11) | [Approved DB-075](docs/decisions/DB-075-delivery-and-records.md) |
