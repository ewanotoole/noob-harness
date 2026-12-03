# Decision Brief — Subagent Auto Build with model adherence

- **Decision ID:** DB-036
- **Type:** Change request; permission request
- **Date:** 2026-12-03
- **Status:** Approved

## 1. Decision required

Approve the scoped amendment below for the bare harness and MealMind: fresh subagents for Auto Build activities, automatic routing-card model and reasoning selection, and minimal activity commentary. AGENTS section 10(11) requires approval before changing operating rules. Your request authorises preparing this proposal; it does not start a run.

## 2. Why now

The sidebar amendment replaced the original automatic model selection with configured defaults. The current subagent tool allows overrides explicitly instructed by the user or applicable skill; the sidebar creation tool requires a specific owner model request. DB-031 and MealMind DB-095 describe the installed sidebar rules. This proposal explicitly supersedes those execution/settings rules while preserving later improvements.

## 3. Recommendation

Use one fresh subagent per activity, automatically passing the routing card's exact supported model and reasoning level. Preserve the existing lookup: GPT-6.1 Sol Medium; GPT-6 Astra Medium, Extra High, or Max only under its existing gates. The approved Auto Build skill will explicitly instruct those overrides. The parent model remains owner-selected. Missing, contradictory or unsupported settings pause the run; there is no silent default or substitute.

Keep the fresh status report and one run confirmation, which explicitly covers sequential subagents, card-based settings and necessary control messages. No separate adoption brief or routine per-activity model approval is added where current tools permit the approved skill instruction.

## 4. Trade-off and alternative

You lose separate sidebar activity chats and their visible completion list. Retaining sidebar chats remains possible, but cannot deliver the same automatic selection under current creation-tool instructions. The recommended change follows your preference for model adherence. Finite subagent capacity may still require a pause; completed workers cannot be reused for new activities.

## 5. Commentary and responsibilities

Workers and reviewers send no routine progress messages to the parent. The parent reports required questions, blockers and control changes promptly, plus one short completion summary. Host-required interim updates use the minimum permitted cadence. Tool activity labels may remain visible. Existing agent usage applies; no new service, spending or data destination is proposed.

## 6. Risks and reversal

Fresh model-selected workers cannot inherit the parent's conversation with the current tool, so each receives project/run context and loads the authoritative records. Live capacity, settings enforcement and interruption need observed evidence. If this recommendation turns out to be wrong, stop progression and restore reviewed rules from preserved Git versions without discarding activity history.

## 7. How you'll know it worked

Scenario checks cover different model/effort pairs, unavailable settings, fresh worker identity, human pauses, capacity exhaustion, interrupted work and quiet reporting. A later owner-invoked run must show requested settings and observed results separately; static review alone cannot prove live enforcement.

## 8. What approval authorises

Prepare, independently review and selectively install the amendment in both harnesses, with focused consistency checks, preserved originals, scoped local checkpoints and factual records. Retain short worker entry, bounded replanning, safeguards and project adaptations. Install MealMind's execution-rule changes only after its current sidebar activity and parent have safely ended or an owner-authorised transition has been reconciled. Preserve the current stop after T4c1a.

Approval does not activate a run, message/interrupt/retune existing activities, reopen archived chats, change product work, expand backup permission, publish, or erase approvals/history. The next Auto Build run requires a fresh report and confirmation.

## 9. Engineering detail

[Proposed specification and checks](../../modules/auto-build-subagents/SPEC.md); [preparation evidence and remaining limits](../../modules/auto-build-subagents/STATE.md). Proposed versions: Auto Build 1.15 / harness 1.30, selective in MealMind. Prior approved decision: DB-035.

## 10. Owner response

3 December 2026, owner response verbatim (no redactions):

> Approve

Interpretation: approves this DB-036 proposal and its linked specification for both harnesses, within
section 8's boundaries; does not activate or resume Auto Build or authorise live control messages.
