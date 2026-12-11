# Inherited prerequisites — approved clarification

Approved and implemented, 11 December 2026. Origin: change-feature. [Decision DB-054](../../docs/decisions/DB-054-inherited-prerequisites.md) records approval, explicitly extended to MealMind. The policy text below is the installed specification.

## Problem and scope

Current verification proportionality evaluates exposure and evidence while preserving approved checks. Workflow simplification can consequently retain prerequisites from an earlier operating model without reassessing their present value. The MealMind attended route retained closed signup and reset-session policy while removing unused executor assurance. This is evidence of a planning weakness, not proof that all inherited controls are unnecessary.

This amendment makes that assessment explicit within existing proportionality reviews. It does not require a retrospective audit of every approval on each task or reopen completed coverage merely because a chat/reviewer changes. The initial proposal covered source development; the recorded approval explicitly extended installation to MealMind. Further application adoption requires its own compatibility assessment and authority.

## Installed policy wording

Installed under harness/13-debugging.md, Verification proportionality, alongside the existing duty to preserve approved checks:

> A proportionality review, including simplification or replacement of an execution route, must reassess material inherited prerequisites as well as test volume and tooling. Examine setup conditions, safeguards, acceptance gates and recovery requirements carried from the earlier approach. Identify each condition's authoritative source, the behaviour or invariant it protects, and whether its original assumptions and credible consequence of omission still apply to the actual candidate, data, exposure, attendance and recovery route. Approved status establishes authority, not continuing proportionality.
>
> Before investing further work solely to satisfy a questionable prerequisite, recommend retention, simpler equivalent evidence within existing authority, or an amendment/removal/deferral through the existing approval procedure. Explain the present consequence and any later-use trigger. Retain protections with credible consequences; rarity alone does not justify removal. Reassessment grants no waiver: binding criteria, explicit approval conditions and applicable security, privacy, data-integrity and release obligations remain in force until validly amended. Investigate technical uncertainty safely; do not ask the owner to solve it.
>
> Keep a concise rationale in the existing task/change assessment or STATE, proportionate to the material conditions affected. No new record type, routine historical audit, automatic approval checkpoint or repeated review of unaffected conditions is required. Use the existing approval procedure only when the proposed disposition changes binding scope, criteria or permissions or otherwise meets an approval trigger.

## Affected consumers and implementation boundary

Canonical rule: harness/13-debugging.md. Add short pointers in harness/08-modules.md's effort checkpoint and harness/09-completion.md's assurance-before-broader-use where needed to expose this duty during reassessment. Inspect AGENTS.md's existing proportionality pointer, relevant build-next/change-feature procedures and the implementation-plan verification-contract template; change only consumers that need a pointer or compact inherited-condition prompt. Preserve one authoritative policy rather than duplicating wording. Update source version/changelog consistently after approval; no version change during preparation.

No application code/data/contracts, dependency changes, new review infrastructure, old decision rewrites, new automatic delegation or publication. Existing source originals are recoverable in Git. Implementation must preserve concurrent edits and review actual affected files before mutation. Return to change-feature after the bounded source change; MealMind installation is covered by the explicit approval extension; further installations remain separate.

## Observable acceptance and verification

- Disposable attended schema capture: assess signup closure/reset-session requirements against no intentional users/sessions, brief exposure and exact cleanup; recommend an amendment if unjustified rather than doing hardening work first. Do not assert that an unshared public endpoint makes external traffic impossible.
- Operational or real-data route: retain controls protecting credible access/data consequences; no blanket prototype/free-tier exemption.
- Binding approval condition: propose a supported amendment but hold the affected action pending approval. Equivalent evidence cannot silently replace an explicitly required method.
- Routine bounded task/unaffected prior coverage: no full historical audit or new decision merely because this clarification exists.

Use focused semantic scenario review and changed-reference/anchor checks; inspect existing harness checks before choosing applicable ones. No application tests, live provider requests, large fault matrices or orchestration experiment. Record actual checks and review limits in existing STATE. Static scenarios establish document consistency, not reliable agent behaviour in every future session.
