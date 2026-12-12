# Astra pin replacement — single-session handoff

Origin: `change-feature`; execute through `build-next`, return to owner direction.
Authority: [Exact replacement request, DB-057](../../docs/decisions/DB-057-astra-model-pin.md); MealMind records the same instruction as DB-126.

Outcome: current model references use GPT-6.3 Astra and `gpt-6.3-astra`; all reasoning levels remain unchanged.

Scope: both model-selection policies, prompt guides, Auto Build mapping tables and skills; MealMind's two current model-guidance/Auto Build specifications. Source revision and selective installation records accompany the change. Archived decisions, historical reports/execution evidence and older changelog entries remain historical.

Checks: compare each of the ten guidance files against the exact expected substitutions plus a separately dated tool-availability paragraph; reject old names/IDs in those current files; preserve reasoning/gates, product files and MealMind STATUS/HANDOVER; check whitespace and links; independent review.

Runtime/data: documentation only; no operational application/data identified in entry records. No runtime, tests, provider calls, product implementation or Auto Build dispatch. MealMind remains paused.

Recovery: entry Git commits preserve tracked originals; verified temporary byte originals also retained. Focused local commits only. No upload or new off-machine coverage; outgoing authority review remains necessary before a later backup.

Result: [Report](MODEL_PIN_REPORT.md); evidence in [STATE](STATE.md#astra-pin-replacement--12-december-2026).
