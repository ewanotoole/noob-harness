# Implementation plan — Plan navigation

Single-session changed-feature maintenance; originating/return skill: change-feature. [DB-048](../../docs/decisions/DB-048-plan-navigation.md) approves both repositories. [SPEC](SPEC.md) owns PN1–PN5 and [STATE](STATE.md) owns observations/attempts.

Outcome: maintained navigation within each module plan, without changing task structure or product authority. Source starts at bf36c79; MealMind has active uncommitted schema work. Prepare isolated text candidates in .local/plan-navigation, preserve originals/hashes and install selectively only at a verified safe activity boundary. No application runtime/data touched; existing synthetic previews only per MealMind records.

## Intended changes and checks
- Add policy semantics in harness/05-records.md and link from LOADING, template and build-next entry/planning/task/completion readers. Update version/changelog.
- Exercise PN1–PN4 with representative long-plan and first/paused/completed/stale/legacy/advancement scenarios; run record validation and preservation/diff checks. Static walkthroughs do not prove agent compliance.
- Compare installed policies and preserve MealMind-specific backup/archive rules. Add relevant navigation to backend-foundation plan only after reconciling fresh task status; preserve every original byte outside additive annotations/index.
- Required non-author review uses inherited settings, read-only scope and no descendants. Resolve evidence-backed findings only.
- Archive approval locally in each project's numbering; record/report installed paths and recovery, excluding unrelated user work from commits. No push authorised by this amendment.

## Boundaries and recovery
No product source/tests, runtime, private data, external actions, task splitting, renumbering or historical deletion. Local Git checkpoints plus exact original copies protect scoped text; off-machine coverage remains unverified. Existing request/attempt/approval histories stay in their homes. No dependencies. No unresolved product question for this maintenance outcome.

## Return result
Complete through the combined document-maintenance outcome; its STATE/REPORT own final installation/review/backup evidence. Returned to change-feature; STATUS owns next action.
