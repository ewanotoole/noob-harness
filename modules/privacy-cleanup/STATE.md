# Backup privacy cleanup — assessment

## Current obligations

- PC-01 resolved: approved archive/history repair adopted and public maintenance-branch recovery verified. Exact final coverage is in the ignored current receipt.
- [DB-038](../../docs/decisions/DB-038-backup-privacy-cleanup.md) approves the bounded archive/history exception; execution evidence follows.
- MealMind is outside this task and is not mutated or controlled here. Earlier backup/stop observations remain historical.
- Backup-consent live criterion B3 remains untested; privacy cleanup cannot remove platform review.

## Request and diagnosis — 3 December 2026

Owner request, verbatim: “can we remove all private information from the files so backups can proceed unrestricted?”
Interpretation: remove unnecessary private content from material eligible for backup, preserving
working data and required records. This does not authorise disabling safeguards or publishing ignored inputs.
Entry: bare ee9e129 clean; MealMind c1bafa2 clean. No operational application/runtime work involved.
Existing blocker evidence is in auto-build-permission STATE; prior tasks intentionally left it untouched.

Read-only scan of current tracked files and all311 distinct reachable bare-branch blobs found one
personal-path occurrence in each of three versions of docs/decisions/DB-031-sidebar-auto-build-replanning.md.
All are in the currently unpublished range, which contains16 commits beyond locally recorded
origin/main80c3be0. Remote state has not been refreshed this session. Current-file-only editing
cannot remove those outgoing historical versions. No credential-shaped match in this scoped scan.
This is not proof that all possible private information has been detected.

The outgoing16 commits also carry identifiable Git author/committer attribution using a GitHub
noreply address. That is distinct from a credential; propose neutral metadata for replacement
outgoing commits and future repository-local commits. Existing published history and public
repository/account identifiers are outside the removal scope and must not be claimed erased.

MealMind current-file pattern scan: two path-like matches were ordinary slash-separated technical
text, not machine paths.66 email occurrences use reserved example/test domains;20 other matches
were inspected in explicit synthetic fixtures and validation tests. Preserve tests and synthetic data;
no confirmed new personal-file blocker found. Original excluded MealMind history, private inputs,
working data, images and all possible identifier forms have not been exhaustively audited here.

## Reproduction and isolated preparation

Failing baseline: current DB-031 and three historical blobs match the personal-machine-path guard.
Prepared three isolated candidate documents under ignored .local/privacy-db038/candidates. Each
replaces exactly one path with a labelled redaction and changes only the corresponding Redactions
note; checks confirm the path is absent. Original blobs/branches/working archive remain untouched.
candidate-manifest.json stores source blob IDs, candidate hashes and change counts without values.
This is a document-candidate check, not a cleaned-history or backup pass.

Corrective history: no attempted correction of PC-01 identified in the owning blocker records;
broader historical attempt count is Unknown. No history rewrite, branch switch, deletion, force push,
credential access, Git configuration change or network operation performed this session.
Preparation path/shape scans printed only categories and file locations, never the personal path.

## Proposed verification and recovery

[SPEC](SPEC.md) defines exact transformation and preservation tests; [plan](IMPLEMENTATION_PLAN.md)
hands approved execution to build-next. Preserve original refs locally; cleaned outgoing history
must descend from the verified public base, with a complete old/new commit mapping. Do not merge
or publish original private ancestors. Remote verification and clean retrieval are mandatory before
claiming backup unblocked. Bare original history remains local-only, not erased or backed up.

## Preparation checks

Three isolated candidates pass the path guard with exactly one path replacement and one redaction-note
update each. Current proposal links resolve; personal-path scan of new/current task records is clear;
CR-at-EOL-aware git diff --check passes. Structured self-review confirms no live archive, source,
policy, identity or branch change. Independent build review remains required after exact approval.
Prior current summaries are recoverable at ee9e129; lasting amendment evidence remains in its module.
The proposal itself remains local-only under the existing public-history blocker. No remote action.


## Implementation entry

