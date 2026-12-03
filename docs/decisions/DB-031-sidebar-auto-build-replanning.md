# Decision Brief — Sidebar Auto Build and bounded replanning

- **Decision ID:** DB-031
- **Type:** Change request; permission request
- **Date:** 2026-12-03
- **Status:** Approved

## 1. Decision required
Apply the reviewed sidebar-chat orchestration and oversized-task replanning amendment to both
harnesses, with activity titles omitting the project name. Trigger: AGENTS section 10(11).

## 2. Why now
The owner requested auditable fresh chats and automatic engineering replanning instead of an
unnecessary human pause. Existing rules require subagent progression and do not explicitly route
an oversized existing ledger task into planning. Current-session approval below covers this change.

## 3. Recommendation
Install Auto Build 1.11 and the selective harness 1.25 amendment, retaining independent review
subagents, owner controls and bounded progress safeguards. Technical scope: [SPEC](../../modules/sidebar-auto-build/SPEC.md).

## 4. Alternatives / consequence of declining
Keeping the current procedure retains subagent activities and the ambiguous sizing route.
Sidebar-only improves visibility but leaves that ambiguity. The owner approved the combined change.

## 5. Responsibilities and cost
More visible chats and a planning checkpoint when needed; existing agent usage only. No new service,
account, spending limit or data destination. The owner still answers actual approval gates.

## 6. Risks and reversibility
Instruction checks do not prove live orchestration reliability. Preserve originals and checked local
Git history. If this recommendation turns out to be wrong, stop Auto Build and restore reviewed
rules through a recoverable amendment; preserve all completed work, evidence and approvals.

## 7. How you'll know it worked
Named fresh sidebar activities, safe checked decomposition and fresh implementation handoff;
holds/gates and no-progress limits still stop work. Static scenarios now; live run only on request.

## 8. Authority and exclusions
Apply and verify these operating rules in both named repositories. No activation/resumption,
product work, review-model changes, deployment, new backup destination or cleanup of old evidence.
Titles are `<task ID> · <activity>` or activity alone, never prefixed with the project name.

## 9. Technical annex
[Implementation plan](../../modules/sidebar-auto-build/IMPLEMENTATION_PLAN.md); [evidence](../../modules/sidebar-auto-build/STATE.md).

## 10. Owner response
2026-12-03, verbatim:
> Ok lets implement these changes to the current project harness as well as the bare harness here - [redacted: personal machine path]

Redactions: personal machine path only; approval wording and scope preserved. Interpretation: approves the preceding reviewed six-part amendment in both
harnesses with the title adjustment; does not activate Auto Build or release any existing hold.
Recorded directly from explicit approval of the reviewed proposal; no duplicate approval requested.

**Superseded in part:** [DB-032](DB-032-auto-build-permission.md) removes only the separate Auto Build adoption requirement and updates routing/reminder wording. Historical approvals, run boundaries, holds and all other exclusions remain; this pointer does not restart any run.

**Superseded in part:** [DB-036](DB-036-subagent-auto-build.md) replaces sidebar progression/default model settings with fresh subagents and routing-card model/effort. Bounded replanning, gates, historical approvals and other exclusions remain. No run is activated.
