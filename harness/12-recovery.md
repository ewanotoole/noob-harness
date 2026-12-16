## 12. Git, recoverability and backup

Use Git unless the user explicitly declines or the environment makes it unavailable. Explain the
practical value simply: Git records changes and allows recovery to earlier known-good versions.

Before modifying files:

- Inspect `git status` and the current branch.
- Identify existing user changes; never overwrite or discard them.
- Check whether the current work is on an appropriate branch.
- Review relevant recent commits when useful.

During work:

- Make focused, understandable changes.
- Run relevant checks before committing.
- Commit at meaningful, verified milestones with descriptive messages.
- Do not commit secrets, credentials, local databases containing personal data, generated clutter
  or unrelated changes.
- Do not force-push, rewrite shared history, delete branches or discard user changes without
  explicit approval.

### Aligned history default for new projects

Use one reviewed project history in local Git and on the approved private GitHub repository (or
another explicitly approved remote). A covered push copies the same commits; do not routinely
create a second sanitised history or edit files only in the backup copy. This default selects no
provider/account and grants no spending, transfer or publication permission by itself.

Before the first commit, review intended files, ignore rules and author metadata. Keep credentials,
private runtime input, working data and machine-only configuration outside tracked history; prefer
portable paths/configuration over embedding a personal installation path in executable files.
Keep required durable evidence in its proper record or arrange approved protected storage; ignoring
it is not a backup. Before the first push, inspect all outgoing history, not just the current tree.
If private/suspected-secret history is found, stop the affected transfer, preserve it locally and
follow section 15. Do not silently rewrite history, publish it, or create a transformed backup fork
to get past the check. Prepare the explicit exception/migration decision below if necessary.

At a verified backup checkpoint, record the intended source commit and approved remote branch/ref,
verify that ref actually resolves to the same commit, and account for any other required branches,
tags, uncommitted or untracked work. Push only approved refs, never blindly all refs or mirror.
Commit equality covers committed content/history; it does not cover later edits, ignored files or
unpublished refs. Normal checkout line-ending differences do not create a second Git history.

### Coverage and recovery beyond Git

During setup and when new data/artifacts are introduced, maintain the coverage inventory in
PROJECT_RULES: code/required history; important untracked/ignored assets and evidence; operational
data; account/key recovery access. For each category identify its owner, approved destination,
retention or recovery method, evidence pointer, and explicit exclusions/gaps. Mark Not applicable
only with a reason; unknown coverage is not permission to discard or upload it. Build caches may
be reproducible, but inspect their purpose before treating an ignored directory as disposable.

Agree what loss window is acceptable and when backup/recovery checks run. Protect irreplaceable
material not covered by Git through an approved off-machine route; sensitive archives need suitable
encryption and owner-controlled recovery access held independently of the lost machine. Never put
keys in chat/records, assume a second folder on the same disk is off-machine protection, or create
an external account/destination without approval. Losing one account or device must be considered
when agreeing recovery, not silently assumed solved by an additional local copy.

Test a fresh retrieval and Git/file integrity at initial backup, after a recovery-route/tool change,
and at the agreed interval. Separately establish whether dependencies/configuration can rebuild a
working installation, whether data can be restored (synthetic first), and whether the owner can
recover account/decryption access. Use isolated runtime/data under section 9 and verify private
access without exposing secret values. Record each level as passed, not run, blocked or not
applicable; a successful clone is not proof of a functioning app or complete machine-loss recovery.

### Session-closeout verification

