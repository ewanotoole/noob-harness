# Clean-starter closeout manifest

Apply the existing section5 Git maintenance-history exception after implementation/review passes.
This is a bare template, not an established project. No source/user data or unresolved work removed.

## Exact resets and edit
- STATUS.md, HANDOVER.md, DECISION_BRIEF.md: restore neutral bytes from19e9792 after committing
  their current maintenance versions. All lasting facts are in this module and DB-029 first.
- ROADMAP.md: remove only the DB-029 scope-change row. Keep the three pre-existing punctuation
  corrections byte-for-byte, unstaged. Stage an index-only approved row on the original HEAD content
  for the preservation checkpoint; stage its removal for clean closeout. Never stage user corrections.

## Exact completed-maintenance removals
- docs/decisions/DB-029-aligned-backups.md
- modules/aligned-backups/SPEC.md
- modules/aligned-backups/IMPLEMENTATION_PLAN.md
- modules/aligned-backups/STATE.md
- modules/aligned-backups/REPORT.md
- modules/aligned-backups/CLEANUP.md

## Retain and verify
Retain every other file, new1.23 settings/policies, placeholders, README/changelog, original Git history
and ignored scratch. No recursive deletion, remote transfer or installed-project update.
Prepare a separate clean candidate; verify exact inventory, links/skills and protected hashes.
Commit evidence/report before removal; read all six removal and three reset originals from that
commit and compare (declare CRLF/LF normalisation). Verify the maintenance row is in Git while
the user-only ROADMAP delta matches the entry copy. Keep the exact entry copy for local recovery;
do not claim those uncommitted user changes are committed/backed up.
Check drift before applying exact paths. Missing Git, failed recovery, unknown ownership, unresolved
or exhausted attempts block removal. On interruption reconcile remaining manifest/state first.
After cleanup, verify candidate bytes and scoped index, commit clean starter and repeat read-only
assessment: no maintenance residue, only the original user ROADMAP changes. Git records final
verification in the clean commit message; no self-changing commit-ID loop is required.
