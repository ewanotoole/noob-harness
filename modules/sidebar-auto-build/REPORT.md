# Module report — Sidebar Auto Build and bounded replanning

The installed rules now use a fresh sidebar chat per Auto Build activity, named by task/activity
without the project name. Subagents remain available for independent reviews. Oversized tasks
switch into planning and hand checked smaller tasks to fresh activity chats; one bounded planning
handoff is allowed if context is exhausted. Holds, approvals, cleanup and debugging limits remain.

## Verification and availability

Ready to try locally — installed harness instructions only. [STATE](STATE.md) records shared-file,
link/identity checks,14 static control scenarios and independent non-author review with no blockers.
No application checks or live Auto Build run was performed. No dependencies, services or costs added.
Product work and any current owner instructions are unchanged by this amendment.

## How you can check this yourself

1. Read [Auto Build](../../ORCHESTRATION_BOLT-ON.md): activation, titles and fresh sidebar chats.
2. Read [planning step3B](../../.agents/skills/build-next/references/planning.md#3b-refine-an-oversized-existing-task): safe decomposition and bounded handoff.
3. During a future explicitly requested and confirmed run, inspect named sidebar activities and
   their final cards. That observation is still needed to verify actual client behaviour.

No automatic run, product release, bare publication or archive/deletion happened. Changes are
locally recoverable; refreshed off-machine recovery is not claimed. See STATE for concurrent-work
and existing backup limitations. Returned to change-feature; no further implementation requested.
