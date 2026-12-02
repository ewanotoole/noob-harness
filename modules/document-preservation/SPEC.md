# Document preservation — specification

Approved maintenance requirements under [DB-028](../../docs/decisions/DB-028-document-preservation.md).
No application, operational installation or real-data processing is part of this bare-template change.

| Criterion | Required behaviour and verification |
|---|---|
| DP-01 | Every record mutation loads a shared preservation procedure; targeted edits are default and whole-file replacement requires full prior read, recoverable original and content accounting. Inspect core/loading/setup/closeout routes. |
| DP-02 | Roadmap status and defect-severity meanings have durable policy homes with correct consumer links. Customising project records cannot remove the definitions. |
| DP-03 | Constraints, approvals, acceptance criteria, history, cumulative attempts and unresolved duties survive updates. Git availability is not deletion authority. Test decision-deletion and lost-blocker scenarios. |
| DP-04 | Summary refreshes preserve durable evidence and repair inbound references. Test a roadmap pointer to an old handover. |
| DP-05 | Legitimate initialisation, Lite omissions, approved supersession and bare-template cleanup remain possible within their existing boundaries. No new per-edit approval, runtime or dependency. |
| DP-06 | Diff review checks removed content semantically and follows references; evidence is recorded in existing STATE. Missing context or unexplained loss blocks the affected edit/completion. |

## Owner checks
Read the preservation section in harness/05-records.md, follow ROADMAP and testing-strategy
definition links, and confirm the explicit snapshot and bare-template exceptions. Review the
scenario results in STATE. These are instructions and checks, not a filesystem write lock.

## Change history
2 December 2026: new bounded harness amendment DB-028; no product requirement changed.
