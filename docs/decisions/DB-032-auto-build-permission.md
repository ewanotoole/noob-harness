# Decision Brief — Auto Build permission and explicit confirmation

DB-032 · Change request · Approved 3 December 2026 under AGENTS section 10(11).

## 1. Decision required
Apply the reviewed amendment to the reusable and MealMind harnesses: remove the separate adoption
gate, retain fresh-report run approval, correct recursive routing and conflicting chat reminders.
## 2. Why now
Existing rules impose an additional adoption gate. The owner's explicit implementation request below
approves this reviewed bounded change; no duplicate permission question is needed.
## 3. Recommendation
Install Auto Build 1.12 / harness 1.26 selectively, preserving current sidebar-chat execution rules.
## 4. Alternative
Retain the separate adoption step; this retains the friction the owner asked to remove.
## 5. Cost and responsibilities
No new dependency, service or spending permission. Existing agent usage; owner confirms each run and
answers action-level gates. No standing approval for spending, data transfer or deployment is created.
## 6. Risks and reversal
Instruction verification cannot prove live enforcement. Preserve original bytes and Git checkpoints.
If this recommendation turns out to be wrong, stop progression and restore reviewed rules without
discarding task evidence. No live run is activated by this maintenance request.
## 7. Observable success
First use requires no adoption brief; invocation produces a fresh read-only report and then waits
for explicit run confirmation. No activity chat before that reply. Action gates and holds remain.
## 8. Boundaries and supersession
Only adoption, underlying-skill routing and reminders change. Sidebar controls, settings, review,
progress and debugging limits remain. Prior decisions are preserved with narrow pointers; old run
consent is not reused. No product work, service execution, release, history rewrite or data cleanup.
## 9. Engineering scope
[Specification](../../modules/auto-build-permission/SPEC.md),
[plan](../../modules/auto-build-permission/IMPLEMENTATION_PLAN.md),
[evidence](../../modules/auto-build-permission/STATE.md).
## 10. Owner response
Verbatim, 3 December 2026 (no redactions needed):
> Please apply the amendment to the harness, keeping the explicit approval to proceed after the fresh status report. Make the changes to the MealMind harness as well. Check if there's any existing decision briefs for enabling auto-build that would conflict with these updates. Please ensure you do the usual harness consistency and execution checks and any other tidying up and checking of stale information etc.

Interpretation: approves this amendment, selective installation in both harnesses and relevant
checks/reconciliation. It does not invoke Auto Build, approve progression or release a hold.
