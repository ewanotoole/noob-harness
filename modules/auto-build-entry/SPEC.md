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
