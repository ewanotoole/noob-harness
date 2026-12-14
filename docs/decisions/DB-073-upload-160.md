# DB-073 - Upload both 1.60 revisions

Decision, 14 December 2026. Approved choice under section 10(4), (11) and (12).

1. Include the separate 50% Auto Build context setting in the public maintenance backup or keep it local as before? The 1.60 decisions covered local work only.
2. This is the only outstanding edit outside the two reviewed 1.60 changes. DB-071 excluded it. Publishing it would change the maintenance branch default from 75% to 50%, stopping future runs earlier there.
3. Recommend preserving the setting locally and uploading both 1.60 revisions with their decision and verification records.
4. Alternatively include the 50% edit to commit everything. Either choice leaves the starter main branch untouched.
5. No new charge or recurring authority. Allow a few minutes for checks and fresh downloads.
6. Public Git history includes author metadata, owner wording and references to MealMind. Copies cannot reliably be recalled. **If this recommendation turns out to be wrong**, preserve the checkpoints and correct forward.
7. **How you'll know it worked** - fresh single-branch downloads match both selected commits and files and pass strict integrity checks.
8. One fast-forward each to public ewanotoole/noob-harness maintenance/privacy-cleanup-20261203 (4b457fe) and private owner-only ewanotoole/MealMind main (a0205a4), including necessary approval and closeout records. Exclude unrelated refs, private history, ignored material, credentials, runtime and data. No force, release or run restart.

## Owner request

> Can you please ensure everything is committed and uploaded to github across both harnesses

No redactions. This requests both uploads. The separate setting was previously excluded.

## Owner approval

> Upload both 1.60 revisions including the 50% edit

No redactions. The owner selected both uploads, explicitly including the previously excluded 50% change in public maintenance. This approval covers these checkpoints and their necessary records only.
