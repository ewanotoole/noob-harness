# Decision Brief — Clean starter and GitHub upload

- **Decision ID:** DB-053
- **Type:** Change request; permission request
- **Status:** Approved by explicit current-session instructions
- **Date:** 2026-12-11

## 1. Decision required
Incorporate the supplied harness-audit skill, preserve all current source work, prepare a reviewed clean starter, and upload to the existing public noob-harness GitHub repository. Publication and operating-rule packaging fall under section 10(4)/(11).

## 2. Why now
The owner requested the latest version on GitHub and all changes committed. DB-052 alone excluded publication; the current explicit upload request and approval supply that authority. Active MealMind obligations must remain recoverable and visible in the development checkout.

## 3. Recommendation
Preserve the development state on its maintenance branch. Produce a separate clean starter candidate, retaining current reusable rules and the supplied audit skill, with neutral project records. Publish the reviewed candidate by fast-forward only after privacy and recovery checks.

## 4. Consequence of declining
The current source remains local. No alternative destination or history rewrite is proposed.

## 5. Costs and responsibilities
No new account, service, dependency or spending. The existing repository is public; only reviewed source/history is included. Ignored scratch/private data and unrelated refs stay local.

## 6. Risks and recovery
An export could omit needed reusable guidance or conceal unfinished work. An exact manifest, ancestor preservation commit, hash recovery, independent review and link checks control those risks. Recover individual originals with git show from the preservation commit. Correct later mistakes through new commits; no rewriting or force push.

## 7. Observable success
GitHub contains the reviewed latest starter with harness-audit. Remote commit IDs and a fresh retrieval match local content; the development checkout retains unresolved obligations.

## 8. Approved scope
Current README/changelog edits, supplied audit skill, existing two unpublished source commits, factual approval/cleanup evidence, preservation checkpoint, separate neutral starter, and existing-repository maintenance/default-branch fast-forward publication after review. No real data, private/ignored material, unrelated branches, application deployment or application work.

## 9. Engineering record
[Cleanup manifest and report](../maintenance/clean-starter-20261211.md).

## 10. Owner response and interpretation
Verbatim current-session instructions and response, no redactions:

> upload the latest version of noob harness to github, commit everything

> Approve

> do [$clean-harness]([redacted: personal installation path])  then upload to github. Incorporate the harness-audit skill

Local machine path in the preceding instruction withheld from the public record as unnecessary personal installation information; the approved skill is .agents/skills/clean-harness/SKILL.md.

> Continue this work once mealmind has finished its active work and the harness amendments to mealmind are all completed and the documentation is resolved

> Please carry on if safe. the previous auto-build run has stopped and wont be resuming

Interpretation: resume safe source packaging/upload now using a separate starter candidate while retaining active development obligations; concurrent MealMind installation/docs remain owned by their existing chat. This does not authorise restarting the stopped run or deleting unresolved records from the development checkout.
