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
