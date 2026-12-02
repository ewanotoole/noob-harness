## 14. Integration policy

Integration is progressive, not exclusively a final phase.

- Define and review contracts before dependent implementation (Standard tier; in Lite, only where
  two modules exchange data).
- Verify contract compatibility as components become available.
- Integrate a component when its required dependencies and contracts are ready.
- Keep unrelated incomplete modules isolated.
- Run integration tests for each connected boundary.
- Conduct full end-to-end, regression and release checks during final system integration.

The final release gate is in `go-live`; progressive connection checks are in `connect-pieces`.
The release gate includes: all milestones in the agreed release scope complete or explicitly waived
by the user, required contracts reconciled, required tests passed, and
the user's own acceptance. A roadmap checkbox alone is not proof of readiness.

`go-live` also offers an independent whole-release review for important releases (for example important
calculations, access controls, sensitive data, migrations, broad changes or substantial integrations).
It is optional until the owner accepts it; once accepted it is a release checkpoint. Record the choice
and evidence. It does not replace build review, required tests, owner acceptance or explicit deployment
approval. Declining this option never permits unresolved critical/high defects to be released.
