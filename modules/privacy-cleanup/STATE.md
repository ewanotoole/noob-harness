# Backup privacy cleanup — assessment

## Current obligations

- PC-01, Medium: bare-harness backup is blocked by a personal machine path in archived approval DB-031 and its unpublished history.
- [DB-038](../../docs/decisions/DB-038-backup-privacy-cleanup.md) approves the bounded archive/history exception; execution evidence follows.
- MealMind remains stopped and backed up at c1bafa2 / 704 exact files. No MealMind mutation is proposed.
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
