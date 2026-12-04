# Decision DB-041 — Read-only harness review skill

Change request · Approved by explicit creation request · 4 December 2026

## Decision and authority
Section 10(11) applies to adding a harness skill. The owner explicitly requests the read-only checking capability demonstrated in this chat: “Can you please write a new harness skill to perform these checks?” This authorises creating that bounded capability here. No second approval is requested for the same outcome.

## Outcome and recommendation
Add auxiliary check-harness: review policy consistency, links, routes, workflow logic, version/evidence ownership and fitness for specified use; optionally compare a named installation against a reference, respecting project-specific approvals. Report findings without modifying files. Retain all nine lifecycle entry points. Update setup inventory and invocation guides to make it discoverable.

## Alternatives, costs and responsibilities
Manual review remains available but does not retain this repeatable procedure. A separate lifecycle entry point is unnecessary. No dependency, service, cost-bearing action or remote transfer; ordinary agent usage applies. The owner requests reviews and separately authorises repairs.

## Risks and reversibility
A link scan can miss semantic contradictions and static checks cannot prove live compliance. Require semantic review, explicit coverage/gaps and moving-snapshot handling. If this recommendation turns out to be wrong, selectively restore the affected guides and remove only this new skill under appropriate approval, preserving concurrent work. Actual originals are preserved locally before edits.

## Observable success
The skill validates, routes real harness reviews correctly and keeps reviewed trees untouched. Scenario review covers approved adaptations, archived links, rolling evidence, concurrent change and inaccessible comparison roots. Guides list thirteen skills: nine lifecycle and four auxiliary.

## Boundaries and interpretation
The request approves skill creation and scoped local documentation/checkpoint work in noob-harness only. No MealMind installation, automatic review, application tests, live orchestration, secret inspection, dependency, upload, release, archive rewrite or changed product permission. Existing concurrent question/recovery and reporting work remains untouched.

## Owner response
Verbatim: “Can you please write a new harness skill to perform these checks?”
Redactions: none. Interpretation: create the described read-only harness-review skill, based on the prior checks; no additional operating authority.

## Engineering evidence
[Specification](../../modules/harness-review-skill/SPEC.md) · [Results](../../modules/harness-review-skill/STATE.md)
