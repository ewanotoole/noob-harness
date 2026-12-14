# Decision DB-076 — Which copy of noob-harness should GitHub serve?

**Change request · Choice · 14 December 2026 · Approved option A**

## 1. Decision required

Confirm whether to update the public default download as well as the requested GitHub backup of noob-harness 1.60.1. Sections 10(4) and 10(12) apply.

## 2. Why now

Automatic approval review stopped the public main push before execution. The [normal closeout procedure](../../.agents/skills/clean-harness/SKILL.md#publish-the-clean-starter) requires separate publication checks. I read the backup request too broadly in [DB-075](DB-075-delivery-and-records.md). Treat that record as authority for the reviewed changes and requested backup only. This decision resolves the publication gap.

## 3. Recommendation

**A — Update both public branches.** Publish the clean 91-file starter on [main](https://github.com/ewanotoole/noob-harness) and back up the reviewed maintenance history. People downloading the default copy will receive the improvements.

## 4. Alternatives

**B — Public maintenance backup only.** Keep main at 1.60. The updated source and decisions remain visible on the maintenance branch. Declining both leaves the new work local.

## 5. Cost and responsibility

One choice. Existing GitHub repository, no new account, spending or settings. Transfer and download time depends on the service.

## 6. Risks and reversal

Both updates expose Git history, author metadata, prior maintenance records, references to earlier installations and owner wording. Others can copy them. **If this recommendation turns out to be wrong**, stop further transfers and correct forward. A change cannot recall downloaded copies.

## 7. How you'll know it worked

Read back each branch and compare fresh downloads, all file bytes and strict Git integrity. Under A, confirm that a default checkout opens on the clean starter with 16 skills and neutral records.

## 8. Exact one-time scope

Public ewanotoole/noob-harness only. A advances main from 69fbbc9 to b4b7ca0c77311cdefa320994b9e9cb01949f6279. A and B advance maintenance/privacy-cleanup-20261203 from 3f942a6 through 989900c plus this decision and factual verification records. Fast-forward only. Exclude unrelated refs, tags, ignored and private material, working data and installed application files. No application release, run activation or future publication authority.

## 9. Reviewed content

[Manifest](../maintenance/clean-starter-1601.json) and [checks](../../modules/document-maintenance/STATE.md#delivery-and-records) at 989900c48e2da751815b493c26bb75f80f87c4e2. The public default tree exactly matches this manifest. The public GitHub transfer is pending.

## 10. Response

The [original request](DB-075-delivery-and-records.md#10-owner-instruction) remains on record. No response to this clarification yet.

### Explicit branch approval on 14 December 2026

The pending wording above describes the proposal before the owner's response. The native question was

> Automatic review blocked public publication because GitHub backup consent didn’t clearly cover replacing the default download. Which one-time update do you approve for public ewanotoole/noob-harness? Both branches expose reviewed Git history and owner wording that people can copy. I recommend A so new downloads include the improvements.

Exact owner response, no redactions

> A — Publish clean 1.60.1 commit b4b7ca0 to main and back up maintenance/privacy-cleanup-20261203 through 989900c plus decision and closeout records

The owner explicitly approves the exact public starter commit and maintenance history with decision and verification records under section 8. This resolves the earlier refusal and supplies the specific default publication permission missing from the backup request. No other repository, settings change, force push or ongoing publication consent follows.
