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

Replace example paths with actual affected records. The tool checks selected Markdown records, their local targets and fingerprint inputs. It also checks public module layout, sealed evidence and local Git tree membership under [volume rules](VOLUMES.md). Selecting STATE includes its numbered volumes. No network, shell scripts, application command, repair or file writes. Private directories, escaping paths and symlinks/junctions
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

The checker and dashboard share one parser. Each recognised ledger has its own dependency namespace. A ledger needs `Status` and either `Task` or `ID`. An `ID` table also needs a recognised outcome or dependency column, or the explicit ledger marker below. This keeps ordinary requirement and defect registers out of task counts. Inspect ambiguous legacy tables such as `ID | Criteria | Status | Evidence` manually. Use comma-separated local IDs in `Depends on` (also `Dependency` or `Dependencies`), `None`, `-` or `All`. All means other rows in this table only. Legacy task titles after a spaced dash are ignored for matching. Explicit evidence links, criteria and outcome columns improve coverage. Inspect unparsed rows, prose dependencies and inter-ledger references manually. A missing structured evidence link does not prove missing evidence.

Mark a ledger immediately before its header with `<!-- ledger: active -->`, `<!-- ledger: historical -->` or `<!-- ledger: deferred -->`. Update when the continuation changes. This selects dashboard coverage only. Unmarked ledgers are unclassified. Only recognised active work contributes to the task total. Completion reviews, retired work and parent coverage rows do not. Totals and partial priority-table coverage never prove readiness. Avoid bulk conversion of legacy records.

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

At 75% of the per-file limit (currently 1.5 MiB), the checker reports an advisory separately from findings. Use the [existing growth check](05-records.md#linked-module-history). Check affected history volumes explicitly, including destinations of forwarded links. An unchanged warning requires no new assessment. No inspection cap or mandatory evidence changes.

During affected checkpoints and health-check reviews, include the relevant project records in the scoped command above. Check the [document matrix](05-records.md#required-document-treatments) whenever adding sections. Keep the index immediately after the introduction and insert new entries below it. Reconcile its links before closing work.

The validator checks the roadmap, testing strategy, requirements, module specifications, obligations and plans with recognised Task or ID columns alongside Status. It flags missing, displaced, duplicate and empty indexes and some suspect current pointers into historical work. It recognises compact subject rows. Inspect other formats and legacy cases manually. Review the actual destination, subject coverage, active versus historical meaning, previous evidence, STATUS, handover and current approvals even on a clean result. Treat a warning as a request for review. Preserve archived decisions and existing legacy adoption rules. Report gaps without edits during read-only reviews.

For selected root summaries the checker flags repeated `Single next action` labels in STATUS,
a copy of that label in HANDOVER and repeated delivery-finish counts in HANDOVER. These are
review prompts for common wording. Compare the latest approval, actual receipt, event history
and first current and previous pointers even if none match. It cannot interpret arbitrary prose.
Compare whole-file `bytes` with `index_bytes` and `index_links` for the first recognised navigation block.
Count UTF-8 bytes from its heading up to the next recognised level 2–6 heading or end, including original line endings, fenced examples and inline code. Link counts exclude code. Both are null without a recognised block. These measures help [spot repeated guidance](05-records.md#keep-the-reading-path-short). They are neither context usage nor grounds to drop a duty.

## Local checkpoint summary

When the same checkpoint needs Git, record and milestone checks, use the read-only pilot from the repository root with Python 3.12+ and Git. For example, `python -B harness/checkpoint.py M0 STATUS.md modules/example/STATE.md`. Substitute the current milestone and explicit public Markdown paths including applicable history volumes. Pass each known completed launch as `--known ID`. Optionally add `--base FULL_COMMIT` for intervening commit and selected-path counts or `--recovered FULL_COMMIT` from an independently checked local receipt. Both must be full ancestor commit IDs.

The JSON summarises branch, commit, change counts, selected file hashes, navigation, input drift, growth, gate and prior coverage. The per-path count excludes merges. Status uses normal Git untracked grouping and ignores submodules. Unknown receipt coverage stays unknown. No private inputs, remote call, transcript, installation, repair, approval or dispatch. A matching commit does not cover dirty files or prove remote recovery. Recheck if records change.

Exit 0 means no detected mechanical concern, 1 means inspect findings, changed work or due review, and 2 means incomplete or reconciliation required. Inspect the nested decision, not just the exit code. Use the original focused commands for details, unsupported records or uncertain results. Verify permissions, attempts, recovery and semantic coverage separately. No new tool requirement or automatic gate.

On failure, `code` distinguishes record selection, record read, hard links, revision, Git root,
access, invalid input and changing inputs. `record_number` is the one-based position in the original
Markdown list, including duplicates. No private argument or Git error text is needed. For an unsafe
milestone hard link, check the reported public `record`. A link is a reason to reconcile, never
permission to edit through it, delete an alias, change sync settings or bypass the guard. Preserve
the original and verify ownership, concurrent changes and authority before any repair. Rerun
the unchanged checks on the intended inputs. A successful subset cannot clear an omitted failure.

The validator checks link count before opening and again on the opened file, including anchor
and fingerprint inputs. `record-links` means that coverage is incomplete. For a synchronised
checkout, test the full selection on a separately verified single-link candidate from a known
local Git revision and any independently reviewed changes. Compare paths and hashes and report
exactly which candidate was verified. Do not copy an unknown alias to work around a block.
This cannot clear an unsafe working-tree check, prove uncommitted inputs or permit dispatch.

## Tool regression checks

```text
python -B -m unittest discover -s harness/tests -p test_validate_records.py
```

Synthetic tests use temporary directories, never operational data. These validate the checker;
they do not establish live agent compliance, desktop question persistence or Auto Build enforcement.
