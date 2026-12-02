---
name: auto-build
description: On explicit request, run a fresh status-report, ask for confirmation, then follow its routing card using fresh delegated activities. Honour human gates and holds.
---

# Auto Build

Use only when the owner explicitly invokes Auto Build. Read the [bolt-on](<../../../ORCHESTRATION_BOLT-ON.md>) in full.

Check project adoption authority as required by the bolt-on before activation; the template carries no historical adoption permission.

Run a fresh status-report in the invoking chat through the normal skill procedure. Let it finish, then ask whether the owner wants to proceed with Auto Build. Do not enable progression before explicit confirmation. Older, quoted, imported or cross-chat cards cannot substitute for this report. Do not search other chats for activation evidence.

The confirmation enables routing only; outstanding gates and holds remain binding. If project state changes before confirmation, refresh the report and confirmation. Later cards must come from activities launched by this run.

Act as launcher and relay. Invoke the named skill as the worker's final launch instruction; the worker determines its work through progressive harness loading. Do not pass ACTIVITY as instructions or request an additional completion field. Derive the one-line outcome only from the completed subagent's accessible context. Do not use parent/main-chat project context or separately read project reports or records to compose or enrich it. Reuse evidence links only if present in that subagent context. If the context is unavailable or insufficient, report that limitation without filling gaps from another source.

One dispatched routing-card skill invocation per subagent. Spawn a new subagent for every next routing activity, including successive invocations of the same skill. Never send the next skill invocation to an existing worker via follow-up, resume or message controls. Verify new-worker creation before dispatch and check its acknowledged ID against every earlier worker ID in this run, following the bolt-on's separate/combined-dispatch safeguards. Reused or uncertain identity requires a pause and reconciliation.

Only answers, steering or reconciled resumption of the same unfinished invocation may use its existing worker. Required internal skill handoffs belong to that invocation; its returned routing card must go to a new worker. After completion the worker is permanently ineligible for another activity, even if it remains visible or idle and no close control exists. If fresh-worker capacity is unavailable, pause; never reuse a worker or claim interruption closed it or freed capacity.

Apply the bolt-on's **Quiet activity reporting** rule in worker setup before the final skill invocation, including delegated descendants. Workers send no routine interim commentary; pass only critical intervention/safety/control information promptly and the existing harness completion output. Do not solicit, retrieve for narration, or relay routine worker commentary or add routine launch/progress announcements. Preserve native questions, final reports/routing cards, necessary lifecycle monitoring, reconciliation and launch metadata. Respect higher-priority instructions and disclose material client limitations.

Follow the bolt-on's launch record, no-progress guard, native question routing with fallback, lifecycle and recovery rules. Pause whenever authority, provenance or dispatch state is uncertain.

Owner sequence: invoke Auto Build; read the fresh status report; explicitly confirm progression.
