# Plan navigation — approved requirements and design

## Subject navigation

- **Outcome and scope:** [Design and scope](#design-and-scope)
- **Criteria:** [Acceptance criteria](#acceptance-criteria)
- **Design and contracts:** [Design and scope](#design-and-scope)
- **Verification and owner checks:** [Acceptance checks](#acceptance-criteria), [Owner check](#owner-check)
- **Risks and open questions:** [Boundaries and open work](IMPLEMENTATION_PLAN.md#boundaries-and-recovery)
- **Change history:** [Approved changes](#change-history)


Approved 10 December 2026 under [DB-048](../../docs/decisions/DB-048-plan-navigation.md). Added for source and selective MealMind adoption; no product baseline changes.

## Acceptance criteria

| Criterion | Required outcome | Verification |
|---|---|---|
| PN1 | Ledger plans have compact pointers to active scope, ledger, current/previous card, shared limits and obligations; no duplicated status/next-action database | Template and representative long-plan walkthrough |
| PN2 | Advancement/replanning updates pointers; paused/completed/first-task cases do not invent readiness | Scenario review of lifecycle hooks |
| PN3 | Completed and superseded work are distinct; criteria, history, IDs and anchors retained | Before/after preservation and legacy/stale-link scenarios |
| PN4 | Missing/stale index expands reading; gradual adoption, no context/length-driven task splitting | Reader and fallback scenario review |
| PN5 | Selective MealMind install preserves adaptations, active work and holds; local recoverability | Fresh hash check, exact diff, safe-boundary evidence and scoped local checkpoint |

## Design and scope

Policy owns semantics in harness/05-records.md; templates/readers link there. No new services, dependencies, runtime/data contracts, spending or uploads. Existing approvals and task boundaries remain binding.

## Owner check
Open the updated template or MealMind plan navigation, follow its current/previous-card and obligation links, and compare ledger status/STATUS at the authoritative destinations. Historical wording must not become a new executable instruction.

## Change history

10 December 2026: approved scope and criteria recorded under [DB-048](../../docs/decisions/DB-048-plan-navigation.md); subject navigation applied under [DB-049](../../docs/decisions/DB-049-document-maintenance.md).