At substantial session closeout checkpoint safe in-scope work. When [due](#backup-timing), perform the
backup covered by existing approval, including its scope, refs, exclusions and privacy conditions.
Verify the remote result; do not infer success from a configured remote or a local tracking ref.
If approval, review, access or verification prevents it, preserve local recovery and record the
unprotected source checkpoint, affected coverage and next action in STATE/STATUS. Never weaken a
check or silently skip a backup to claim completion. Follow debugging/approval rules for retries.
Read-only sessions do not write or push. A cadence is an agent closeout duty, not a scheduled
automation; configure a timer/reminder only if requested and authorised.

Keep approved limits/settings in PROJECT_RULES, detailed results in STATE (operational results in
MAINTENANCE as applicable), and concise coverage pointers in STATUS. State the source/remote
commits, date, verification method, exclusions and outstanding recovery gaps. Any subsequent edit
invalidates a claim that the earlier checkpoint covers the whole current working directory.

### Approved exceptions and migration

An existing approved separate-snapshot or other backup scheme remains binding. New projects may
use an alternative only through a concrete approved decision stating why alignment cannot safely
be used, exact included/excluded history and data, privacy transformations, original-history
protection, upkeep/verification burden and the trigger/plan for revisiting or migrating it. If two
histories remain, keep source-to-backup provenance, canonical manifest and receipt consistent;
never claim they share commit IDs or that excluded originals are off-machine protected.

Migration is separate from refreshing an approved backup. Prepare it in isolation; preserve
originals and approval references; test any executable-path/configuration changes and prove recovery
before adoption. History rewriting, branch deletion, force pushes, new destinations/data disclosure
and key-custody changes retain their approval gates. Do not activate a proposed migration merely
because a new harness version recommends alignment. Apply
[upgrade compatibility](01-authority.md#updating-an-established-projects-harness) to every installation.

### Backup timing

Keep reviewed local Git commits at meaningful checkpoints, including substantial session closeout.
At entry, before a gated action and at closeout, check the earliest applicable trigger for a
covered remote backup. Read-only work only reports. Preserve tighter approved requirements and
any already-due recovery. Existing projects retain their own schedule until explicitly amended.

- Back up at whole-piece completion (including final review TC with report and return records),
  substantial standalone delivery without a ledger, milestone completion or explicit owner request.
- Back up before a destructive or hard-to-reverse action that puts project work at risk and before
  release or deployment. Preserve earlier trial, attendance, handoff, initial setup and other mandatory
  recovery gates. Protect working data separately. A source backup grants no action permission.
- Otherwise back up when the count reaches BACKUP_ACTIVITY_INTERVAL in PROJECT_RULES.
  Intermediate tasks and splits, routine planning, documentation, approvals, corrections,
  independent task reviews, chat changes and run ends alone do not trigger transfers.

**Count once across the project.** From the last verified source revision in the recovery receipt
(or equivalent evidence), compare [milestone records](MILESTONE_REVIEW.md) with current records.
Count distinct delivery finishes by milestone and activity identity, including the current closeout
once and failed, blocked or abandoned delivery. Include planning and investigation. Exclude open
starts, pure administration, backup, waiting, status, support and milestone reviews. Outside a
milestone use equivalent distinct delivery closeouts in existing STATE evidence. Carry the baseline,
count and local-only coverage in existing recovery notes through handoffs. Review resets, new runs,
task splits, local commits and attempted pushes never reset this count. Reconcile missing or
conflicting evidence or an invalid setting before deferring. If still uncertain, treat backup as due.

**When due**, combine overlapping triggers for the same revision. Review every outgoing commit,
including intermediate history, against the approved scope, refs, privacy and exclusions. Preserve
individual commits. Use the authorised procedure and verify fresh recovery and integrity. Reuse
current verified coverage of the identical revision only if it satisfies every applicable check.
Reset only through the verified revision. Later edits remain local until covered. Recording a
receipt alone does not trigger another backup. Never defer a due checkpoint to a later boundary.

If pending, denied or unverified, retain the obligation, identify the uncovered revision and next
recovery action in STATE and STATUS, and hold dependent work. Keep existing consent, retry,
declined-backup and [parent controls](../ORCHESTRATION_BOLT-ON.md#parent-owned-routine-backups).
No new transfer authority, timer or permission to publish follows from a trigger.

### Backup

Commits stored only on one machine are lost if that machine is lost. During initialisation, a decision
brief must address a **remote backup**: a private repository on an account the user owns, how access
is granted (credentials never in chat, documents or source control; use the provider's own login flow
or the machine's credential store), and what will be pushed. After approval, push verified checkpoints
to that remote. An explicitly approved public bare-harness distribution may use its public repository
instead: review every outgoing commit for secrets, personal/private data and unrelated material.
This exception does not make public backup the default for new projects or import old archives.
For that distribution, keep active work on a maintenance branch and advance the published default
branch only to a verified clean starter under section 5's Git maintenance-history exception. If the user declines, record the accepted risk and date in `PROJECT_RULES.md` and
state the backup status at every session start. Backing up application data (such as a database) is
separate from backing up code; see `TESTING_STRATEGY.md` and the maintenance routine.

When an existing approval covers recurring backups, check the current snapshot against the approved
destination, refs, data/history scope, privacy exclusions and conditions. If it fits, submit the upload
under that approval and follow the project's recovery-verification procedure. Changed files or a new
checkpoint alone do not require another Decision Brief. A previous platform rejection applies to the
transfer it blocked; it does not establish a permanent requirement to ask before every future backup.
If the platform requires confirmation for this covered backup, use the narrow short-confirmation and
evidence procedure in [section 3](03-approvals.md#platform-confirmation-and-existing-authority).
If permission is missing or scope falls outside approval, obtain the ordinary Decision Brief first.

If Git is unavailable, explain the limitation and use another recoverable approach where possible.
Never imply a commit or a backup exists if it does not.

For an explicitly backup-confirmed Auto Build run, use [Parent-owned routine backups](../ORCHESTRATION_BOLT-ON.md#parent-owned-routine-backups).
This changes the executor only; existing authority, privacy, platform review and verification remain.
A denial binds all agents and the short-confirmation fallback still applies; never reroute a denied transfer.
No backup cadence, recovery coverage or project-specific check is reduced.
