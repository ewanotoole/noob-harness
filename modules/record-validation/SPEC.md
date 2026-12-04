# Verification quality and record validation

Approved outcome: apply the reviewed verification-quality and read-only record-validation
recommendations to the bare harness and MealMind. Authority: [DB-043](../../docs/decisions/DB-043-verification-record-validation.md).
This is a harness amendment, not MealMind product work or a GSD installation.

## Acceptance criteria

- RV1: Task checks state the failure they detect; completion evidence identifies the tested
  candidate and relevant environment. Changed inputs require a relevance assessment and affected
  checks, never an automatic reuse of stale evidence or gratuitous full reruns.
- RV2: A dependency-free local Python checker reads only explicitly selected records, reports
  file/line, finding, evidence and correction guidance, and writes nothing. No shell, network,
  installs, project commands, automatic repairs or private-directory traversal.
- RV3: Mechanical checks cover supported local Markdown references/anchors, duplicate/unknown
  task dependencies and cycles, blank criterion mappings, Done rows lacking evidence links,
  and optional explicit source-fingerprint evidence. Unsupported/legacy formats are disclosed
  for semantic review, never silently certified or converted.
- RV4: Agent review reconciles prose/status/approval meaning and evidence sufficiency. Mechanical
  success never certifies approval, behaviour, full freshness, release or overall consistency.
  Read-only reviews remain read-only; authorised closeout may correct facts within scope.
- RV5: Synthetic regression fixtures prove positive, negative, malformed and boundary cases;
  CLI exit codes distinguish findings from incomplete inspection. Existing safeguards remain.
- RV6: Selective installation preserves MealMind adaptations, current product work, approvals,
  cumulative histories, backup restrictions and hold. Install only after safe pause reconciliation.

## Design and boundaries

Existing plan tables remain authoritative. Recognise tables with ID, Status and Depends on;
Criteria advanced and Evidence are supported columns. Evidence links may stay in STATE via a
table link; do not infer proof from a mere ID mention. Optional `harness-evidence` JSON comments
in STATE record files and SHA256 values as verification evidence, not a second task database.
No compulsory legacy conversion. Missing structured coverage is reported as a limitation.
Common inline/reference Markdown links and heading anchors are supported, not all CommonMark.
Archived links and template examples are classified by the reviewing agent, not rewritten.

## Owner check

Run the documented checker against selected records. A deliberately missing linked file should
produce its source location and correction guidance; a clean synthetic example should have no
mechanical findings while still explicitly requiring semantic review.
