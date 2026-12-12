# Astra model-pin replacement

Current guidance in noob-harness and MealMind now uses **GPT-6.3 Astra** / `gpt-6.3-astra`. Reasoning levels and Sol remain unchanged. Harness revision 1.48; selective MealMind amendment. Auto Build workflow remains version 1.23.

The ten current guidance/specification files passed exact expected-diff checks. Independent review passed after correcting two inserted MealMind line endings. Archived approvals, historical execution evidence and product/pause records are preserved. [Evidence](STATE.md#astra-pin-replacement--12-december-2026).

## How you can check this yourself

Read the [model lookup](../../harness/18-model-selection.md#session-lookup) and [Auto Build mapping](../../ORCHESTRATION_BOLT-ON.md#model-and-reasoning-adherence), then their MealMind counterparts. Astra rows use the new version with their previous Medium, Extra High or Max effort. Sol rows retain their previous model and effort.

No application test suite or live model launch ran: the change affects guidance and mapping text only. Current delegate metadata confirms the new identifier and required efforts; owner picker availability is unverified. No new dependencies, service, purchase, release or run activation. MealMind remains paused and its existing synthetic-preview availability is unchanged. Local checkpoints only; no new off-machine backup.
