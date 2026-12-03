# Backup privacy cleanup — assessment

## Current obligations

- PC-01, Medium: exact privacy repair passes isolated checks; adoption/public recovery pending below.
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

Original workspace inherits system core.autocrlf=true:34 files differ from committed blobs solely
by existing checkout line endings. Adoption preserves unaffected working bytes and uses only a
per-command core.autocrlf=false for changed files. No persistent EOL setting is changed. Remote
recovery compares exact committed bytes; existing local checkout EOL differences are reported
separately, never represented as byte-identical recovery of the working directory.
