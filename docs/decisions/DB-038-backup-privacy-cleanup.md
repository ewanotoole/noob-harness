# Decision Brief — Remove the bare-harness backup privacy blocker

**DB-038 · Permission request · Approved · 3 December 2026**

## 1. Decision required
Approve the bounded cleanup below. It changes an archived approval's private path and rebuilds
unpublished Git history, so AGENTS10(5)/(11) require this specific approval. Existing public-backup
approval DB-026 explicitly excluded history rewriting. Your request authorises investigation/preparation.

## 2. What was found
One personal machine path remains in an archived approval and three historical versions. Editing
today's file alone would still upload it through Git history. The16 unpublished commits also carry
identifiable Git attribution. MealMind's current private backup is working; no new file blocker was confirmed there.

## 3. Recommendation
Create a cleaned continuation: redact only that path, preserve the approval's meaning and all other
file content, and use neutral commit attribution. Keep the originals locally for recovery. Continue
on a new maintenance branch and back it up to the existing public noob-harness repository.

## 4. Alternative
Leave the history untouched and keep these changes local-only. Editing only the current file will
not resolve the blocker. Replacing already-published history is unnecessary and is excluded.

## 5. Cost and responsibilities
No new service or spending. Commit identifiers change; preserve a complete old/new mapping and
check references. Future repository-local commits use a neutral identity; global settings stay unchanged.

## 6. Risks and reversal
The original private history remains on this machine and must never be merged into the cleaned
branch or uploaded. If this recommendation turns out to be wrong, retain new work and return to
the preserved branch. No deletion, force push or change to published history is authorised.

## 7. How you'll know it worked
Independent review checks each changed historical tree, preserved approval meaning and recovery.
A fresh retrieval of the new public maintenance branch must match exactly and pass Git integrity.
Privacy checks and platform approvals still apply; this does not make backups unrestricted.

## 8. What approval authorises
The exact [specification](../../modules/privacy-cleanup/SPEC.md): isolated reconstruction of the unpublished
continuation, labelled path redaction, neutral metadata/local identity, verified local preservation,
commit mapping, safe branch adoption, and upload/recovery only for
`maintenance/privacy-cleanup-20261203` in the existing public `ewanotoole/noob-harness` repository.
Keep default main, existing published attribution, other branches and MealMind unchanged. No data
deletion, ignored-file upload, new destination, rule weakening or Auto Build activation.

Owner response, verbatim, 3 December 2026: “Approve”. Redactions: None.

Understanding: approves the exact bounded archive/history/metadata repair, local preservation,
new maintenance branch adoption and same-repository public backup/recovery; no force push,
default-main change, deletion, MealMind change or weakened safeguards. [Assessment](../../modules/privacy-cleanup/STATE.md).
