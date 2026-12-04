# Auto Build backup consent — assessment evidence

## Current obligations

- BRC-01, repeated backup confirmations, remains open. Medium: material interruption with manual workaround.
- [DB-037](../../docs/decisions/DB-037-auto-build-backup-consent.md) is approved; implementation evidence below. No platform setting changes.
- MealMind's stop remains binding. Live validation needs a later separately invoked/confirmed run.
- Bare public-history privacy blocker persists; this assessment is local-only, no upload attempted.
- Latest MealMind reconciliation: clean b9a58f0, aligned with origin/main; current receipt verifies
  699 exact files there. Original-history/ignored-evidence/runtime-data gaps remain separate.

## Report and classification — 3 December 2026

Owner report: “I'm finding that the backup approvals are hindering the flow of auto-build. We've
spoken about these being very frequent already and we haven't seemed to reduce them enough. I don't
really understand why they are being requested so much in the MealMind project - [redacted: local
project path]”. Follow-up verbatim: “fix-bug”. The path is omitted from durable history to avoid
repeating the existing privacy problem.

Expected: covered recurring backups do not repeatedly interrupt Auto Build. Observed: platform
denials request direct checkpoint/destination consent despite DB-087. Approved DB-030 / MealMind
DB-093 explicitly reduces paperwork, not platform prompts. Assessment therefore routes to a material
change-feature amendment; installed short questions are not shown to violate their approved criteria.

## Reproduction and evidence

MealMind sources read: PROJECT_RULES Backup, DB-087/088/089/092/093, shared-main BACKUP_VERIFICATION,
backend-foundation STATE native-child entry/closeout, auto-build-permission STATE Platform backup
confirmation, current receipt and Git. No private inputs, credentials or unrelated chat logs read.

1. Existing shared-main authority covers reviewed recurring same-destination backups.
2. Recorded 673-file rejection says approval was only available in tool output.
3. Recorded child-task 684-file entry rejection says Auto Build consent did not cover the specific
   payload/destination. Later 694-file implementation exceeded that earlier checkpoint consent.
4. Explicit consent subsequently passed recovery. These are historical observations, not new trials.
5. Current Auto Build 1.15 run question names delegation/settings/messages but omits backups.
   Read-only PowerShell extraction returned Expected=true, Observed=false for 'Run confirmation
   names recurring backups and destination'. Fails proposed B1; not a platform simulation or app test.
6. Dispatch uses fork_turns=none. Direct parent conversation consent cannot be assumed present in a
   fresh worker. Additional design hazard; not evidence of a live 1.15 denial.

Official Auto-review documentation searched/opened 3 December confirms compact review context and
binding denials, not that the remedy works. Narrow config inspection found no approval_policy,
approvals_reviewer, sandbox_mode or custom auto_review policy declarations in inspected user/project
config files. This session explicitly uses auto_review; effective settings of other chats are unknown.

## History and limits

Prior interventions: recurring-backup clarification/shared-main adoption (DB-087 and recovery policy),
then short-confirmation amendment (DB-030 / MealMind DB-093). Neither proves prompt-free behaviour;
retain their intended outcomes. Cumulative corrective count for a no-prompt objective is Unknown:
no central historical defect ledger establishes it. No corrective implementation or live transfer
attempt this session. This is an access/consent design assessment, not a new speculative retry budget.
If the proposed controlled trial fails, retain history and prepare a Blocked assessment rather than
repeat wording changes or relax security. No diagnostic escalation or allowance reset is inferred.

## Preparation

[SPEC](SPEC.md) contains exact additions and 12 scenarios. [Plan](IMPLEMENTATION_PLAN.md) is approval-gated.
Structured self-review, not independent build review: checked consent boundaries, denial non-rerouting,
frozen handoff, stale requests, stop handling, unchanged cadence, no inherited template permissions
and separation of static checks from live effectiveness. No fixed-issue or platform-test claim.

Bare entry: clean codex/backup-confirmation-amendment at 1f24811. Previous records are recoverable
there; lasting subagent facts remain in their module/archive. Only bare proposal/current records
change; MealMind is read-only. No runtime/data action; MealMind records identify synthetic preview.
Initial apply_patch rejected a duplicate target before applying changes; the corrected patch uses
one update per path. This is a preparation error, not a remedy implementation attempt.
Record verification follows below.

## Concurrent closeout reconciliation

During assessment, another task completed subagent-amendment closeout: bare HEAD advanced from
1f24811 to aba5a30, and MealMind from 3e9ac1b to b9a58f0. Its updated receipt verifies 699 exact
files with strict integrity and matching local/remote IDs. This session performed no transfer.
The successful ordinary backup is counter-evidence to any claim that every new checkpoint always
requires fresh consent. Earlier records also contain prompt-free backups; the defect is intermittent.
The consent/context explanation fits recorded rejection reasons but is not a complete deterministic
model of the reviewer. Proposed B3 remains a necessary live test, not a promised outcome.

