# Decision Brief — N.O.O.B Harness Git migration

DB-026 | Change request | Permission request | 2026-12-02 | Approved

## 1. Decision required
Approve replacing the external-archive requirement with Git-preserved maintenance history and routine completed-work cleanup. AGENTS section 10 items 5 and 11 apply. Public GitHub upload invokes items 2–4; name and public visibility are already selected.

## 2. Why now
The owner wants a reusable clean starter. Existing rules require external archives and separate cleanup approvals. Prior DB-025 covers distribution-guide independence only. This brief defines the new cleanup policy for review, without asking again about the name or visibility.

## 3. Recommendation
Rename the distribution to N.O.O.B Harness, with noob-harness as folder/repository name. Start Git history from current revision 1.20; deliver the policy change as 1.21. Preserve future public-safe maintenance approvals, evidence and reports in Git commits before removing completed development records from the current template. Make this bounded cleanup part of approved harness-maintenance closeout, without another approval for the same outcome. Keep active work and unresolved obligations; retain neutral placeholders, README version and changelog summaries. Copy/export without .git and local scratch files into new projects.

## 4. Consequence of declining
The existing archive-dependent cleanup rules remain. The recommendation directly addresses the requested clean starter without importing unrelated old archive material.

## 5. Costs and responsibilities
No spending, paid features, Actions, hosting or subscriptions authorised. Create the public repository under the owner's confirmed GitHub account, which remains to be identified. Review all outgoing files and Git history: old archives, other projects, private data, secrets and machine-specific .codex settings are excluded. Public Git history remains visible even after files are removed from the current tree.

## 6. Risks and reversibility
Ignored scratch files are not backed up by Git; preserve safe durable evidence explicitly before cleanup. Verify committed recovery before removal and remote upload before claiming backup. Old changelog summaries remain, but detailed old evidence is not imported or claimed as Git-backed. Remove archive dependency wording without falsifying historical descriptions. If this recommendation turns out to be wrong, restore the baseline Git version; published copies cannot reliably be recalled. Existing archives remain untouched.

## 7. How you'll know it worked
The public noob-harness default branch is a clean revision 1.21 starter. Current guidance requires no external archive. A recovery exercise retrieves a completed maintenance record after its removal. Links, skill routes, policy consistency and product safeguards pass review. The uploaded commit matches the reviewed local commit.

## 8. Scope authorised
The rename, revision update, coordinated policy/skill/reference changes, isolated candidate, checks, independent review, public-safe Git checkpoints, completed migration-record cleanup and public repository setup/upload after identifying the owner's account and reviewing outgoing history. Routine future cleanup covers only completed harness development records preserved in verified Git history. Established-project records, real data, unresolved work and unreviewed private files are protected. No old-archive import/deletion, other-project edits, history rewriting, spending or application deployment. Folder rename must preserve files, reconcile workspace paths and never overwrite a destination.

## 9. Engineering assessment and preparation
- Affected: AGENTS section 5; harness/05-records.md; cleanup references in harness/03-approvals.md, 09-completion.md and 16-sessions.md; docs/decisions/README.md; clean-harness skill; .gitignore comments; README and harness/CHANGELOG.md. Review recovery/approval policies for consistency.
- Current modules contains only .gitkeep; .local absent. Old archive contains other-project snapshots and is excluded. DB-025 completion reports no outstanding issues for that change; unrelated historical attempts remain unknown, not reset.
- Local Git main initialised; no commits, remote or off-machine backup. GitHub CLI absent; GitHub plugin available but not connected. Authentication/account selection remains before external action.
- Dashboard runtime not started or changed. Implementation will use an isolated candidate.
- Startup originals preserved before edits in system temporary directory noob-harness-DB-026-d2ee6eb971fd4a0592a3b5c0090f4ba6. One proposal patch failed its line-order assertion and made no changes; preparation corrected using complete replacement. No implementation tests run.

## 10. Owner request and response
Request, verbatim:
> Can we sever all references to the external archive, then start using git and upload to a new github project? I want to change the project name from coding-harness before we do the github upload

Naming response, verbatim: N.O.O.B Harness

Visibility/name response, verbatim: public, and yes noob-harness is fine

Understanding: name and public visibility confirmed; the detailed replacement cleanup/recovery policy above awaits approval. Redactions: none.

Owner approval, verbatim, 2026-12-02:
> Approve

Recorded understanding: approves all bounded DB-026 migration changes; GitHub owner remains to be identified before upload. No archive import/deletion, paid services or unrelated changes.
