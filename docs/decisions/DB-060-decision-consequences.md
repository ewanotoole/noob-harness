# Explain what a decision commits you to

Decision DB-060 · Change request · Choice · Approved A · 12 December 2026

## 1. Decision required

Choose where to apply this lasting rule for ordinary work and Auto Build. Approval authorises updating the selected harness copies under AGENTS.md section 10(11).

> In the decision question itself, say what approval allows now and how far the choice is intended to carry. Is it just for a test, limited to a milestone, or intended for the finished product? If that is undecided, say so.
>
> Explain what each choice means in practice. Flag anything important that would be hard, costly or impossible to undo. Usually two or three short sentences plus the options are enough.

## 2. Why this is needed now

“Planning only” can describe both a disposable experiment and a lasting design. [Planning transitions (decision DB-059)](DB-059-planning-transitions.md) explains why the topic changed. It leaves the significance of the choice implicit.

## 3. Recommendation

**A — Update noob-harness and MealMind.** This fixes the problem where you encountered it and gives future projects the same guidance.

## 4. Alternative

**B — Update noob-harness alone.** This avoids touching an active project. MealMind keeps its current guidance until a separate installation.

## 5. Effort and cost

Both need a small documentation update and scenario checks. A also needs a compatibility check and selective installation. No new charges, services or owner tasks.

## 6. Risks and reversibility

Extra wording could obscure simple choices. Skip routine factual questions and keep the explanation proportionate. **If this recommendation turns out to be wrong**, restore the previous wording through a reviewed Git edit. Earlier decisions retain their original scope.

## 7. How you'll know it worked

You can tell from the question alone whether a choice survives the test and what you could lose. For example, the meal-history choice could read like this.

> This sets the design for the first version and is intended to carry into production. Today you’re approving the plan only. After deleting a recipe, should you be able to recover it from meal history?
>
> - **Keep meal facts only.** You can see what you ate but cannot recover deleted instructions from history.
> - **Keep the full recipe.** You can still recover the instructions from old meals.

## 8. What approval authorises

Update the selected policies, template, examples, version and evidence with local recovery. Preserve existing approvals, pauses and safeguards. No extra confirmations, product changes, Auto Build launch, upload or release.

## 9. Technical annex

Define the rule in [question presentation](../../harness/17-communication.md#question-presentation) and reference it in [brief requirements](../../harness/03-approvals.md#what-a-brief-contains) and [the template](../../templates/DECISION_BRIEF.md). Check test-only, milestone-only, lasting and undecided cases, including delegated questions. Preserve the fixed Auto Build start prompt and backup procedure.

## 10. Your response

Choose A or B, request changes or decline. Declining leaves current guidance in place.

12 December 2026 · Approved

> Approve option A

No redactions. The owner approved updating noob-harness and selectively installing the decision wording in MealMind after compatibility checks, without changing product decisions, run authority, transfer or release permissions.
