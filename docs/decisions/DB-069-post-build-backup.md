# DB-069 - Post-build integration and backup

Decision, permission request, 14 December 2026. Approved.

1. **Decision required.** Extend the requested post-run integration and one-time backups to include the newer attended-test guidance in both repositories.
2. **Why now.** The guidance arrived after the request. [DB-068](DB-068-attended-automation.md) and MealMind DB-160 did not authorise transfer. Public publication and unresolved scope engage section 10 items 4 and 12.
3. **Recommendation.** Once the current MealMind Auto Build has ended and released main, merge the reviewed 1.57.1 correction and 1.58 guidance together. Retain newer decisions and product work.
4. **If declined.** Integrate and back up only the originally requested correction and its required reviewed ancestry. Keep later guidance local pending a separate decision.
5. **Cost.** No new service or spending. Allow roughly 5–15 minutes after closeout for checks and recovery, plus any platform confirmations.
6. **Risks.** Public Git history includes earlier files, author metadata, harness decisions, owner wording and references to MealMind work. A download cannot reliably be recalled. If this recommendation turns out to be wrong, stop further transfers and correct locally without rewriting history.
7. **How you'll know it worked.** Each fresh single-branch download matches the selected commit and tracked files, with strict Git integrity checks and any local differences accounted for.
8. **Scope.** One fast-forward backup per existing GitHub destination after review. Public ewanotoole/noob-harness maintenance/privacy-cleanup-20261203 includes the 22 commits through a794cd5 and required approval and closeout records. Private owner-only ewanotoole/MealMind main includes the reviewed run history, df3cd55 and 4bf8cdc, merge and necessary records. Preserve the uncommitted context setting locally. Exclude starter main, original private histories, unrelated refs, tags, ignored assets, private inputs, credentials, runtime and working data. No release, force, run control or ongoing expansion.

## Request

> Once the current Auto Build finishes, integrate the correction into MealMind main and perform the usual backups for both repositories.

This covers the original correction. The pending choice concerns the additional 1.58 scope.

## Approval on 14 December 2026

> Include 1.58 in the merge and both backups

No redactions. This authorises the one-time combined integration and the reviewed transfers and recovery in section 8 after the run ends. It does not change future backup permissions.
