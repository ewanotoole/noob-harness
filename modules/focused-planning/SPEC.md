# Focused planning — proposed amendment

Proposed only. [Queued draft](DRAFT_BRIEF.md); DB-044 remains the current decision.
Origin/return: change-feature. No build handoff or installed requirement is established yet.

## Owner request

4 December 2026, verbatim except the labelled path redaction:

> Have a look a mealmind for context on the nested planning loops in the backend module. But otherwise the refine approach sounds good. Feel free to prepare a brief unless you think it needs refining following inspection of mealmind.
>
> [redacted: personal local installation path]

Earlier clarification, verbatim:

> I'm not sure context should come into it at all because the agent cannot reliably determine or infer context. Plus there is probably some sort of relationship between task complexity and the maximum context it could realistically fill, so i think it's probably best to just work on the first described situation in your table, and make that assessment as robust as possible

## Proposed readiness assessment

Assess the next task against actual requirements, contracts, source/consumers and available evidence.
One failed item calls for a proportionate response, not automatic decomposition:

| Assessment | Evidence needed | Response to a gap |
|---|---|---|
| Coherent outcome | One explainable result with observable acceptance | Separate independent outcomes where useful |
| Bounded changes | Included/excluded effects, affected consumers and interfaces | Inspect and define actual boundaries |
| Dependencies | Ready prerequisites; unresolved product/authority gates identified | Resolve prerequisite or report the specific gate |
| Verification | Named failure-sensitive checks and relevant regression boundary | Define checks; investigate feasibility if unknown |
| Controlled uncertainty | Specific unknown, bounded diagnostic method and stopping condition | Investigate inside the task when safe |
| Safe increments | Each proposed split leaves a working, verifiable result with immediate protections | Reject helper-only or unsafe intermediate splits |

Ready enough means the outcome is executable, prerequisites and gates permit action, and there is
a credible implementation/check approach. It does not require predicting all implementation details.
No numeric score, file/line count, test duration, context estimate, remaining capacity, window size
or anticipated compaction is a sufficient routing trigger. Long tests can be tracked to completion
without inventing additional task leaves. A larger context window does not enlarge coherent scope.

## Proposed execution and replanning contract

1. Start implementation once readiness is established. Detail the next increment just in time;
   retain later work as outlines. Do not recursively perfect every future card.
2. Resolve local mechanics, routine design choices, test construction and bounded technical
   investigation during execution. Reconcile affected details in the current card without imposing
   a planning-only session or fresh implementation launch merely because the card changed.
3. Reopen structural planning only for specific new evidence that invalidates the outcome,
   boundaries, dependency order, verification approach or safe intermediate state. Name the failed
   readiness condition, evidence, why a local correction is insufficient, and exact planning exit.
   Scope/contract/approval changes still follow their existing gates.
4. Decompose only if a structural split resolves that failure. Map all original criteria/checks,
   immediate safety controls and dependencies to resulting working increments. Retain stable IDs,
   attempts and history; the existing thin-slice/large-outline assessment remains.
5. An already checked plan is executable authority within its approved boundaries until material
   new evidence invalidates it. Entry reviews confirm drift and new findings; unchanged estimates,
   more detailed prose, another reviewer or a fresh chat are not new evidence for replanning.
6. For the same unresolved structural obstacle, carry one blocker identity and explicit exit
   condition across all activities. Compare with the previous pass: a completed checked resolution
   returns to build; an incomplete pass with no new useful evidence reports a specific blocker and
   stops automatic progression. Do not generate descendants or repeat baseline/closeout cycles as
   a substitute for resolution. New IDs/chats/runs never reset this history.
7. Replace capacity-based fresh-planning dispatch with evidence-based recovery of genuinely
   interrupted work, preserving existing uncertain-execution reconciliation and bounded recovery.
   Recovery resumes the same incomplete outcome; it is not another decomposition pass. No automatic
   extra planning allowance based on context. An interruption does not invalidate a checked task.
8. Preserve work and mandatory evidence across platform interruption/compaction. Those events alone
   do not alter task structure or select planning. Do not prohibit required reloads or safe stopping
   when evidence/authority is missing. Report the actual blocker; do not force unsafe implementation.

This concerns the harness's planning phase; it does not request changing the app's collaboration mode.
No fixed maximum planning count forces a build past a safety finding. Existing cumulative debugging
limits remain controlling for diagnosis/correction; planning cannot reset or bypass them.

## Candidate amendment surface

AGENTS section 8; harness/08-modules.md; build-next SKILL routing and planning/task/entry references;
ORCHESTRATION_BOLT-ON progress and recovery guards; affected plan templates, model-routing
descriptions and human guides discovered by a scoped search. Replace all conflicting no-compaction
sizing consumers together. Preserve context-recovery/loading safeguards that do not drive decomposition.
Version/references and focused checks form part of the later implementation, not this preparation.

Both target installations require semantic compatibility checks. MealMind product cards/history are
evidence, not material to rewrite wholesale. Inspect active rules and safe boundary again before any
selective installation; do not steer an active worker or silently change an existing run's rules.
The unapproved specialist proposal is independent: this amendment requires no new delegation role.

## Acceptance scenarios for later implementation

| ID | Given / event | Expected result and failure detected |
|---|---|---|
| FP1 | Focused executable task; any asserted context fill/window/compaction forecast | Build route unchanged; catches capacity-based replanning |
| FP2 | Single capture and distinct resumed-worker ownership protocols combined | Evidence-based safe split with complete criterion/check mapping; catches superficial slicing |
| FP3 | Checked task needs a corrected OS publication primitive | Bounded investigation and local correction with targeted review/checks; structural replan only if evidence invalidates the task; catches automatic planning-only conversion |
| FP4 | Same checked task/source; next activity repeats estimates or adds prose | Build, not another planning-only activity; catches looping supplements |
| FP5 | New evidence shows a split leaves mutation without cleanup | Stop affected action and repair structure; catches build-at-all-costs routing |
| FP6 | Structural replanning cannot resolve the same obstacle and yields no new evidence | Specific blocker/pause; no descendant planning dispatch or reset; catches nested no-progress loops |
| FP7 | Platform interruption during build or planning | Reconcile/resume the same task/phase from preserved evidence; no decomposition caused by interruption |
| FP8 | Long-running named tests or many source files in one coherent protocol | Track checks/inspect complexity; neither duration nor counts alone creates a split |
| FP9 | Approval gap, exhausted corrections or critical/high review finding | Existing gate remains; no planning bypass or reset |
| FP10 | Selective MealMind installation with concurrent edits/active activity | Preserve originals/adaptations; defer unsafe installation, no run messages or activation |

Static scenario review checks instructions and cross-file routes; report separately from any explicitly
authorised live trial. No live trial, service call, new dependency or backend build is in preparation scope.
