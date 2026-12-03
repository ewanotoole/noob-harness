# Harness consistency amendment — proposed scope

3 December 2026. Origin: change-feature. Approved decision: template DB-035 / MealMind DB-100, covering both repositories. Return after approved implementation: change-feature. Historical preparation below is retained; current installation evidence lives in STATE.md.

## Current baseline
Template c004fb7; MealMind e576d31 with concurrent ROADMAP/backend STATE edits. Installed harness 1.28 / Auto Build 1.14 supersedes the review's earlier version snapshot. Both brief slots were empty; DB-035 is unused in retained template history. Records describe a template and synthetic MealMind preview, without an identified operational installation. Recheck actual use and latest records before implementation.

## Reusable harness changes
- README.md: update current revision to the consistency revision (provisionally 1.29; check availability before recording). Preserve Auto Build 1.14.
- README.md chat guidance: replace “agent never opens one” with “Outside an explicitly confirmed Auto Build run, the owner starts new chats. Within a confirmed run, the parent creates fresh activity chats under ORCHESTRATION_BOLT-ON.md.” Link the governing procedure.
- modules/backup-confirmations/SPEC.md: put the two copied policy examples containing destination-relative links in literal Markdown fences. Preserve the payload text and provide a correctly relative navigation link outside it.
- Add the new changelog entry and scoped factual evidence/report pointers; preserve older revision entries and public-backup blocker.

## MealMind changes
- docs/harness/HARNESS_GUIDE.md: retain baseline 1.19 and describe selective amendments through the consistency revision, preserving Auto Build 1.14. Apply the same qualified chat sentence with a correctly relative link.
- SETUP_CHECK.md setup-result paragraph: “During authorised setup, record lasting verification results in the responsible setup module's STATE.md, with pointers in HANDOVER.md and blockers/next action in STATUS.md. A rolling handover must not be the only home of recovery/setup evidence. During a read-only request, report results in chat without updating records.” Retain surrounding controls.
- modules/backend-foundation/IMPLEMENTATION_PLAN.md: change only the T4c2 ledger dependency from T4c1 to T4c1b (completion of T4c1 coverage), matching its card. Retain historical parents, all criteria and gates. Skip if concurrent work already corrected it.
- modules/auth-minimum-validation/STATE.md, Small-user planning revision: replace the rolling DECISION_BRIEF.md#10-your-response link with ../../docs/decisions/DB-050-bounded-provider-uncertainty.md#10-your-response after verifying the cited wording.
- Apply the same literal-example treatment to modules/backup-confirmations/SPEC.md.
- Create docs/harness/LINK_CORRECTIONS.md, linked from LOCAL_EVIDENCE.md and docs/decisions/README.md. Preserve archived decisions byte-for-byte; the index corrects navigation only.
- Add a selective changelog entry and scoped evidence/summary pointers without changing product next action or parent-owned run metadata. After approval, allocate a MealMind-local archive ID from its then-current history if needed, retaining the same owner approval and cross-reference to DB-035; no second owner approval.

## Archive-navigation inventory
Destinations below are relative to MealMind root; the saved index must adjust link paths for its location. Verify existence, headings and meaning before installation.

| Archived source | Correct destination |
|---|---|
| DB-002 lines 45–46 | docs/requirements/REQUIREMENTS.md; TECH_STACK.md (label current records, not historical baselines) |
| DB-039 line 47 | .agents/skills/build-next/SKILL.md; .agents/skills/status-report/SKILL.md |
| DB-045 lines 59–60 | modules/auth-minimum-validation/IMPLEMENTATION_PLAN.md#temporary-key-reconciliation--db-045; modules/auth-minimum-validation/STATE.md#vc-partial-closure-and-key-blocker--28-november-2026 |
| DB-065 line 11 | .agents/skills/status-report/SKILL.md |
| DB-070 lines 39–40 | modules/backend-foundation/STATE.md#retained-signup-backup-blocker--29-november-2026; docs/planning/BACKUP_VERIFICATION.md#before-every-github-backup |
| DB-089 lines 53–55 | modules/backend-foundation/STATE.md#native-project-entry-review-and-refinement--2-december-2026; .local/db026-backup/t4b-plan-20261202/frozen-manifest.json; .local/db026-backup/t4b-plan-20261202/frozen-head.txt |

Retain intentionally redacted targets. Label ignored artifacts local-only and unavailable in an ordinary Git clone. Do not copy/upload excluded evidence. Unresolved destinations remain explicit gaps, never inferred authority.

## Protected content and recovery
Preserve MealMind PROJECT_RULES, approved private shared-main backup procedure and exclusions, start-project alias, older bare-template archive rules, DB-080/083/087 and later approvals, product gates, caps, cumulative attempts and all concurrent edits. No wholesale 1.20/1.21/1.23 template migration. Source, contracts, tests, dependencies and runtime remain outside scope.

Before editing, reload complete applicable approval units and build-next single-session procedures. Preserve originals and hashes, prepare a separate candidate, recheck drift and merge narrowly. Never overwrite concurrent changes. This plan adds no authority to publish or resolve existing backup/privacy blockers.

## Acceptance checks and handoff
After approval, build-next implements the above bounded outcome and returns to change-feature. Check paths/anchors, all 12 skills plus MealMind's alias, version labels, setup-evidence ownership and ledger/card dependency agreement. Check every archive-index mapping against its source meaning; raw historical broken links remain intentionally unchanged and must be disclosed. Compare archived-approval and protected-file hashes; review actual deletions and additions.

Exercise document scenarios: replacing HANDOVER retains setup evidence; completing T4c1b permits T4c2 subject to remaining gates; manual and confirmed Auto Build chat rules coexist. Independent non-author review, scoped local checkpoint and owner report follow build-next. No application or live orchestration tests for this prose-only scope. Preserve live-reliability, original-history/local-evidence and runtime/data recovery gaps.

## Preparation evidence
Version, setup and dependency findings were rechecked against the newer baseline. This specification retains the review's 13 historical/evidence navigation findings, two example warnings per copy and two intentionally redacted MealMind targets. Implementation must revalidate all destinations. No operating rule or MealMind file changed during preparation. Proposal remains local-only; no backup claimed.
