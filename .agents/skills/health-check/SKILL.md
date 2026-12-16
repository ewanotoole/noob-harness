---
name: health-check
description: Give a detailed, read-only project health review when asked whether delivery is on track, aligned and documented. Use for a traffic-light report across milestones, decisions, evidence and risks. Leave quick updates to status-report, opening the dashboard to show-dashboard and operational maintenance to maintenance-check.
---

# Project health report

Follow [session loading](../../../harness/LOADING.md) and the root rules directly. This is an auxiliary read-only review. Do not invoke status-report, start a server or follow up with maintenance. Deliver one report in chat. No edits, application tests, remote checks, fetch, scheduling or other actions. Use local Git with optional locks disabled. If the project is uninitialised, say so and record unknowns without inventing progress.

## Establish the evidence

- Start fresh from the current date, branch, revision and working changes. Compare the active milestone and task ledger with actual files, module evidence, approval limits, handover and pending brief. Follow open obligations across modules. Separate historical instructions from current ones.
- Trace the latest related decisions and any amendments through the requirements, design or contracts, planned checks and owner guidance. Look for contradictory promises, missing acceptance evidence and outstanding documentation requests. State the scope sampled. Check local references where useful. Count only what you checked and distinguish file existence, section targets and meaning.
- Compare recorded tests to the current candidate using relevant diffs or fingerprints. Attribute historical passes and owner observations. Check recovery receipts against local history, including exclusions and changes since recovery. A tracking branch may be stale. Separate source, private evidence and application data.
- Check dated holds, cleanup, due maintenance and owner gates against the report date. Keep exact deadlines and time zones. If a deadline passed without closure evidence, report verification overdue and actual state unknown. Never infer that deletion, payment or release occurred.

## Verify documentation navigation

Apply the [document matrix](../../../harness/05-records.md#required-document-treatments). Run [scoped record checks](../../../harness/RECORD_VALIDATION.md#navigation-checks) on the roadmap, requirements, testing strategy and active module records where available. If unavailable, inspect manually and report the gap. Compare STATUS and HANDOVER with the latest approvals and actual ledger. Follow the first current pointer and the previous evidence link. Check the index is first, covers the required subjects, and separates history from active work. Check [growth in the active reading path](../../../harness/05-records.md#keep-the-reading-path-short) separately from retained evidence. Report missing, displaced, incomplete or misleading navigation in section 3 with locations and consequences. Distinguish unconverted legacy records and intentional exemptions. Never infer readiness from valid links.

## Rate consistently

Rate each area against what is due at the current stage. Use a symbol **and** a word.

| Rating | Evidence rule |
|---|---|
| 🟢 Green | Current evidence supports the applicable expectations. |
| 🟡 Watch | A bounded concern needs follow-up but current progress can continue. |
| 🟠 Amber | A material gap, recovery exposure or approaching deadline needs action. |
| 🔴 Red | A required current gate is blocked, a duty is overdue or an urgent exposure is established. |
| ⚪ Unknown / Later | Say which applies. Evidence is insufficient, or the check belongs to a later stage. |

Use the most serious applicable finding for the overall verdict. If critical evidence is missing, explain the resulting risk. Avoid an overall green verdict when current health cannot be established. A planned future gate alone is no defect. Ratings describe project health and never change defect severity or authority.

## Report in this order

Open with project, review date, overall rating and a two-sentence verdict explaining the main reason and its effect on delivery. Surface urgent duties immediately. Keep the rest concise and link the evidence behind material claims.

1. **Health dashboard** — Table with area, rating and a specific reason. Cover vision, requirements, architecture, decisions, documentation, testing, security and privacy, recovery, delivery and release readiness.
2. **Where the project stands** — Show milestone steps and their evidenced states in a table, ledger progress, what can be tried and where, verified live use and the next owner checkpoint.
3. **Documentation and alignment** — Summarise the decisions reviewed and their practical effects in a table. Identify gaps, stale guidance and conflicts. Distinguish approved design, implementation, verification and acceptance.
4. **Issues requiring attention** — Rank by urgency and consequence. Give evidence, impact, responsible party if known, deadline and suggested disposition. Include recovery and verification gaps. Say when no material issue was found in scope.
5. **Delivery outlook** — Assess [progress by level](../../../harness/17-communication.md#descriptive-names-and-identifiers-in-summaries) and compare the chosen outcome with the best eligible alternative where the evidence permits. Flag repeated work leaving the same user result distant. Separate necessary gates from optional work. Only judge schedule against a current agreed baseline. Avoid inferring delay from decision counts or inventing completion percentages.
6. **Recommended next action** — Give one safe action, its skill and first gate. Explain any conflict with STATUS, pending decision or handover gap. State what was checked and what remains unverified. Stop after the recommendation and scope limits. Omit the routing card, model advice and fresh-chat reminder.
