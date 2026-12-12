# Astra model-pin replacement — DB-057

Change request · Approved by explicit replacement instruction · 12 December 2026 · Harness 1.48 (selective in MealMind)

## 1. Decision and authority
Apply the owner-specified GPT-6 Astra → GPT-6.3 Astra replacement in current guidance for both repositories. Section 10(11) applies; the exact replacement and both targets are explicitly authorised by the request below. No second approval requested for that same scope.

## 2. Why now
The owner changed the pinned Astra version. Historical approvals and actual past execution evidence retain their original wording.

## 3. Bounded outcome
Update display names and `gpt-6-astra` → `gpt-6.3-astra` mappings in model selection, prompts, Auto Build skill/bolt-on and applicable current specifications. Preserve Sol and all reasoning levels, fallbacks, gates and ranking.

## 4. Alternatives
No competing model selection is proposed: the owner specified the exact replacement. Declining would retain the old pin.

## 5. Cost and responsibilities
No dependencies, purchases, services or transfers. Future confirmed model-selected runs use the new pin under existing limits; availability is checked before dispatch. No run starts here.

## 6. Risk and recovery
Unsupported settings must still pause dispatch. Current delegate-tool metadata lists `gpt-6.3-astra` with medium/xhigh/max; owner picker availability remains unverified. If this recommendation turns out to be wrong, selectively restore the changed paths from Git or the verified byte originals. Local recovery is not off-machine backup.

## 7. Observable checks
No old Astra names/IDs in current executable guidance; model mappings match; reasoning text and protected files remain unchanged. Focused diff/preservation checks and independent review; no product test or live launch needed for this documentation-only update.

## 8. Boundaries and response
No product/runtime/data, spending, access, release, backup destination, archived approval text or past execution changes. MealMind's safe pause remains binding.

Owner instruction, verbatim (no redactions):

> Can you replace all model references to GPT 6 Astra with GPT 6.3 Astra? Reasoning levels can stay the same. Apply to noob-harness and MealMind

Interpretation: explicit permission for this exact model-version replacement in both repositories; no other model or reasoning changes.
