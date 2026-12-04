# Backup privacy cleanup — approved scope

Approved [DB-038](../../docs/decisions/DB-038-backup-privacy-cleanup.md); owner replied “Approve”.

## Bounded outcome

Remove the confirmed personal path from the bare harness's current/outgoing DB-031 representations,
retain the complete approval meaning, and create a public-safe continuation without deleting original
history. Neutralise author/committer metadata on replacement unpublished commits and future local
commits. This is a specific privacy repair, not an exception to future review or a claim of anonymity.

## Allowed transformation

- Rebuild the unpublished continuation after verified public base80c3be0 in an isolated Git candidate.
  There are16 outgoing commits at assessment; include only subsequent scoped proposal/approval/repair
  records necessary for this task, after review. Stop on unrelated concurrent commits or remote divergence.
- In the three identified historical DB-031 blobs and surviving current version, replace exactly one
  personal machine path with `[redacted: personal machine path]`. Change `Redactions: None.` to
  `Redactions: personal machine path only; approval wording and scope preserved.` Preserve all other
  bytes, approval wording, supersession pointers and chronology. The three prepared candidates and
  ignored manifest provide exact comparison inputs. This is the only archived-record exception requested.
- Use `Harness Maintenance <maintenance@example.invalid>` for replacement author/committer identity
  and future repository-local commits; preserve original timestamps and commit messages unless a new
  privacy finding requires separate assessment. Global identity is unchanged. Commit IDs will change.
- Preserve original branch tips and a locally verified recovery bundle; never force-push, delete refs,
  discard changes or overwrite an existing clone/directory. Original private objects stay local-only.
- Record a complete old/new commit map so historical references remain resolvable in the sanitized
  continuation; include safe mapping evidence in normal records and validate referenced commits.
- Adopt the verified continuation on a new local branch and publish only
  `refs/heads/maintenance/privacy-cleanup-20261203` to the existing public noob-harness repository,
  after confirming it is absent or has the expected ancestor. No default-main update, public history
  replacement, tag/all-ref publication or unrelated branch push.
- Repository-local backup routing must send only the explicit new maintenance ref; recheck settings
  and staged/outgoing material before future backups. Do not merge preserved private branches back in.

## Checks and acceptance

1. Baseline guard detects the personal path; candidate documents pass with exactly two approved edits.
2. Each rewritten tree equals the source tree except the allowed DB-031 redaction; each task record
   addition is separately reviewed. Required instructions, decisions, evidence and open obligations retained.
3. Commit parent topology/timestamps/messages preserved, identities neutralised, old/new map complete.
4. Entire outgoing history checked for personal paths, credentials and other unintended private content;
   no new false-positive removals from examples or tests. Published base remains unchanged.
5. Independent review confirms scope, archive meaning, recovery bundle integrity and no weakened gates.
6. Candidate adoption preserves working files/ignored data and original refs. No runtime or MealMind changes.
7. Explicit new-branch upload succeeds; fresh retrieval has the same commit, exact file bytes, clean
   working tree and strict Git integrity. Final receipt owns exact coverage. Denials are binding.

## Limits and owner check

The original local history remains private and recoverable; this is removal from outgoing material,
not irreversible erasure from the PC. Existing published attribution and repository ownership are
unchanged. No claim that existing remote copies can be recalled. No deletion of credentials, working
data or ignored evidence. MealMind's private backup and stop remain unchanged. Privacy and platform
checks continue. Owner can inspect the redaction note, mapping and successful fresh-recovery receipt.
