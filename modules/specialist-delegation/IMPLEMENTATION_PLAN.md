# Bounded specialist delegation — implementation plan

Changed feature via change-feature → build-next single-session → change-feature report.
Authority: [DB-044](../../docs/decisions/DB-044-bounded-specialists.md), Option A explicitly approved.
Acceptance SD1–SD7: [SPEC](SPEC.md). No product requirements change. One coherent rules/trial outcome.

## Entry, boundaries and recovery

Bare78cb3e9 includes approved focused-planning DB-045; preserve structural readiness and anti-loop
rules. No application/runtime/data writes. Candidate policy files are staged under ignored local
scratch; synthetic fixture is separate from both projects' working data. Original bytes/hash manifest
preserved before changes. Existing .codex-attachments remains untouched and untracked.
MealMind8d3a290 has a pre-existing ROADMAP edit and usage hold. Preserve actual originals; do not
install until fresh safe boundary and source comparison. Existing backup scope is unresolved;
this approval explicitly excludes upload. No new dependency, service, spend or provider action.

## Steps and named checks

1. Record approval and stage role definitions plus precise policy/skill pointers; SD1/SD5.
2. One synthetic trial with maximum3 new trial agents (worker, Investigator, Verifier); SD2–SD4.
   Root coordinates; only worker launches the two specialists sequentially. No model/effort override.
   Read fixed fixture, return source-backed gap findings; preserve a known boundary for cooperative
   hold/stop propagation before closure. Verify independent Verifier receives no Investigator answer.
   Stop on unknown execution/capacity failure; no automatic repeat or extra trial-agent allocation.
3. Fixture hash equality, tool identity/control results and protocol scenarios; record actual elapsed
   time and usage Unknown if unavailable. No comparative speed/token claims.
4. Non-author review of all candidate rules, evidence and preserved planning/approval boundaries;
   baseline validator suite and focused link/semantic checks; SD5/SD6.
5. Install reviewed exact paths after fresh hash comparison; selective MealMind compatibility and
   protected product/hold/evidence checks; SD7. Defer unsafe installation, never overwrite changes.
6. Report actual availability, local checkpoint/recovery limits and outstanding duties. No auto-run.

Checks: `python -B -m unittest discover -s harness/tests -p test_validate_records.py` preserves
existing checker behaviour; focused `harness/validate_records.py` on affected Markdown detects
broken pointers; diff/prefix/hashes protect pre-existing content. Static scenarios must reject
specialist implementation, grandchildren, changed model, unknown authority, exceeded attempts,
uncertain launch and owner hold; optional capacity fallback cannot waive required review.

## Return

SD1-SD7 passed in the bounded trial/review/installation scope. Return to change-feature with
[STATE](STATE.md) evidence and [REPORT](REPORT.md) owner checks. Ready to try locally; local-only
recovery, no upload/run resume. Existing settings, product milestones and approval histories remain.

## Changelog correction handoff — 10 December 2026

Bug fix via fix-bug → build-next single-session → fix-bug report. Owner request:
“Can you rectify the changelog discrepancy? it sounds like there's really nothing else significant to update in the harness”.
Entry87f6825 on maintenance/privacy-cleanup-20261203; existing untracked harness-audit and
attachments remain excluded. This is a factual correction to the reusable bare harness, with no
application/runtime/data action or policy change; no new decision or release approval is needed.
Add the missing 1.37 summary from approved DB-045 and move the existing DB-0441.38 entry from
the bottom to the top of harness/CHANGELOG.md. Criteria: both headings agree with approved
dates/scope, README remains at1.38, and all existing changelog content is preserved exactly.
Verify with a before/after heading/order check, preserved-content comparison,
focused record checker and non-author review. Update this module's evidence/report and current
resumption pointers; checkpoint only these changes locally. Existing upload exclusions remain.
Return to fix-bug for the owner report; no further harness-rule change is included.

Return: factual correction and preservation checks passed; review_changelog non-author review
passed with a minor record-wording correction. Focused record/diff checks passed. Local checkpoint
only; no upload, application release or additional operating-rule amendment.
