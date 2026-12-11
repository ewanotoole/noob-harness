# Decision Brief — Reassess inherited prerequisites

- **Decision ID:** DB-054
- **Brief type / presentation:** Change request / Permission request
- **Date:** 2026-12-11
- **Status:** Approved
- **Related work:** Proportionate verification harness clarification

## 1. Decision required

Approve a targeted clarification: proportionality reviews must reassess inherited prerequisites as well as test volume and tooling. Changing harness operating rules requires approval under AGENTS.md section 10(11). The owner's present request authorises preparation only.

## 2. Why this is needed now

MealMind's simpler, attended API-description check retained mandatory signup closure and password-reset settings from its earlier discovery route. Agents pursued those conditions before questioning their value for an empty disposable target. The existing proportionate-verification amendment, decision DB-052, requires risk-based checks but does not explicitly require reassessment of inherited conditions. Its approval does not cover this new wording.

## 3. Recommendation

During a proportionality review or workflow simplification, examine inherited setup conditions, safeguards, acceptance gates and recovery requirements. For each material prerequisite, identify its authority, purpose, present exposure and consequence of omission. Recommend retaining it, using simpler equivalent evidence, or amending/deferring it through the existing approval procedure. Do this before investing further work merely to satisfy a questionable condition.

Keep the assessment concise in existing records. Approval status establishes authority; it does not by itself establish that a condition remains proportionate.

## 4. Consequence of declining

The existing rules remain usable, but agents must infer this application themselves. No broader process redesign is proposed: the gap is narrow and existing risk and approval procedures supply the rest.

## 5. Costs and responsibilities

Estimated implementation and focused review: 1–2 engineering hours, with uncertainty. No service spend, dependencies or new accounts. Agents perform the assessment; the owner decides only amendments that already require approval. No new recurring report or approval gate.

## 6. Risks and reversibility

Agents could mistake reassessment for permission to weaken safeguards. The wording expressly preserves binding conditions, security/data obligations and release gates until validly amended. **If this recommendation turns out to be wrong**, revise it through the existing change procedure, retaining previous wording and evidence in Git. Document checks cannot guarantee live agent compliance.

## 7. How you'll know it worked

A disposable schema-capture example prompts a justified recommendation about inherited signup/reset conditions before hardening work. A real-data example retains necessary protection. An approved condition remains binding until amended, and routine work gains no blanket historical audit.

## 8. What your approval authorises

Implement and verify this clarification in the reusable source harness, with affected references/templates, version notes and a recoverable local checkpoint. The [engineering annex](../../modules/proportionate-verification/INHERITED_PREREQUISITES.md) defines the scope and wording. No MealMind installation or product/approval changes, provider actions, Auto Build run, publication or remote transfer are included.

## 9. Engineering annex

[Proposed wording, impact and checks](../../modules/proportionate-verification/INHERITED_PREREQUISITES.md). Previous completed decision: [Clean starter publication (DB-053)](DB-053-clean-starter-upload.md).

## 10. Your response

Requested response: **Approve DB-054**, request changes, or decline.

Owner request, preserved verbatim; redactions: None:
> Can you prepare a decision brief for that targeted clarification, so proportionality reviews also reassess inherited prerequisites rather than just test volume and tooling?

Approval response: None recorded. Preparation is authorised; rule changes remain pending.

## Approval — 11 December 2026

> Approve DB-054. Please implement the clarification in noob-harness and MealMind and run the focused checks.

Redactions: None. Approves implementation and focused checks in both repositories, explicitly extending section 8 to selective MealMind installation. Product conditions, live actions and publication remain outside scope.