A current-record patch correctly rejected stale expected STATUS wording before applying changes.
Reloaded actual records and preserved the concurrent closeout, including the complete prior HANDOVER
at aba5a30. The second targeted patch changes only proposal navigation, leaving installed-version
verification and durable prior evidence intact. No operative or MealMind files changed here.

## Preparation verification

Local links in the brief, current summaries and three proposal records resolve. CR-at-EOL-aware
git diff --check passes; the initial default check flagged CRLF line endings in the replacement
brief, not trailing spaces. Existing Windows line endings were retained. Focused personal-path and
credential-shaped pattern scan reports zero matches. Operative AGENTS/harness/skills/bolt-on/project
rules have no diff. Reviewed removals are the resolved empty brief and superseded current summary;
their lifecycle rules and lasting prior evidence remain in policies, archives and owning STATE.
No application tests or live reviewer experiment were run. All B scenarios remain proposed acceptance
checks, not implementation passes. Proposal stays local-only behind the existing public-history
privacy blocker. No remote operation is attempted to bypass that blocker.


## Approved implementation — 3 December 2026

DB-037 records verbatim owner reply “Approve”; no redactions. Changed feature via build-next
single-session, returning to change-feature. Both repositories were clean at entry (bare0afce2e,
MealMindb9a58f0); app inventory showed prior parent/worker idle and the owner stop remains binding.
No operational application/data changes. Candidates and exact originals are isolated in the bare
harness ignored .local/db037, with expected hashes before installation. No dependencies or security
configuration changes. Independent review and installation checks are pending at this entry.
Earlier corrections remain; live B3 and defect BRC-01 remain open. No prompt-reduction claim.


## Installation verification and return

Independent non-author reviewer review_backup_consent inherited settings and passed B1/B2/B4-B12
static scenario review. No safeguard weakening or blocking operating-rule finding. All31 candidate
hashes and373 local-link resolutions passed; complete MealMind current-record prefixes preserved.
Two minor references (starting revisions and previous decision lineage) were corrected before install.
Parent checker passed32 new link targets, original bolt-on preservation and shared normalized-rule
parity; byte-only cross-project parity initially rejected differing retained line endings, so the
check was corrected to compare normalized text without changing candidates.

Installation rechecked every tracked baseline hash (109 bare,699 MealMind), wrote31 reviewed files,
verified exact candidate bytes and preserved all other tracked bytes. No AGENTS, model lookup,
security settings, application source, runtime or archived prior decision changed. No dependencies.
B3 live behaviour is Not run: installation is complete but BRC-01 remains open pending a later
owner-invoked/confirmed run. Application tests are Not applicable to prose-only changes.
Security/privacy/approval/recovery/cadence/stops remain; no live run or test upload authorised.

Returned to change-feature with REPORT. Local checkpoint and ordinary maintenance backup closeout
follow; existing receipt owns exact remote coverage, never infer it from this installed amendment.
Bare public-history privacy blocker remains. This maintenance session does not exercise the newly
installed Auto Build handler or count toward B3. Original staging remains local-only.


## Final review and verified recovery

Final independent review PASS: all21 non-finalized candidate files, including every operative rule
and new approval archive, match exactly. Protected baseline bytes unchanged:94 bare and687 MealMind
files. Final record additions preserve candidate prefixes; original MealMind handover remains intact.
Reviewer confirms no security/privacy/approval/cadence/recovery/stop weakening. Local checkpoints:
bare e9b117f; MealMind e642bdc. New rule workflow is installed, not exercised.

Ordinary DB-087 maintenance backup passed without an extra owner confirmation: private owner-only
main-only fast-forward and fresh recovery at e642bdc verify704 exact files, clean clone and strict
Git integrity. Original refs/exclusions retained. The reviewed helper differs only in task scope,
baseline, count and receipt location. Final factual closeout records follow the same existing procedure;
the ignored current receipt owns final exact HEAD coverage. This is not an Auto Build run and does
not pass B3. BRC-01 stays open pending two changed checkpoints in a later explicitly confirmed run.

Bare checkpoint remains local-only because its existing public-history privacy blocker is unresolved.
No bare upload, run activation, operational release or security-setting change occurred. Original
history, ignored originals/evidence, application data and replacement-machine recovery remain separate.

## Short confirmation presentation — 3 December2026

DB-040 records the owner's explicit instruction for one short question. change-feature → build-next
single-session handoff: narrow presentation/scope-context correction; existing SPEC B1 updated,
B2–B12/executor/denial/recovery obligations retained. Original long wording/decisions preserved.
Candidate paths and byte originals are isolated under the bare harness's ignored
.local/short-confirmation-db039/bare. Current product/other maintenance work is outside scope.

Independent review cleared the candidate after correcting stale SPEC owner-check/version wording.
Short-question, local-link and exact-control-preservation checks passed: the full parent-backup
executor and all following bolt-on sections, and all skill settings/dispatch/control sections, remain
byte-identical.12 files installed with original-hash guards and byte verification. No live run or
application tests performed. The active MealMind planning checkpoint had completed backup/recovery
before installation; this future-session presentation change does not alter its existing consent. No chat/control message, deployment or new transfer authority is introduced.