Owner approved DB-038 in this chat on 3 December 2026; archive preserves the exact reply.
Starting bare f9fa5f8 is clean. Remote readback confirms main80c3be0 and no approved target branch.
No other bare-harness activity is running; another MealMind chat is active and is outside this task.
No MealMind mutation or control message will occur. Historical stop statements above describe their
observation time, not authority over that separate chat. Isolation: candidate Git repository under
ignored .local/privacy-db038, original refs and verified local bundle before adoption.
Implementation attempt1 is the approved exact tree reconstruction; prior unknown history is retained.


## Isolated reconstruction and checks

Reconstructed18 unpublished commits from public base80c3be0 through sourcebff1f38. Candidate
reconstruction tip9da2b9d has three redacted archive blobs, affecting16 historical trees. For each
checkpoint, all other tree entries/modes are identical; author/committer identities are neutral,
while messages/timestamps/parent topology match. No original unpublished commit is reachable from
the cleaned tip. All326 distinct reachable blobs pass the scoped personal-path/credential guard.
[Complete commit map](COMMIT_MAP.md) resolves retained historical references without rewriting them.

Original refs/config/tracked-file hashes are preserved in ignored .local/privacy-db038/original.json
and original-config. original.bundle contains every original ref; bundle verify, local bare restoration
and full strict Git integrity pass. The original source worktree remains clean and byte-identical.
Original data is preserved locally, not erased or publicly backed up. No policy, source behaviour,
model setting, global identity or MealMind change is part of this repair.

Environment issue: local object fetch failed on Windows MSYS namespace access in the sandbox;
the unchanged elevated operation succeeded. Candidate check then found its index was correct but
working files had not been materialized. Correction1 required an otherwise empty candidate and
only missing tracked-file statuses before restoring its verified tree. The unchanged cleanliness,
tree, topology and privacy assertions then passed. This is one successful preparation correction,
not a reset of earlier Unknown attempts. Raw private values were not recorded in this evidence.

Application tests are Not applicable to this history/document-only repair. Independent review,
adoption and remote recovery evidence follow before claiming PC-01 resolved.


## Independent candidate review

Independent reviewer review_privacy_cleanup inherited settings and passed all18 commit mappings,
exact archive redaction scope, neutral metadata, topology/messages/timestamps, original-ref/file/config
preservation, bundle recovery and326-blob privacy scan. Final six-record delta and18 map rows pass;
17 local links resolve, prior STATE history retained, no operative changes or weakened safeguards.

Initial archive-export comparison reported34 checkout differences. Recovery correction below
supersedes that export-based count; raw Git blobs are the authoritative byte reference. Adoption preserves unaffected working bytes and uses only a
per-command core.autocrlf=false for changed files. No persistent EOL setting is changed. Remote
recovery compares exact committed bytes; existing local checkout EOL differences are reported
separately, never represented as byte-identical recovery of the working directory.


## Adoption, recovery correction and outcome

Adoption passed at a584376: all7 original refs preserved,110 unaffected working-file hashes unchanged,
and7 approved changed paths equal the candidate. Only approved local identity/routing keys changed;
global configuration and published main remained unchanged. Independent post-adoption/helper review
passed. Upload of the approved new maintenance branch succeeded without another owner question.

The first recovery verifier failed: inherited line-ending conversion made git archive output differ
from raw committed blobs in90 files. The fresh clone itself was clean at the correct commit.
Read-only diagnosis proved all117 downloaded files match raw Git object IDs; strict integrity passed.
Recovery-helper correction1 uses ls-tree/cat-file raw blob bytes, preserving exact comparisons,
ref/privacy/ancestry checks and prior failed helper/seal/clone. Independent reviewer confirmed the
correction and acknowledged its earlier export-based review missed the conversion. Raw manifest
records52 working-checkout EOL-only differences; earlier34/38 counts were export comparisons and
must not be treated as raw committed-byte evidence. No source history or upload changed for this fix.

