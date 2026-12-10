# Decision Brief — Auto Build context boundary stop

- **Decision ID:** DB-047
- **Brief type:** Change request
- **Presentation:** Permission request
- **Date:** 2026-12-10
- **Status:** Approved — conditional on checks before implementation/activation
- **Related work:** Auto Build dispatch and safe run closeout

## 1. Decision required

Approve a parent-context check before every Auto Build progression-worker launch, with an editable initial threshold of 75%, and a distinct stop card directing restart in a fresh chat. AGENTS.md section 10(11) gates changes to harness operating rules.

## 2. Why this is needed now

Current Auto Build has no token-based dispatch gate. The owner requested an editable percentage of the current context window and a routing-card-style stop explanation. Earlier discussion assessed the design but did not approve this operating-rule amendment; no existing approval covers the new gate.

## 3. Recommendation

Keep the percentage in PROJECT_RULES.md. A dependency-free local reader checks the parent session's latest reported usage and window before the first worker and after completed activity closeout, before the next launch. At or above the threshold, preserve resumption evidence and end the run. Missing or untrustworthy telemetry blocks dispatch. See the [design and example card](../maintenance/auto-build-context-stop.md).

## 4. Consequence of declining

Auto Build retains its current behaviour. No competing approach is proposed because this implements the owner's chosen boundary check without continuous monitoring or interrupting workers.

## 5. What it means for you

Edit one percentage setting when desired. No new account, external service, paid dependency or data destination is needed. The reader returns numeric telemetry and identity only, never transcript contents. Local log-format changes may require maintenance.

## 6. Risks and reversibility

The reading is a snapshot; 75% of the reported window does not guarantee stopping before compaction. One long activity can cross the limit before the next boundary. Invalid readings block dispatch. If this recommendation turns out to be wrong, preserve saved work and revert the scoped change through reviewed Git history without discarding user changes or resetting attempts.

## 7. How you'll know it worked

Synthetic checks cover below/equal/above threshold, changed window/percentage, invalid settings, wrong/missing telemetry, preserved holds and no duplicate launch. The stop card explains measured usage, window, threshold, saved next action and fresh-chat restart. Synthetic evidence is distinguished from live verification.

## 8. What your approval authorises

Implement and validate the bounded reader, setting, dispatch rule, stop card, associated documentation/version updates and local recovery evidence in this harness repository. This excludes installation into MealMind or other established projects, altering live runs, external transfers, release, continuous monitoring, automatic chat creation and worker interruption. A live Auto Build trial still requires its own invocation and run confirmation.

## 9. Technical annex

- [Auto Build context boundary stop design](../maintenance/auto-build-context-stop.md)

## 10. Your response

**Requested response:** Approve DB-047, request changes, or decline.

**User response history (2026-12-10):** “Happy to accept, but will we run checks to see if this will work, before implementation? can we use a value much lower than 75% to confirm it'll work”

**Redactions:** None.

**Agent's understanding:** The owner accepts DB-047 with pre-implementation feasibility checks using a lower temporary threshold; verify the candidate before activating rules and retain 75% as the normal editable default. No live trial or other-project installation is authorised.

**Recorded:** 2026-12-10, conditional acceptance; preliminary comparison checks passed at a temporary 1%, but snapshot freshness correlation must be established before activating the dispatch rule. See module STATE evidence.
