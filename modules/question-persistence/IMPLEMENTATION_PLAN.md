# Implementation plan — question waiting and recovery

4 December 2026. Single-session changed-feature handoff from change-feature to build-next.
Approval: owner replied `approve` to DB-039, authorising both harnesses, points 1 and 3 only,
with no assumed-answer continuation. Criteria: SPEC acceptance scenarios. Return: owner report.

Three rule paths per target: AGENTS.md section 17, harness/17-communication.md question section,
and auto-build skill duplication sentence. Necessary decision/version/evidence records accompany them.
No dependencies, app/runtime/data changes, run steering, upload or unrelated rule upgrade.
Current MealMind record reports synthetic preview only. Candidate rule copies are isolated under
ignored .local/question-persistence with exact originals and before/after hashes; no runtime invoked.
Baseline: bare maintenance branch at6833563, MealMind main at4c1433a. Preserve concurrent reporting
proposal/STATE in bare harness and backend-foundation STATE in MealMind. Existing DB-040/103 short
confirmation is retained; changed skill hashes require this narrow merge, not old-file replacement.

1. Record exact approval locally in DB-039 and MealMind's next unused decision DB-104.
2. Independently review isolated candidates and eight SPEC scenarios; resolve findings within scope.
3. Recheck bytes before installation; install only reviewed rules and factual records.
4. Verify exact candidate bytes, unaffected sections, links, diff whitespace and preserved product work.
5. Record report, checkpoint only named files in each repository, verify local commits. No push:
   DB-039 explicitly excludes uploads. Actual desktop persistence remains unverified.
