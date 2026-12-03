# Decision Brief — Short Auto Build activity entry

- Decision ID: DB-033
- Type: Change request; permission request
- Date: 2026-12-03
- Status: Approved

## 1. Decision required
Shorten each activity launch prompt and centralise repeated worker instructions. Operating-rule
trigger: AGENTS10(11); the owner explicitly approved the reviewed proposal below.

## 2. Why now
The first sidebar launch repeated policy text that can be loaded from the harness. Run identity,
boundary and the named skill still need explicit context; a bare skill name does not identify a run.

## 3. Recommendation
Auto Build1.13 / harness1.27 adds one activity-entry section and a short launch template. The parent
passes run-specific context; the worker loads shared rules. Existing1.12 authority is preserved.

## 4. Alternative
Keep the verbose prompt: valid but repetitive and liable to drift. A skill name alone omits run role.

## 5. Responsibilities and cost
No new service, dependency, account, spending or transfer destination. Existing agent usage applies.
Run records remain in existing module STATE, not a new logging database.

## 6. Risks and reversibility
The worker must load the linked section before work. Explicit run context and missing-context checks
prevent accidental parent activation. If this recommendation turns out to be wrong, stop and restore
reviewed instructions from preserved originals/local Git without discarding project work.

## 7. How you'll know it worked
One short run-specific prompt links the entry procedure and ends in the underlying skill. All worker,
quiet-reporting, settings, holds and completion rules still apply; static checks do not prove live use.

## 8. Authorised scope
Apply to both named harnesses and verify references/behaviour. No activation, relaunch, steering of
the current worker, product work, changed approval gates, history rewrite or broader backup authority.

## 9. Engineering annex
[Specification and plan](../../modules/auto-build-entry/SPEC.md); [evidence](../../modules/auto-build-entry/STATE.md).

## 10. Owner response
2026-12-03, verbatim (no redactions):

> Yes, please shorten the launch prompt as you suggested and move the repeated instructions into an Auto Build activity-entry section. Apply this to both MealMind and the bare harness.
>
> What is the source/purpose of the AB-20261203-M0-01 reference? Are these being logged somewhere?

Interpretation: approves the reviewed short-prompt/central-entry amendment in both harnesses and asks
for an explanation of existing run logging; it does not authorise messaging an active chat.
