# Decision Brief — [short title]

> Apply [descriptive identifier guidance](../harness/17-communication.md#descriptive-names-and-identifiers-in-summaries): names and types on first use in each standalone summary. Adjust this link for the saved record location.

> The single approval interface. **Sections 1–8 must fit on about one page**, in plain English. Put
> technical detail in linked annexes; do not duplicate it. Split only genuinely separable decisions
> if the owner-facing explanation still cannot fit; do not split one outcome into approval-sized tasks.
> Apply the [brief necessity test](../harness/03-approvals.md#before-creating-a-brief) before creating this file.
>
> A platform-only confirmation of an already-approved routine backup uses section 3's narrow
> confirmation procedure and existing task evidence, not this template. Missing permission or another
> unmet approval checkpoint still uses the ordinary brief procedure.
>
> Choice mode compares viable approaches. Permission-request mode needs no artificial Option B.
>
> *Blocked brief:* Section 1 = what is stuck and what you were trying to do. Section 4 options normally
> come from: try a different approach (say which) / get an independent second opinion / set this aside
> and continue with other work / reduce or change the scope. Link the technical evidence as an annex.
> For repeated debugging failures, classify the blocker and follow `AGENTS.md` section 13: recommend
> a fresh diagnostic context when it can help, and specify a
> bounded diagnostic pass. The user selects settings; changes never reset attempts.
> For a Release brief, summarise the optional independent whole-release review choice/outcome and
> point to the lead module STATE. An accepted review is a release checkpoint; declining it waives no
> required tests, build review, owner acceptance, defect thresholds or deployment approval.

- **Decision ID:** [DB-###]
- **Brief type:** Decision / Blocked / Change request / Release
- **Presentation:** Choice / Permission request
- **Date:** [YYYY-MM-DD]
- **Status:** Awaiting approval / Approved / Rejected / Request changes / Superseded
- **Related milestone/module:** [ID/name]

## 1. What changes for you?

**Impact on your experience** — [What would someone see or do differently? Who, when
and how much? If there is no direct app impact, say so and name the actual consequence.
Flag uncertainty.]

[Give a realistic example. Label illustrative wording. State the decision, exact trigger,
what is permitted now and how long the choice applies, including any uncertainty.]

## 2. Why this is needed now

[The problem; the new authority needed; existing approval reviewed and why it does not cover this action.]

## 3. Recommendation

[Lead with the recommended action and its main drawback in the example.
For [visual decisions](../harness/03-approvals.md#visual-decisions), link the agreed reference
and a labelled comparison or interactive preview here. Describe the changed step in words,
including what remains untested. Pin scope-defining artifacts in section 9.]

**Why this is the best fit:** [Practical reasoning tied to the user's requirements.]

## 4. Alternatives or consequence of declining

[Choice: use the same example for every viable option. Compare side by side when useful.

| Option | What happens in the example | Trade-offs, effort and cost |
|---|---|---|
| [Recommended approach] | [What you see or can do] | [Benefit and downside] |
| [Alternative] | [What differs] | [Benefit and downside] |

Use option labels only when useful; recommend one. Include deferral only for a concrete benefit,
dependency or revisit condition. Never invent an inferior alternative to fill this section.]

[Permission request: show what approval, requesting changes and declining mean in practice. Explain when relevant why no competing
approach is proposed. A single proposed action is sufficient. Remove the unused guidance.]

## 5. What it means for you

- **Delivery and your involvement:** [Use the elapsed-time rule in section 8. State the basis or unknown, separate waits, owner time and interruptions. No inferred human hours.]
- **Your ongoing responsibilities:**
- **Costs to run and maintain** (within your limits in `PROJECT_RULES.md`?):
- **Privacy and security:**
- **Accounts you will own:**

## 6. Risks and reversibility

- **What could go wrong, and the mitigation:**
- **How hard it is to change later:**
- **If this recommendation turns out to be wrong:** [What happens, and how we would recover.]

## 7. How you'll know it worked

[Observable things you can see or try. Avoid technical terms.]

## 8. What your approval authorises

**Will do after approval:** [Complete bounded outcome, acceptance checks and necessary preparation;
link engineering detail. Include explicit limits, conditions and recovery obligations.]
**Not covered by this approval:** [What remains outside it. For attended trials, distinguish permitted corrections and bounded rechecks from pause, compulsory cleanup and fresh permission. Pin exact limits below.]

## 9. Technical annex (for the engineering record)

- [Link each material scope annex with its reviewed path and Git revision or SHA-256. Check scope and amendments under section 3.]
- [Evidence for a Blocked brief: exact errors, attempts, hypotheses.]

## 10. Your response

[Link the brief, then ask one short question with concise response labels under
[decision consequences](../harness/17-communication.md#decision-consequences).
Keep the immediate permission clear. Mark the recommendation. Leave the comparison
in the document. Adjust links for the saved location and remove author instructions.]

**User response history (dated; wording preserved except labelled redactions under AGENTS.md section 3):**
[Leave blank until the user responds.]

**Redactions:** [Category withheld, or None. Never retain raw secrets or unnecessary sensitive data.
Tell the owner without repeating values. If approval becomes unclear, request a clean confirmation.]

**Agent's understanding (one sentence: what was approved, and what it does not cover):**

**Recorded:** [Date, outcome and conditions. Archive approved/rejected briefs as
`docs/decisions/DB-###-short-title.md`. A request for changes remains pending: retain the history,
revise the proposal and obtain approval before acting. Never treat a revision as approval.]
