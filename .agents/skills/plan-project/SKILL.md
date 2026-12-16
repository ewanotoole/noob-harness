---
name: plan-project
description: Guide discovery, agree requirements, technology, budget and backup through plain-English decisions, verify setup and establish a new project. Preserve existing work when adopting the harness.
---

# Plan Project

Before each new planning topic, apply [planning transitions](../../../harness/17-communication.md#planning-transitions),
including moves between questions with different objectives inside one setup step. [Keep related planning together](../../../harness/OUTCOMES.md#7-justify-a-new-activity) through the decision.

The rules in `AGENTS.md` apply. Discover the owner's needs before choosing a stack. The owner
approves outcomes and meaningful trade-offs; the agent manages technical setup and records.

## 1. Inspect and verify the harness

Apply [milestone recording](../../../harness/MILESTONE_REVIEW.md) to delivery planning. At initialisation create the first baseline in the lead module STATE before counted work, within record-keeping authority. Preserve an existing baseline and reconcile known work first. No read-only setup exercise writes events.

Read `SETUP_CHECK.md` and run its safe checks. Inspect the environment, existing files and Git
state. Confirm the project root and instruction-loading route; prove the nine skill files can be
opened. Run the read-only status exercise and then return here only because setup was requested.
Report Ready / Ready with limitations / Not ready with evidence, not merely a list of visible names.
Do not edit `AGENTS.md` or other rules without the authorisation in section 1 of that file.

For an existing application or partly initialised project, assess and preserve it first. Reuse approved
records and archive IDs; never recreate them from blank templates or reset the roadmap. Use the
change-request procedure for re-scoping an approved project. The three decisions below are topics,
not fixed decision numbers; skip only topics already covered by valid approvals.
For adoption or upgrades, apply [upgrade compatibility](../../../harness/01-authority.md#updating-an-established-projects-harness), including approved backup exceptions and unresolved recovery work. New-project defaults do not authorise migrating an established repository.
Apply [record preservation](../../../harness/05-records.md#preserving-records-during-updates)
before populating any control record, including first setup. Customisation must retain reusable
policy links, applicable gates and existing substantive content; template replacement is not setup.
Establish actual operational use and protect the working installation/data under section 9 before
any write-capable action, including when adopting a local application with no formal release record.

## 2. Establish local record keeping

Before recording the first approval, initialise local Git if absent, after checking the folder is
correct. Confirm the baseline ignore file excludes secrets and local data before staging anything.
Before the first commit, apply [privacy and aligned-history preparation](../../../harness/12-recovery.md#aligned-history-default-for-new-projects), including author metadata and machine-only configuration. Preserve important excluded evidence through an agreed recovery route.
This authorises no remote, account, service, installation or application code. If Git is unavailable
or declined, explain the limitation and agree another local recovery method.

At this stage create only harness records, decision archives and draft planning documents. The
shipped placeholder directories are not evidence that an application has been built. No application
scaffolding, dependency installation or implementation occurs before the technology-and-plan decision.

## 3. Discovery and requirements

Ask concise sequential questions; only follow up where the answer can materially change the design:

- Problem, intended users, outcome and the single most important workflow.
- Must-have, should-have, could-have and excluded features.
- Data entered/stored/exported, roles and access, sensitivity and retention.
- Devices and operating systems; local/hosted, online/offline needs; expected scale and reliability.
- Accessibility, security and regulation flags (personal data, payments, health, children or industry
  obligations). Recommend professional advice where warranted; do not claim legal compliance.
- One-off and monthly cost limits; explain the zero default and usage-based billing risks.
- Account ownership, backup/recovery expectations, exit and likely future needs.

For a user-facing project, check supplied examples and [design references](../../../PROJECT_RULES.md#design-references)
before asking. Record chosen references, constraints and later exceptions in their appropriate
project records. Use [product-design](../product-design/SKILL.md) for design support.

Draft `docs/requirements/REQUIREMENTS.md` from its template, with testable acceptance criteria and
assumptions distinguished from confirmed needs. Recommend Lite or Standard under section 5.

## 4. First decision: requirements and project size

Prepare the next available Decision brief: product outcome, scope, tier, proposed spending limits
and relevant regulation flags. Link technical detail. Obtain approval and archive under section 3;
record approved limits only in `PROJECT_RULES.md`. If changes are requested, revise and keep the
decision pending. No application implementation follows this first decision alone.

For an assessed proposal, keep [one writer](../../../harness/OUTCOMES.md#1-one-accountable-worker) through related challenge and briefing. Before proposing test support, [distinguish the expected observations](../../../harness/13-debugging.md#design-the-decisive-observation-first) and [scope the complete outcome](../../../harness/03-approvals.md#approve-a-coherent-outcome). Before proposing an attended test compare [recoverability](../../../harness/OUTCOMES.md#9-design-attended-tests-for-recovery), [owner involvement](../../../harness/OUTCOMES.md#10-include-owner-effort-in-the-engineering-choice) and [bounded alternatives](../../../harness/OUTCOMES.md#11-define-a-finite-continuation-envelope) using the existing plan. Keep the consent and attendance gates independent.

## 5. Technology and delivery options

Throughout setup, [choose the next outcome](../../../harness/08-modules.md#choose-the-next-outcome) before commissioning an investigation or a helper, even without a build ledger. In the roadmap name the intermediate capabilities or decisions, what depends on each and how each ends. Use short entries under the existing milestone. Include the first owner-checkable result and flag an unnecessarily distant one.

Apply [cumulative effort](../../../harness/08-modules.md#cumulative-effort-for-one-outcome) and [independent work selection](../../../harness/08-modules.md#progress-around-an-unresolved-dependency) before extending a route or treating a missing dependency as a milestone blocker. Name the useful result and the evidence needed to return.

Before moving from discovery/planning into a substantial build, recommend whether a fresh chat would
help and why. Prepare the agreed handover during authorised setup; changing chats is optional and
does not waive setup decisions, M0 readiness or the later M1 owner checkpoint.

Propose the architecture, language/framework, data storage, integrations, hosting and testing that
fit the approved needs. Explain realistic alternatives, recommendation, effort, maintenance, security,
ownership, reversibility and costs with dated sources/assumptions. Make routine low-impact choices
yourself. Surface material choices rather than a list of unexplained developer preferences.

Draft `TECH_STACK.md`, `ROADMAP.md`, `TESTING_STRATEGY.md`, and Standard architecture/ADRs or initial
contracts as needed. Define modules and dependencies. M1 must be the smallest real end-to-end
version of the owner's most important workflow. Sanity-check its size before proposing it: if building it looks
like more than about eight small tasks, or the owner could try nothing until late, propose a thinner M1
(`AGENTS.md` section 8). Later milestones stay provisional until the owner
tries M1 and explicitly confirms direction. The design is approved for M1, then reassessed using
that experience; a material adjustment requires a Change request brief.

## 6. Second decision: technology and delivery plan

Apply the [brief necessity test and presentation modes](../../../harness/03-approvals.md) first.
Scope approval around a complete bounded outcome, including necessary local preparation, connection,
packaging and validation; distinguish these from later gated execution. Do not create successive
approvals for engineering fragments of that outcome. Existing explicit exclusions still apply.

Present the recommended plan as one coherent decision, splitting genuinely independent choices
into separate briefs if necessary. Explain what setup/build actions approval permits, including any
services or costs; do not infer permission for an unmentioned approval trigger. Wait for explicit
approval and archive it. Setup example IDs DB-001/002/003 apply only if those really are the next IDs.

## 7. Establish the approved local project

Populate existing control records in place; do not erase earlier decisions. Create module `SPEC.md`
and `STATE.md` from templates and framework-appropriate source/test structure. In Lite, keep records
short and omit unused architecture/ADRs/contracts under section 5; do not delete existing substantive
records without approval. Extend `.gitignore`, create an example secrets file with names only, and
verify the development environment. Record actual setup/test/build commands in `TESTING_STRATEGY.md`.
New dependencies, installations, services and data handling remain subject to section 10.

Create `OWNER_GUIDE.md` from `templates/OWNER_GUIDE.md`. Describe how the owner will open, stop
and check the application, marking instructions Not yet available until verified. Keep the guide
current through M1. Update the setup check's project evidence and disclose any missing tools.
For Lite, retain only applicable template sections and prepare to observe the existing owner
checkpoints using `LITE_TRIAL.md`. Do not add a separate compulsory trial or claim novice validation.

## 8. Third decision: backup and account ownership

Prepare a brief for a private remote on an account the owner controls, safe access, what will be
pushed, and the application-data backup approach. Offer no remote backup with its explicit risk.
For new projects recommend one reviewed local/remote Git history; resolve the coverage inventory,
loss window, cadence and separate recovery levels in [recovery policy](../../../harness/12-recovery.md).
Explicitly describe any exception and original-history gap. Retain an established project's approved
scheme; changing it requires the concrete migration assessment, not a fresh-template overwrite.
Do not create the account/remote or push before approval. After approval, configure and verify the
agreed backup; record ownership and evidence in `PROJECT_RULES.md`. If it cannot be verified, record
a blocker rather than declaring it backed up. An accepted no-remote risk must be recorded and dated.

## 9. Finish

M0 is complete only when all three decision topics are resolved, the approved records and module
boundaries exist, setup limitations are disclosed, and work is recoverable. No feature implementation
starts before M0 is complete. Update status and handover, checkpoint, then recommend `build-next`
for M1. Give the owner a short explanation of how to ask for work, get status, and answer a brief.
They do not need to learn the engineering file structure.

Within confirmed Auto Build, apply the [milestone progression boundary](../../../ORCHESTRATION_BOLT-ON.md#milestone-progression-boundary).
Before M0 is complete, return Continue for another permitted ready activity or Waiting for human
for an actual question/approval gate. Completing a planning activity alone does not finish the run.
M0 completion ends that milestone's run; the build-next recommendation does not launch M1 automatically.
