# Auto Build activity entry — specification and implementation plan

Origin/return: change-feature → build-next single-session → change-feature. Authority: [DB-033](../../docs/decisions/DB-033-auto-build-activity-entry.md).
Scope: bolt-on launch template/entry, Auto Build skill pointer, version and evidence records only.
Preserve the1.12 permission amendment, sidebar naming, parent reminder, sequential launches, settings,
quiet reporting, first-mutation safety, progress guard, read-only skill duties and current product work.
No new entry skill, database or worker return schema. No application/runtime/real-data changes.

| Criterion | Verification |
|---|---|
| E1: Prompt contains run identity/boundary/entry pointer and ends in underlying skill | Inspect exact template and launcher reference |
| E2: Entry loads common policy and prohibits parent role/activation/next launch | Trace worker-role and loading instructions |
| E3: Settings, quiet reporting, questions/holds and normal completion preserved | Compare replaced launch setup with entry duties |
| E4: Logs remain audit metadata, not authority; manual skill invocation stays manual | Trace missing/contradictory record and bare-skill cases |
| E5: Both harnesses agree; active run/product edits untouched | Byte guards, links, diff and independent review |

Steps: preserve originals; stage exact replacements; check E1–E5; independent review; guarded install;
record observed results and scoped local commits. Fresh sidebar execution is not part of this task.
Actual use: active MealMind run records exist, but no worker is relaunched or messaged here; bare
template uninitialised. Candidate documents staged separately; no application data/runtime touched.
Recovery: Git plus ignored byte copies under MealMind .local/activity-entry. Existing backup privacy
and shared-workspace limitations remain. No new failed product correction; prior attempt histories untouched.

## Parent-reporting amendment

Authority: [DB-034](../../docs/decisions/DB-034-auto-build-parent-reporting.md). Origin/return remains change-feature → build-next → change-feature.
Adds only parent reporting rules/skill pointer and factual version/evidence; prior E1–E5 stay binding.
P1: unchanged snapshots produce no commentary unless host cadence/owner request requires it.
P2: host-required updates are brief, factual and not repeated at every wait; meaningful output counts.
P3: required questions, approvals, material blockers, safety/holds and uncertain state remain prompt;
native questions are not duplicated, and necessary approval detail is preserved.
P4: exactly one short completion summary per activity, with required reports/cards retained.
P5: compact monitoring/cursors still detect controls; no progress-only worker queries or new transcript.
P6: no promise of silence/client-label suppression; current owner settings/routing/product work unchanged.
Verify through diff, link/parity/whitespace checks, static scenario trace and independent review;
live orchestration not requested. Stage guarded edits with byte copies and local scoped checkpoint.
