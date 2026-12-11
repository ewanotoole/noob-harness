# Decision Brief — Keep routine harness-update history out of product records

- **Decision ID:** DB-051
- **Type:** Change request; permission request
- **Status:** Approved
- **Date:** 2026-12-11

## 1. Decision required
Approve an explicit exception to ordinary product-change logging for routine harness-only updates. AGENTS10(11) applies. Automatic approval review requires this specific approval; earlier DB-049 navigation/history-cleanup approval was not accepted as covering the exception.

## 2. Why needed now
Change-feature, add-feature and the change policy currently require ROADMAP entries for every change. These instructions can recreate harness-update clutter even after the approved cleanup. Their wording needs to agree with the current-installation-record approach.

## 3. Recommendation
For routine harness-only application updates, prohibit update-history entries in product ROADMAP, STATUS, HANDOVER and PROJECT_RULES. Update the one current docs/harness/INSTALLATION.md snapshot in place, link required approvals and project-specific verification/recovery evidence, and update actual settings only where they change. Do not create product feature modules/tasks solely to mirror generic source-harness work.

## 4. Consequence of declining
Keep approved revision1.42 and its cleanup rules, but the conflicting general logging instruction remains a risk for future updates. No broader workflow simplification is proposed.

## 5. Costs and responsibilities
Small documentation-only policy/skill/template correction, consistency checks and standard existing-destination backups. No dependency, account, service, additional spending or runtime change.

## 6. Risks and reversal
An overbroad exception could hide product changes or necessary evidence. Explicitly retain normal logging for actual product requirements/behaviour, source-harness development, approvals, verification and unresolved duties. STATUS/HANDOVER may still mention a harness issue while it affects product work/resumption. If wrong, restore reviewed rule text while preserving evidence and current project work.

## 7. Observable success
A routine installed-harness update updates the current snapshot without a product history entry; a real product change still follows normal records; necessary approval/merge/check/recovery evidence remains available. Future alignment can identify the exact installed baseline and deliberate project adaptations.

## 8. Authorised scope after approval
The focused record policy, change policy, add-feature/change-feature logging routes, installation template, version and evidence updates in noob-harness; selective MealMind installation at the already-agreed safe activity boundary; focused review/checks and standard approved backups. No archived-evidence deletion, weakened approval/review, product/run change, new destination, history rewriting or release.

## 9. Evidence
[Logging-rule clarification and bounded correction](../../modules/document-maintenance/STATE.md#logging-rule-clarification-and-bounded-correction). Exact candidate text is preserved locally; source rules remain at approved1.42 pending this decision.

## 10. Response
Approve DB-051 / Keep revision1.42 / Request changes.
Response history: None. Redactions: None.

## Recorded approval

Owner response verbatim, no redactions:
> Approve DB-051

Approves the exact harness-only logging exception, retained authority/evidence and product-change safeguards, source implementation and selective MealMind installation at the agreed activity boundary, plus existing-destination standard backups. Earlier pending wording records the reviewed proposal; this explicit response authorises implementation.
