# Explain transitions between planning steps

Decision DB-059 · Change request · Choice · Approved A · 12 December 2026

**Last decision recorded:** [DB-058 — Build routing](DB-058-build-routing.md), explicitly requested for both repositories.

## 1. Decision required

Approve this reusable communication rule under AGENTS.md section 10(11).

> **Before starting a new planning step or presenting its first question, explain the transition in plain language.** Do this even if the milestone, numbered stage or agent stays the same. Cover three points in a short update.
>
> - **Where we are.** Name the milestone and its goal. Show where the previous and next steps fit in the plan.
> - **What we’re leaving.** Say what was settled, what remains open and when we’ll return to it.
> - **Where we’re going and why now.** Name the next planning question, explain how it follows from the previous work or why it can proceed independently, and say what it will produce and what you’ll need from the owner.
>
> Apply this when the planning objective changes, including when moving from testing or investigation into planning. Skip routine work on the same question. The explanation requires no reply. Existing approvals and pauses still apply.

## 2. Why now

Current rules allow planning to progress within a milestone without first explaining the connection between topics. Progression decisions DB-055 and DB-056 leave that gap open.

## 3. Recommendation

Use the same rule in every project, in ordinary planning and Auto Build. Put the explanation alongside the previous outcome whenever possible, before work changes direction.

## 4. Options

**A (recommended)** updates noob-harness and selectively installs the rule in MealMind after compatibility checks. **B** updates noob-harness alone, leaving MealMind unchanged until a later installation.

## 5. Effort and cost

One focused documentation update and scenario review, with an additional installation check for A. No new service, charge, data transfer or routine confirmation. Existing usage limits apply.

## 6. Risks and reversibility

Avoid noise by combining the explanation with the previous result where possible. Skip routine work inside a step. **If this recommendation turns out to be wrong**, restore the prior wording from local Git through a reviewed edit.

## 7. How you'll know it worked

Before the next step begins you can tell where you are, what finished or remains open, why the next step can proceed, what it will produce and when you need to act.

## 8. Authority

Update the selected rules, examples, version and evidence, check consistency and preserve local checkpoints. Existing gates, holds and run limits remain. No run, product decision, provider work, upload or release.

## 9. Technical annex

[Timing, responsibilities and checks](../../modules/auto-build-progression/STEP_TRANSITIONS.md)

## 10. Response

12 December 2026 · Request changes to the original all-step proposal

> To clarify, I want a generic harness rule to better communicate transition between planning steps. What you've written here isn't clear on what's being suggested

No redactions. The owner requested a clear generic planning rule. No implementation or installation was approved. Revised wording above awaits a decision.

12 December 2026 · Approved revised rule

> A — Approve for noob-harness and selectively install in MealMind after compatibility checks

No redactions. The owner authorised the generic planning transition rule in both copies subject to compatibility checks, with no change to product decisions, run authority or transfer restrictions.
