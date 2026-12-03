# Module Report — subagent Auto Build amendment

3 December2026. Approved in [DB-036](../../docs/decisions/DB-036-subagent-auto-build.md).

**Build result:** Instruction amendment installed with independent review and static verification.
**Availability:** Ready to try locally through a separately invoked and confirmed Auto Build run. No live run was launched by this amendment; application availability is unchanged.

## What changed

Each permitted activity gets a fresh subagent with the routing card's exact supported model AND reasoning level. The explicit skill instruction uses a fresh context without parent-conversation inheritance. Unsupported settings/capacity pause rather than silently falling back. Parent settings remain unchanged. Short entry, safe replanning, approvals, attempt limits and owner stops remain.

Workers/reviewers send no routine progress messages to the parent. The parent reports required interventions, one activity-completion summary and only the minimum interim commentary required by the host. Client activity labels may remain visible. A human-gate turn can continue its same unfinished invocation; completed activities cannot be reused.

## How you can check this yourself

1. After separately deciding to start a run, invoke auto-build in the intended parent and review its fresh status report.
2. Confirm the bounded run when asked. Inspect the requested model/effort in the subagent launch and the distinct worker identity for each successive activity.
3. Expect one short completion summary and necessary questions, with no routine parent narration of every wait/test step. Host-required updates may still appear.
4. Missing/unsupported settings or unavailable fresh-worker capacity must produce a clear pause. Do not interpret static checks as proof of live enforcement or hidden effective model telemetry.

MealMind's prior T4c1a run remains stopped. This report is not a resume instruction or permission to reopen old archived chats.

## Verification and limits

Independent review cleared the rules and added records.40 staged files were installed after source-hash checks and byte-verified; scoped link, parity, preservation and whitespace checks passed. All12 instruction criteria have static/scenario evidence in [STATE](STATE.md). Live progression/model switching/capacity/interruption: Not run. Application tests: Not applicable. No dependencies or services added, no product source/data or runtime change.

Local checkpoints are complete. MealMind's private backup passed fresh recovery of699 exact files; the ignored receipt owns final closeout HEAD coverage. The bare harness is local-only because of its existing public-history privacy blocker. Full evidence is in STATE. Bare public-history privacy and MealMind original-history/ignored-evidence/runtime-data recovery gaps remain. Next action is owned by STATUS.md; change-feature return is complete.
