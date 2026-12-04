# Privacy repair handoff

Origin: fix-bug, user request recorded in STATE. PC-01 Medium; attempts/limits in STATE.
Scope and acceptance: [SPEC](SPEC.md). [DB-038](../../docs/decisions/DB-038-backup-privacy-cleanup.md) is approved.
Triggers: AGENTS10(5) history reconstruction,10(11) bounded exception to archive immutability;
explicit new public maintenance ref must be covered. Existing DB-026 excluded history rewriting.
No duplicate confirmation after approval of this exact outcome.

Entry: bare ee9e129, MealMind c1bafa2, both clean. No app/runtime/data mutation. Prepare in ignored
isolated candidate Git directory; preserve original refs and verify a local bundle before adoption.
Only bare-harness changes; parent/worker holds and existing backup-consent B3 remain.

After approval use build-next single-session if verified scope still fits:
1. Refresh source/remote authority and state; record approval verbatim and preserve current originals.
2. Build the sanitized continuation with the exact reviewed document transformation and neutral metadata.
3. Check every mapped tree/commit and referenced historical evidence, privacy and candidate recovery.
4. Independent non-author review; adopt only at a safe inactive boundary, with original branches retained.
5. Publish only the approved new maintenance ref; fresh recovery and factual receipt/report.
6. Return to fix-bug with evidence, unresolved recovery gaps and honest privacy/platform limits.

Any broader sensitive finding, unexpected published history change, lost evidence or disagreement
with the exact manifest stops the dependent mutation for assessment. No speculative force-push or deletion.


## Execution progress

Approval recorded; isolated history transformation and preservation checks pass. See STATE and
COMMIT_MAP. Independent review and safe adoption precede the explicitly approved public-branch
backup. No force push, old-branch publication, main update or MealMind operation is permitted.


## Return to fix-bug

Approved repair, independent review, adoption and pinned public recovery completed. PC-01 resolved;
STATE/REPORT retain correction history and recovery limits. Final factual records remain within the
approved new branch scope; exact current receipt owns verification. Do not alter concurrent DB-039
records or infer any MealMind/run authority. No new privacy action is selected.
