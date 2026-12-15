## 14. Integration policy

Integration is progressive, not exclusively a final phase.

- Define and review contracts before dependent implementation (Standard tier; in Lite, only where
  two modules exchange data).
- Verify contract compatibility as components become available.
- Integrate a component when its required dependencies and contracts are ready.
- Keep unrelated incomplete modules isolated.
- Run integration tests for each connected boundary.
- Conduct full end-to-end, regression and release checks during final system integration.

### Trace the result to its consumer

For the affected journey, start with the promised result. Follow a distinctive fictional input
from the actual entry point through the configured components to the final effect. Check where
the next component uses each relevant result and how the caller learns the outcome. An import,
a registered route or a successful reply alone can hide an unused value or a simulated service.

For example, if a renamed item should survive reopening, a success banner can come from local
state. An authorised check that reopens the item from storage can distinguish a saved change
from a temporary display update. For a relevant failure, check what changed, what stayed intact
and what the caller was told. A timeout alone leaves the effect uncertain.

Reuse [sufficient evidence](13-debugging.md#evidence-sufficiency). Distinguish inspected wiring,
simulated boundaries and observed behaviour in the existing result. If a link is missing or
untested, identify where the proof ends. Keep required integration and release checks in force.

### Release boundary

The final release gate is in `go-live`; progressive connection checks are in `connect-pieces`.
The release gate includes: all milestones in the agreed release scope complete or explicitly waived
by the user, required contracts reconciled, required tests passed, and
the user's own acceptance. A roadmap checkbox alone is not proof of readiness.

`go-live` also offers an independent whole-release review for important releases (for example important
calculations, access controls, sensitive data, migrations, broad changes or substantial integrations).
It is optional until the owner accepts it; once accepted it is a release checkpoint. Record the choice
and evidence. It does not replace build review, required tests, owner acceptance or explicit deployment
approval. Declining this option never permits unresolved critical/high defects to be released.
