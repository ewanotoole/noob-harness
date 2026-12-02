# Document preservation — single-session implementation

- Origin: change-feature; request type Changed feature; return to owner report.
- Authority: [DB-028](../../docs/decisions/DB-028-document-preservation.md), complete scope and exclusions.
- Criteria: [DP-01–06](SPEC.md). One shared documentation capability; no data/API contracts.
- Baseline: clean main 9936179; maintenance branch codex/document-preservation. Prior maintenance
  history inspected through 9dcef7f, next unused decision DB-028.
- Actual use: bare reusable starter; established project copies are separate and untouched.
  No application runtime, private inputs or real data accessed by implementation/checks.
- Recovery: originals in baseline Git; reviewed candidate in this maintenance branch; no remote
  transfer permission inferred. Completed-record cleanup only after committed recovery verification.
- Existing attempts: no earlier attempts for this new amendment; unrelated historical attempts not reset.
- Dependencies/cost: none.

## Intended changes
Core and loading route; records policy and status meanings; debugging severity policy; roadmap and
testing links; setup/record-update/closeout consumers; README/changelog revision. Maintenance
records stay separate from reusable policy and are preserved before clean-starter closeout.

## Steps and named checks
1. Establish approval/specification and recovery before implementation.
2. Implement shared policy and repair affected consumers, keeping current gates and cleanup exception.
3. Check changed Markdown file links/anchors, diff whitespace, nine entry skills and protected baseline
   file hashes. Review before/after removal inventory, including definitions moved rather than lost.
4. Scenario review: roadmap rewrite; testing-strategy rewrite; deleted archived approval with Git;
   handover replacement with inbound evidence; lost blocker/attempt; Lite setup; approved supersession;
   interrupted edit; missing original; bare-template cleanup; established-project cleanup refusal.
5. Independent review under build-next completion; resolve findings, save STATE/report and checkpoint.
6. Clean starter under clean-harness after exact manifest and committed-original recovery checks.

## Return result
DP-01–06 implemented and statically verified; independent review found no actionable findings.
Return to change-feature closeout/owner report after the exact clean-starter manifest and Git recovery
verification. No established-project installation, remote transfer or publication included.