Concurrent approved DB-040 committed its separately reviewed short-confirmation amendment after
publication; it is preserved byte-for-byte, not part of the privacy reconstruction. Its approved
public-safe maintenance content may accompany ordinary backup on the same approved branch.
Concurrent question-persistence work modified shared current records after publication. Its files,
pending decision and summaries were preserved. The whole-worktree backup guard was not relaxed.
Instead, independently reviewed pinned-commit verification checked the existing fresh download,
all117 raw blobs, Git object IDs, strict integrity and remote refs, explicitly excluding all later
uncommitted/untracked work. This is verification of the already-approved upload, not a new route
around a denial. No platform denial occurred. The timestamped ignored current-receipt.json owns
the exact ref, commit, file hashes, checkout distinctions and recovery time.

PC-01 is resolved for the approved outgoing continuation. Application tests: Not applicable.
All original local private objects remain recoverable and excluded, not erased. Existing published
attribution/repository ownership and all safeguards remain; this is not an exhaustive privacy audit.
MealMind was not mutated or controlled. Auto Build B3 remains a separate unperformed live test.
Final factual records use the same approved branch/scope; their exact recovery is recorded in the
receipt after observation. Concurrent work is not silently included in this task's backup claim.


## Final maintenance backup: platform confirmation required

The initial117-file cleaned snapshot a584376 is uploaded and independently verified against raw
Git blobs; that privacy repair remains complete. The later118-file snapshot14430c5 adds the separately
approved DB-040 amendment and factual closeout records. Automatic approval review rejected its
public push before execution: the trusted transcript authorises the original DB-038 cleaned payload,
but not the expanded118-file payload for this public destination. No new upload/recovery occurred.
The current receipt still covers a584376 only. No workaround or indirect retry was attempted.

Existing public maintenance scope (DB-026), approved new-ref scope (DB-038), and DB-040's project
authority remain recorded; the platform demands direct consent for this concrete transfer. This is
the section3 short-confirmation procedure, not a new project Decision Brief. Preserve concurrent
DB-039 and its uncommitted files; they are excluded. No new privacy finding or correction attempt.

Pending native question: approve the reviewed118-file final privacy-cleanup snapshot (based on
14430c5 plus this rejected-attempt record), including necessary confirmation and factual closeout
records, solely to existing public ewanotoole/noob-harness refs/heads/maintenance/privacy-cleanup-20261203,
followed by fresh exact raw-blob recovery? Original private history/branches, ignored evidence,
credentials, machine settings, working data and all uncommitted DB-039 work remain excluded.
Default main/other refs stay unchanged. Declining leaves final closeout/DB-040 local-only;
the original117-file privacy-cleanup backup stays verified. No consent inferred while waiting.

Retry only after explicit consent through the normal approval route; keep previous seals and
receipts. Final candidate remains isolated, with source working edits preserved. This is not an
Auto Build run and does not resolve or test B3. Final Module Report distinguishes these states.


## Explicit final-backup continuation

Owner response to the single118-file snapshot question, verbatim: "Approve final backup and recovery".
Redactions: None. Understanding: approves reviewed c589907 including separately approved DB-040
and necessary confirmation/factual closeout records, solely to the existing PUBLIC
ewanotoole/noob-harness refs/heads/maintenance/privacy-cleanup-20261203, with fresh exact recovery.
Original private history, ignored evidence, credentials, machine settings, working data and
uncommitted DB-039 remain excluded; default main/other refs remain unchanged. This releases the
recorded platform-confirmation gate only; no other task, upload destination or run is authorised.
Previous denial/seals remain preserved. Retry follows the same platform approval route, not a bypass.
Actual retry/recovery outcome will be recorded only after observation.


## Final backup gate resolved

The explicitly approved retry succeeded through the same normal platform route. Public checkpoint
3e4d921 passed fresh single-branch/no-tags recovery:118 exact raw committed files, clean clone,
strict Git integrity and unchanged default main/other remote refs. The timestamped current receipt
owns final factual-closeout coverage; previous seals/receipts and rejected attempt remain preserved.
The platform gate above is resolved by the exact owner reply, not bypassed. No further backup
approval is pending for this bounded closeout. Original private refs and concurrent DB-039 work
remain excluded; no broad future-upload authority or Auto Build/B3 success is inferred.
