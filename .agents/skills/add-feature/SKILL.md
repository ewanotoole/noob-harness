---
name: add-feature
description: Add a new capability that is not in the approved requirements. Handles the change-request steps (impact, approval where needed, recording), then builds it using build-next.
---

# Add Feature

The rules in `AGENTS.md` apply throughout. This is an **entry-point skill**: it does the steps that are
specific to a new feature, then hands over to `build-next`, which holds the build procedure.

## When to use

You want the application to do something it does not do now, and that is not in the agreed plan.

## Which skill is this?

| If what you want is… | Use |
|---|---|
| A new capability the application does not have | **`add-feature`** (this skill) |
| To change how something that already exists behaves, looks or what it covers | `change-feature` |
| Something is broken, or does not behave as we agreed | `fix-bug` |
| To build the next milestone already in the roadmap | `build-next` |

If you are not sure, describe what you want in plain English. The agent will recommend a skill and say why.

At a substantial new work boundary, apply `AGENTS.md` section 4's fresh-chat guidance. The agent handles any agreed handover; the user selects settings. Carry existing defect or
diagnostic history forward if the request is reclassified or comes from another skill.

## Procedure

### 1. Check that it is genuinely new

Search `docs/requirements/REQUIREMENTS.md` and `ROADMAP.md`.

- Already approved or already planned: tell the user, and switch to `build-next` (planned work).
- Really a change to something that exists: switch to `change-feature`.
- Really a fault in something that exists: switch to `fix-bug`.

State which skill you are using and why, in one line, before continuing.

### 2. Restate and log

Restate the request in plain English. Ask at most one focused question if something could materially
change the outcome. Write down what "done" looks like in the user's terms and what the feature will
**not** include. Log the request in the `ROADMAP.md` scope-change table, quoting the user's words
with the redactions required by `AGENTS.md` section 3.

For a routine harness-only application update, use the
[installation-record exception](../../../harness/05-records.md#harness-installation-records-in-application-projects)
for logging and affected-record updates: required approval/verification and the current installation
snapshot replace a product ROADMAP history entry. Do not invent product requirements/modules for
source-harness work. Actual product changes and source-harness development retain normal records.

### 3. Assess impact

Follow `AGENTS.md` section 7. Identify: affected modules, data model, contracts, integrations,
security and privacy implications, tests, effort and cost (against the limits in `PROJECT_RULES.md`),
risk to existing behaviour, and where it fits in the roadmap (a new milestone or an addition to a module).

If the feature is larger than one milestone, recommend splitting it. If the thinnest working slice (M1)
has not yet been tried by the owner, recommend waiting for that checkpoint unless the feature is essential.

### 4. Classify and, if needed, get approval

- **Contained change:** one module, nothing on the approval list in `AGENTS.md` section 10. Tell the user
  the effect on effort and cost in a sentence or two, and continue.
- **Material change:** anything on the approval list, more than one module, a data-model or contract
  change, or a material reordering of the roadmap. Prepare a *Change request* brief and wait. Record and
  archive it as described in `AGENTS.md` section 3.

### 5. Record before building

- `REQUIREMENTS.md`: new requirement IDs with priority, acceptance criteria and the date and change-request
  or brief reference.
- `ROADMAP.md`: the milestone or added acceptance criteria.
- Module `SPEC.md`: updated, or created together with `STATE.md` from the templates if it is a new module.
  Include "How the owner can check this by hand".
- Contracts and `TESTING_STRATEGY.md` where affected.

Never implement first and document afterwards.

### 6. Hand over to `build-next`

Prepare the internal handoff in `templates/IMPLEMENTATION_PLAN.md` under `AGENTS.md` section 4.
Include the originating request, criterion links, boundaries, approval evidence, tests, current live
version, recovery approach and return destination (preserve any caller such as `go-live`). Continue
with `build-next` from its request check, with the request type set to **New feature**.

## What is different for a new feature

- The Module Report states plainly what is new, how to try it, and confirms that existing features still work
  (regression results).
- New acceptance criteria are tested before the feature is called complete.

## Completion criteria

The feature is complete only when it meets the completion criteria of `build-next`, and the
requirements, roadmap and specifications record it.

For a released or operationally used application, implementation completion is not release completion. The report must
state local versus live availability and route the update through `go-live` for regression checks
and a new explicitly approved Release brief. Return to any calling skill before that release step.
