# Auto Build permission amendment — implementation plan

Single-session changed-feature handoff: change-feature -> build-next -> change-feature.
Authority: [DB-032](../../docs/decisions/DB-032-auto-build-permission.md); criteria: [SPEC](SPEC.md).
Scope: Auto Build skill/bolt-on, core and operating-model reminders, status-report, setup/prompts,
guide/changelog, project conventions and narrow factual approval/progress records. No runtime/code,
product contracts, dependency, private input or data changes. Existing sidebar design is retained.
Baseline: current 1.25 selective amendment; no operational app/data identified in current records.
Candidate files and hash-verified originals are separated in the maintenance workspace's ignored
.local/auto-build-permission; install only after whole-manifest original-hash recheck.
Check ABP-1–6 with stale-reference scan, local links/anchors, all skill identities, preservation diff,
scenario walkthrough and independent review. Run executable document checks; do not start a real
Auto Build run merely to test this amendment. No normal application baseline changed or required.
Recovery: preserve original bytes and tracked checkpoints; MealMind follows its existing private
main-only backup procedure; bare distribution publication remains separately constrained.
No dependencies or cost added. Record checks and return outcome in STATE/REPORT before closeout.

## Return
Installed and independently checked; returned to change-feature. STATE owns recovery and live-execution limitations.
