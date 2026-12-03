# Implementation plan — Sidebar Auto Build and replanning

- Request type: Changed feature; originating/return skill: change-feature → build-next → change-feature.
- Approval: [DB-031](../../docs/decisions/DB-031-sidebar-auto-build-replanning.md). Criteria/checks: [SPEC](SPEC.md).
- Scope: bolt-on, auto-build/build-next instructions, core/policy/template consumers, owner guides,
  selective version/adoption and maintenance records. Preserve project-specific backup and holds.
- Out of scope: product code/contracts, application tests/data, running Auto Build, model changes,
  publishing the bare distribution, deleting/archiving chats or old records.
- Actual use: harness instructions maintained; MealMind synthetic preview only, bare template
  uninitialised. No operational application data touched. Candidate rules staged separately with
  byte-preserved originals and expected-hash installation guards; no running activity launched.
- Recovery: original Git history plus byte-verified local copies; local commits after independent
  review. Existing backup rules remain; no new destination or bare default-branch publication.
- Steps: record approval; stage focused changes; verify S1–S7; independent review; reconcile records
  and commit only scoped files. No application baseline rerun for this documentation-only change.
- Existing defects: no correction history for this new amendment; all product histories untouched.
- Return: S1–S7 verified by static checks and independent review; returned to change-feature.
  REPORT records limitations. Current product next action is retained; no Auto Build activation.
