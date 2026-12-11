# Decision Brief — Repair the source backup history

- **Decision ID:** DB-050
- **Type:** Decision; permission request
- **Date:** 2026-12-10
- **Status:** Approved

## 1. Decision required
Approve redacting one personal machine path from unpublished noob-harness history, preserving the originals locally, then completing the requested standard public backup. AGENTS10(5)/(11) gates history rewriting. DB-049 authorises ordinary backups, not this repair; previous DB-038 covered a different, bounded historical repair.

## 2. Why needed now
Outgoing review of24 commits/244 text blobs found the same path in two versions of modules/harness-review-skill/STATE.md, line9, present in15 commit snapshots. It is a historical validator command, not a credential. Published base6833563 is unaffected; reviewed current source is11e40c7. No upload occurred and the value is withheld.

## 3. Recommendation
Preserve the full original continuation in a verified local Git bundle/ref. Reconstruct only unpublished commits after the existing remote base, replacing that exact command path with a labelled redaction while preserving the remaining text, tree content, commit messages and approved neutral attribution. Record old/new mappings and inspect every tree difference. Include subsequent repair approval/closeout records in the same bounded continuation.

## 4. Consequence of declining
Keep the new source changes local-only; MealMind work and its separately reviewed private backup can continue. Editing today's file cannot repair historical disclosure. Publishing the original path is not recommended.

## 5. Cost and responsibility
One local history-reconstruction and equivalence/recovery check; no new service, dependency or cost. Source commit identifiers after the first affected commit change; reconcile current references using the mapping. Historical immutable approvals retain their wording and remain resolvable through retained local history/mapping.

## 6. Risks and reversibility
A faulty rewrite could lose content or references. Preserve originals and validate exact allowed differences, ancestry, fresh retrieval and Git integrity. If wrong, retain both candidates and recover from the verified original. Never force-push, alter published commits, delete original refs, upload the preserved originals or touch MealMind history.

## 7. How you'll know it worked
All reconstructed differences are the exact path redaction plus explicit repair records; outgoing privacy review passes; remote advances fast-forward from its unchanged base; a fresh clone matches the final selected commit and files. Original history remains locally recoverable.

## 8. Approval scope
The unpublished continuation on maintenance/privacy-cleanup-20261203, local preservation/equivalence/mapping, and existing-destination public backup/recovery only. No published-history rewrite, force, default-main update, branch deletion, other personal-data redaction, new destination or private/ignored-data upload. Any additional finding stops the affected transfer for assessment.

## 9. Evidence
[Document-maintenance backup review](../../modules/document-maintenance/STATE.md#source-backup-privacy-blocker).

## 10. Response
Approve DB-050 / Keep source changes local-only / Request changes.
Response history: None. Redactions: personal machine path withheld; no raw value recorded here.

## Recorded approval — 10 December2026

Owner response verbatim (no redactions):
> Approve DB-050

Approves only the bounded unpublished-source-history repair and existing public maintenance-branch backup/recovery described above. No force, published-history change, original-history upload or MealMind rewrite.
