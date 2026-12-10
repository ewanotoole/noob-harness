# Plan navigation — approved requirements and design

Approved 10 December 2026 under [DB-048](../../docs/decisions/DB-048-plan-navigation.md). Added for source and selective MealMind adoption; no product baseline changes.

| Criterion | Required outcome | Verification |
|---|---|---|
| PN1 | Ledger plans have compact pointers to active scope, ledger, current/previous card, shared limits and obligations; no duplicated status/next-action database | Template and representative long-plan walkthrough |
| PN2 | Advancement/replanning updates pointers; paused/completed/first-task cases do not invent readiness | Scenario review of lifecycle hooks |
| PN3 | Completed and superseded work are distinct; criteria, history, IDs and anchors retained | Before/after preservation and legacy/stale-link scenarios |
| PN4 | Missing/stale index expands reading; gradual adoption, no context/length-driven task splitting | Reader and fallback scenario review |
| PN5 | Selective MealMind install preserves adaptations, active work and holds; local recoverability | Fresh hash check, exact diff, safe-boundary evidence and scoped local checkpoint |

Policy owns semantics in harness/05-records.md; templates/readers link there. No new services, dependencies, runtime/data contracts, spending or uploads. Existing approvals and task boundaries remain binding.

## How the owner can check this by hand
Open the updated template or MealMind plan navigation, follow its current/previous-card and obligation links, and compare ledger status/STATUS at the authoritative destinations. Historical wording must not become a new executable instruction.
