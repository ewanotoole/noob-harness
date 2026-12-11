---
name: change-feature
description: Change how an existing feature behaves, looks or what it covers, including removing or reducing it. Handles the change-request steps (what exists today, impact, approval where needed, recording), then builds the change using build-next.
---

# Change Feature

The rules in `AGENTS.md` apply throughout. This is an **entry-point skill**: it does the steps that are
specific to changing something that already exists, then hands over to `build-next`, which holds
the build procedure.

## When to use

You want something that already works as agreed to work differently, look different, or do more or less.

At a substantial new work boundary, apply `AGENTS.md` section 4's fresh-chat guidance. The agent handles any agreed handover; the user selects settings. Carry existing defect or
diagnostic history forward if the request is reclassified or comes from another skill.

## Which skill is this?

| If what you want is… | Use |
|---|---|
| To change how something that already exists behaves, looks or what it covers | **`change-feature`** (this skill) |
| A new capability the application does not have | `add-feature` |
| Something is broken, or does not behave as we agreed | `fix-bug` |
| To build the next milestone already in the roadmap | `build-next` |

**The test for bug versus amendment:** if the application is not doing what we *agreed*, it is a bug
(`fix-bug`). If it is doing exactly what we agreed but you now want something different, it is an
amendment (this skill). If you are not sure, the agent will show you the agreed wording and say which it
thinks it is.

## Procedure

### 1. Establish what exists today

Find the requirement IDs, acceptance criteria, module `SPEC.md`, tests and contracts that describe the
current behaviour. Describe the current behaviour to the user in plain English and confirm that this is
what they want changed.

### 2. Bug or amendment?

Compare the current behaviour with the approved requirements.

- It contradicts the requirements: it is a bug. Tell the user and switch to `fix-bug`.
- It matches the requirements and the user wants it different: continue.

State which skill you are using and why, in one line.

### 3. Restate and log

Restate the desired new behaviour in plain English, with what will stay the same. Ask at most one focused
question if something could materially change the outcome. Log the request in the `ROADMAP.md`
scope-change table, quoting the user's words with the redactions required by `AGENTS.md` section 3.

For a routine harness-only application update, use the
[installation-record exception](../../../harness/05-records.md#harness-installation-records-in-application-projects)
for logging and affected-record updates: required approval/verification and the current installation
snapshot replace a product ROADMAP history entry. Do not invent product requirements/modules for
source-harness work. Actual product changes and source-harness development retain normal records.

### 4. Assess impact

Follow `AGENTS.md` section 7. In particular check:

- Other features that rely on the current behaviour.
- Data already stored: does it need converting? A destructive data migration needs approval.
- Contracts and other modules that consume this behaviour.
- Tests and documents that encode the old behaviour.
- Whether the change **removes or reduces** existing functionality (approval list, item 9).
- Effort and cost against the limits in `PROJECT_RULES.md`, and how easily it could be undone.

### 5. Classify and, if needed, get approval

First apply the [brief necessity test](../../../harness/03-approvals.md#before-creating-a-brief).
Record and apply explicit approval of an already-reviewed change without requesting it again.

- **Contained change:** one module, nothing on the approval list in `AGENTS.md` section 10. Tell the user
  the effect on effort and cost in a sentence or two, and continue.
- **Material change:** anything on the approval list, more than one module, a data-model or contract
  change, or a material reordering of the roadmap. Prepare a *Change request* brief and wait. Record and
  archive it as described in `AGENTS.md` section 3.

### 6. Record before building

- `REQUIREMENTS.md`: change the affected requirements and acceptance criteria in place, and note in the
  "Added/changed" column what changed, when, and the change-request or brief reference.
- `ROADMAP.md` and the module `SPEC.md` (including its change history and "How the owner can check this
  by hand").
- Contracts and `TESTING_STRATEGY.md` where affected.

Never implement first and document afterwards.

### 7. Hand over to `build-next`

Prepare the internal handoff in `templates/IMPLEMENTATION_PLAN.md` under `AGENTS.md` section 4.
Include the originating request, criterion links, boundaries, approval evidence, tests, current live
version, recovery approach and return destination (preserve any caller such as `go-live`). Continue
with `build-next` from its request check, with the request type set to **Changed feature**.

## What is different for an amended feature

- **Tests that encode the old behaviour** may be changed only because the approved requirement changed.
  List each such test in the module `STATE.md` and the Module Report, with the reason. This is different
  from weakening a test to get a pass, which is never allowed (`AGENTS.md` section 13).
- Keep or add regression tests for everything that should **not** change.
- The Module Report describes before and after in plain English. "How you can check this yourself" covers
  both the changed behaviour and a few related things that should be unaffected.

## Completion criteria

The amendment is complete only when it meets the completion criteria of `build-next`, and the
requirements, roadmap, specifications and tests all describe the new behaviour consistently.

For a released or operationally used application, implementation completion is not release completion. The report must
state local versus live availability and route the update through `go-live` for regression checks
and a new explicitly approved Release brief. Return to any calling skill before that release step.
