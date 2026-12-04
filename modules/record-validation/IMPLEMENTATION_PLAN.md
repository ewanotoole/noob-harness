# Implementation plan — Verification quality and record validation

- Origin: change-feature; approved [DB-043](../../docs/decisions/DB-043-verification-record-validation.md).
- Outcome/criteria: [SPEC](SPEC.md), RV1–RV6. Single-session bounded harness amendment.
- Return: change-feature owner report; no product/release handoff.
- Bare entry: maintenance/privacy-cleanup-20261203, 3ee6ddc, clean.
- MealMind: main, concurrent backend-foundation STATE edit and active Auto Build observed.
  Candidate prepared separately; installation waits for owner-authorised safe pause and fresh
  Git/hash comparison. No application/runtime/data writes; existing synthetic-only status retained.
- Scope: harness policies 05/09/16, build-next work/completion/task references, implementation-plan
  template, new harness validator documentation/tool/tests, versions and narrowly scoped records.
  Preserve installed archive-policy differences and all product, run and backup controls.
- Recovery: original bytes/hash manifest in ignored local recovery; reviewed local commits.
  Existing backup procedures apply separately; no upload inferred from installation request.
- No dependencies added. Python standard library only; no application tests/services needed.
- Existing attempts: new amendment, no prior correction history. Preserve all product histories.

## Steps and checks named before implementation

1. Record scope; preserve originals; create checker and synthetic fixtures (RV2/3/5).
2. Amend reusable rules/templates and check failure sensitivity/source evidence (RV1/4).
3. Run `python -B -m unittest discover -s harness/tests -p test_validate_records.py`.
   Missing references, unsupported formats, dependency errors, stale evidence, unsafe paths and
   mutation must fail their respective assertions; clean fixture must pass.
4. Run `python -B harness/validate_records.py --root . modules/record-validation/SPEC.md
   modules/record-validation/IMPLEMENTATION_PLAN.md`; inspect findings and semantic boundaries.
5. Independent review, selective MealMind candidate/installation checks and protected-content
   comparison (RV6), evidence/report/checkpoint with honest recovery limits.

## Return result

Verification/record checks implemented, independently reviewed and selectively installed in MealMind.
Ready to try locally; [STATE](STATE.md) and [REPORT](REPORT.md) own evidence, owner checks and recovery
limits. Return to change-feature; no product/release action. MealMind remains explicitly held.
