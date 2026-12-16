---
name: fix-bug
description: Fix something that is broken or does not behave as agreed. Triages severity, reproduces the problem and captures it in a failing test first, then fixes it using build-next.
---

# Fix Bug

The rules in `AGENTS.md` apply throughout. This is an **entry-point skill**: it does the steps that are
specific to a bug, then hands over to `build-next`, which holds the build procedure. The defect
procedure itself is in `AGENTS.md` section 13.

## When to use

Something does not work: an error or crash, a wrong result, a failing test, or behaviour that does not
match what was agreed. Also use it when a maintenance check-up or integration test finds a defect.

## Which skill is this?

| If what you want is… | Use |
|---|---|
| Something is broken, or does not behave as we agreed | **`fix-bug`** (this skill) |
| To change something that works as agreed so it works differently | `change-feature` |
| A new capability the application does not have | `add-feature` |
| To build the next milestone already in the roadmap | `build-next` |

If you are not sure, describe what you saw. The agent will compare it with what was agreed and say
which skill applies.

## Procedure

### 1. Get the report

You need three things: what you did, what you expected, and what actually happened (the exact message,
or a description of what you saw). Ask **one** focused question at a time if any is missing. If a message or
screenshot might contain personal data or a secret, ask the user to hide that part. Never ask them to paste a
secret.

### 2. Triage (do not change application code yet)

- **Bug or amendment?** Compare with `REQUIREMENTS.md` and the module `SPEC.md`. If the application does
  what was agreed and the user wants something different, say so and switch to `change-feature`.
- **Severity,** using the [shared defect-severity scale](../../../harness/13-debugging.md#defect-severity)
  (critical, high, medium, low), with any project-specific examples in `TESTING_STRATEGY.md`.
  - **Critical** (data loss, major security exposure, core application unusable): tell the user in plain
    English **before** fixing anything. If it involves an exposed secret or personal data, follow
    `AGENTS.md` section 15.
- **Where does it live?** Identify the module, and log the defect in that module's `STATE.md` defects table.
- Read its existing attempt and escalation history before starting. Returning from another chat,
  model, reasoning level or calling skill is continuation of the same defect, not a new attempt budget.

State which skill you are using and why, in one line.

### 3. Hand over to `build-next`

Prepare the internal handoff in `templates/IMPLEMENTATION_PLAN.md` under `AGENTS.md` section 4.
Include the originating request, criterion links, boundaries, approval evidence, tests, current live
version, recovery approach and return destination (preserve any caller such as `go-live`). Continue
with `build-next` from its request check, with the request type set to **Bug fix**, applying the
requirements below.

## What is different for a bug fix

1. **Reproduce first.** Reproduce the problem and capture the exact error before changing any code
   (`AGENTS.md` section 13, steps 1–3).
2. **Failing test first.** Where practical, write an automated test that fails because of the bug, and
   watch it fail. If automation is not practical, write numbered manual steps that show the problem.
3. **Smallest safe fix.** Fix the reported problem only. Do not tidy up or refactor nearby code. Anything else
   you notice is logged as a separate defect and mentioned to the user.
4. **Prove it.** Run the failing test again and see it pass, then run relevant regression tests. The new
   test stays in the suite permanently, so the bug cannot quietly return.
5. **Repairing existing data.** If the bug has damaged data that is already stored, repairing it is a
   destructive or hard-to-reverse action. Check that a backup exists, and prepare a brief (`AGENTS.md`
   section 10, item 5) before touching it.
6. **If the fix needs a gated change** (a breaking contract change, a non-routine dependency or changed
   data ownership), apply [who decides](../../../harness/10-autonomy.md#who-decides) and obtain
   missing approval before proceeding. Restoring agreed behaviour is distinct from changing it.
7. **Stuck?** After two materially different failed attempts, stop the modification loop and use
   `AGENTS.md` section 13's Blocked brief and bounded diagnostic escalation. Preserve cumulative
   attempts and do not restart speculative retries.
8. **Record.** Update the defect entry (cause, fix, evidence) in the module `STATE.md`.

## Reporting

The Module Report is short for a bug fix. "How you can check this yourself" should repeat the steps that
used to go wrong and say what you should now see. Say plainly what the cause was, and whether the same
fault could occur elsewhere.

## Completion criteria

The bug is fixed only when the failing test (or manual steps) now pass, relevant regression tests pass,
the defect is recorded as resolved with evidence, and the owner has the report.

For a released or operationally used application, implementation completion is not release completion. The report must
state local versus live availability and route the update through `go-live` for regression checks
and a new explicitly approved Release brief. Return to any calling skill before that release step.

