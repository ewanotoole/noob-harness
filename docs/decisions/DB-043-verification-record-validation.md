# Decision Brief — Verification quality and record validation

DB-043 · Change request · 4 December 2026 · Approved

## Decision and reason
Section 10(11) applies. The owner explicitly requested installation after reviewing the
comparison recommendation and the practical explanation of read-only validation; no duplicate
approval is required. Apply verification-quality and record-validation improvements to both named
installations. [Specification](../../modules/record-validation/SPEC.md) owns exact checks.

## Recommendation and alternatives
Strengthen existing checks and add a small read-only local checker plus semantic review.
Retaining manual-only checking would avoid maintaining a script but leave repeatable omissions
harder to catch. A database/runtime replacement is unnecessary and outside this approval.

## Costs, risks and recovery
No new service, package dependency or monetary commitment. Python is required only for the
optional mechanical tool; unavailable tooling requires equivalent review with limitations stated.
False positives and legacy formats require human/agent interpretation. If this recommendation
turns out to be wrong, restore the preserved rules/tool through a reviewed amendment. Existing
Git and hash-checked originals preserve recovery; off-machine coverage is reported separately.

## How the owner will know
Broken references and structured task/evidence gaps produce actionable findings; synthetic tests
prove detection and read-only behaviour. Meaning, approval and actual behaviour still need review.

## Scope
Rules, existing templates/skill references, checker/tests and evidence; selective MealMind merge
after a safe paused boundary. No product/source/runtime/data change, new service, spending,
automatic resume, release, privacy relaxation or new backup destination/permission. Other GSD
ideas (runtime contract, orchestration engine, database, parallel work) are deferred.

## Owner response
Verbatim with personal installation path redacted:
> Lets build these recommendations into bare noob-harness and the MealMind installation - [local installation path redacted]

Understanding: authorises the two recommendations just explained and their installation in both
copies, retaining existing controls. The later transition answer is verbatim:
> Coordinate a pause at the next safe boundary, then install

This authorises pause coordination and safe installation, not automatic resume.
