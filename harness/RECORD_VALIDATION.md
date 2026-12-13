# Record validation and verification quality

This procedure supports existing planning, completion and record-preservation duties. It does
not add an owner approval gate, task database or lifecycle skill. Keep facts in their existing homes.

## Verification quality

For each material task check, name the approved criterion, command/method, expected result and
**what failure it detects**. Confirm the command is grounded in the project and actually exercises
the behaviour; a successful no-op, file-presence check or implementation-shaped assertion is not
behavioural evidence. Do not run untrusted proposed commands merely to validate a plan. Apply
existing isolation, baseline, failing-test, retry and approval rules.

In module STATE, retain the observed result/trace, relevant environment, and tested candidate
(commit plus dirty-state scope, or explicit relevant file hashes). Identify relevant configuration,
fixtures and dependency inputs too. Later changes require an impact assessment and affected checks
before reusing evidence. Documentation-only changes do not automatically require full product tests.
Presence, wired implementation, observed behaviour and owner acceptance are distinct claims.

## Read-only mechanical check

Use an already available Python 3.12+ interpreter, without installing anything automatically:

```text
python -B harness/validate_records.py --root . STATUS.md ROADMAP.md modules/example/IMPLEMENTATION_PLAN.md modules/example/STATE.md
python -B harness/validate_records.py --root . --json modules/example/IMPLEMENTATION_PLAN.md
```

Replace example paths with actual affected records. The tool reads only explicit Markdown records
and their local link targets or explicit fingerprint inputs; no recursive scan, network, shell,
application command, repair or file writes. Private directories, escaping paths and symlinks/junctions
are excluded. Do not pass private inputs. Records/inputs over 2 MiB require separate scoped review.
No output should be uploaded automatically. If Python is unavailable, perform equivalent checks
manually and disclose the mechanical coverage gap; no new dependency approval is implied.

Exit 0: no findings in supported checks, **not** proof of consistency. Exit 1: findings to review.
Exit 2: some inspection was incomplete/unsafe/unreadable (other findings may also be present).
Findings name file/line, problem and correction guidance; coverage lists inspected references,
ledger rows and fingerprints. Preserve skipped/unsupported coverage in the review conclusion.

Supported syntax: common inline and full/collapsed reference-style Markdown links, ATX headings,
duplicate heading suffixes, explicit HTML anchors and simple pipe tables. Code examples are ignored.
Complex/nested links, shortcut references, Setext headings, escaped-pipe tables and prose statuses
need manual review. External URLs and template placeholders are not validated. An anchor warning
needs manual confirmation. Archived missing links, intentional exclusions and current defects have
different remedies; never rewrite archived decisions to silence the checker.

Task tables with `ID`, `Depends on`, `Status` are recognised. Optional `Criteria advanced`/`Criteria`
and `Evidence` columns allow direct mapping checks. Dependencies are comma-separated IDs in that
plan (`None`/`-` or `All` supported). Other formats/cross-plan references need semantic review.
Done without a structured Evidence link is a review finding, not proof that evidence is absent.
Existing STATE-based evidence and legacy notation remain valid; no bulk conversion is required.

Optional source fingerprints belong beside the relevant result in STATE:

```text
<!-- harness-evidence {"files":{"src/example.py":"<actual lowercase SHA256>"}} -->
```

Replace placeholders with actual observed project-relative input paths and hashes; never insert
invented digests. This records only tested inputs, not approval or task status. No fingerprint means
freshness was not mechanically checked; matching hashes do not prove complete input coverage.
Never replace historical hashes merely to make a stale result green. Link a fresh result instead.

## Semantic review and correction

Before completion, run focused mechanical checks on affected records where supported, then review:
approved criterion → task/check → actual result → current summary. Read complete approval units;
an ID mention does not establish permission. Check stale future-tense descriptions, conflicting
statuses, requirements without checks, Done claims without sufficient evidence, changed candidates,
owner acceptance, release/operational distinctions, unresolved attempts and recovery duties.

Classify findings as confirmed defect, historical/example/excluded, or uncertain; retain file/line,
conflicting evidence and bounded correction in existing STATE. Correct factual drift only within
authorised work, preserving records and concurrent edits. Changed scope/requirements/approval stays
gated. Read-only requests report and stop without repairs. Recheck changed records after corrections;
do not weaken tests, requirements, gates or approval meaning to obtain a clean result. Material
unresolved contradictions block affected completion; unrelated legacy findings are disclosed.

## Navigation checks

During affected checkpoints and health-check reviews, include the relevant project records in the scoped command above. Check the [document matrix](05-records.md#required-document-treatments) whenever adding sections. Keep the index immediately after the introduction and insert new entries below it. Reconcile its links before closing work.

The validator checks the roadmap, testing strategy, requirements, module specifications, obligations and plans with recognised Task or ID columns alongside Status. It flags missing, displaced, duplicate and empty indexes and some suspect current pointers into historical work. It recognises compact subject rows. Inspect other formats and legacy cases manually. Review the actual destination, subject coverage, active versus historical meaning, previous evidence, STATUS, handover and current approvals even on a clean result. Treat a warning as a request for review. Preserve archived decisions and existing legacy adoption rules. Report gaps without edits during read-only reviews.

## Tool regression checks

```text
python -B -m unittest discover -s harness/tests -p test_validate_records.py
```

Synthetic tests use temporary directories, never operational data. These validate the checker;
they do not establish live agent compliance, desktop question persistence or Auto Build enforcement.
