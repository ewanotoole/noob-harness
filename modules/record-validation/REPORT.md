# Verification quality and record validation

The harness now asks what failure each material check detects and identifies the version tested.
The local checker reports broken references, supported task/dependency/evidence gaps and changed
fingerprinted inputs. It never edits records. Semantic review remains responsible for prose,
approval meaning and evidence sufficiency; legacy records need no bulk conversion.

## How you can check this yourself

1. Ask the agent: "Check the affected project records for drift; don't repair anything."
2. Expect file/line, finding, supporting evidence and recommended correction, plus coverage limits.
3. In a terminal, the safe local example is:
   `python -B harness/validate_records.py --root . modules/record-validation/SPEC.md modules/record-validation/IMPLEMENTATION_PLAN.md`.
4. The synthetic tool tests are:
   `python -B -m unittest discover -s harness/tests -p test_validate_records.py`.

Observed tests:19 pass,1 Windows symlink fixture skipped. Independent review passes after fixes.
[STATE](STATE.md) owns exact evidence, installation/recovery status and limitations.
Availability: Ready to try locally. No application release, owner trial, new dependency/service,
automatic repair, model change or Auto Build resumption. MealMind remains held until owner resume.
The owner does not need to maintain another record or approve routine factual corrections twice.
