# Bounded clean-starter manifest

Authority: DB-028 plus section 5 bare-template maintenance history. Apply only after DP-01–06
and independent review pass, all records below are committed, and committed-original recovery
matches their content. This repository is a bare starter; no product or real data is being removed.

## Exact resets
- STATUS.md → baseline 9936179:STATUS.md (neutral next-project defaults).
- HANDOVER.md → baseline 9936179:HANDOVER.md (neutral next-project defaults).
- DECISION_BRIEF.md → baseline 9936179:DECISION_BRIEF.md (no inherited approval).
- ROADMAP.md → current reviewed version with only the DB-028 scope-change row removed.
  Retain the new policy links, all gates and empty scope-change table.

## Exact completed-maintenance removals
- docs/decisions/DB-028-document-preservation.md
- modules/document-preservation/SPEC.md
- modules/document-preservation/IMPLEMENTATION_PLAN.md
- modules/document-preservation/STATE.md
- modules/document-preservation/REPORT.md
- modules/document-preservation/CLEANUP.md

## Retain
All other files, including policies/skills, placeholders, README 1.22 and changelog, original Git
history and any ignored scratch material. No recursive deletion, history rewrite, established-project
changes or remote transfer. Remove only empty module directory after exact listed files if desired.

## Recovery and verification
Before cleanup: commit this manifest and completed evidence/report; read each original via
`git show <preservation-commit>:<path>` and compare to current content (declare line-ending
normalisation). Prepare the clean candidate separately, check its inventory and expected diffs,
then verify source hashes have not changed before installation. Record preservation commit in the
clean commit message and owner response; it remains an ancestor. Recovery is selective, not a
whole-tree rollback. On failed recovery/drift/unknown ownership/open duties, stop removal.

After cleanup: confirm exact intended changes, unaffected hashes, links/skills, neutral startup
records and retained history. A repeated cleanup assessment must find no remaining manifested
maintenance records and make no changes. Missing Git, failed recovery, interrupted cleanup and
unresolved/exhausted attempts never authorise skipping these checks.
