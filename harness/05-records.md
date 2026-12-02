## 5. Project records and one home for each fact

Each fact lives in **one** file. Other files link to it or carry a one-line pointer. Do not copy detail
between records; copies drift apart.

| Fact | Its one home |
|---|---|
| Where the project stands, the single next action, blockers, pending decision | `STATUS.md` |
| Delivery plan, milestone acceptance criteria, scope-change log | `ROADMAP.md` |
| What the product must do | `docs/requirements/REQUIREMENTS.md` |
| Chosen technologies and running-cost summary | `TECH_STACK.md` |
| Architecture (Standard tier) | `docs/architecture/ARCHITECTURE.md` |
| How testing is done and the commands to run | `TESTING_STRATEGY.md` |
| Test results, defects, evidence (including per-task evidence, by task ID), progress against acceptance criteria | `modules/<module>/STATE.md` |
| Module requirements and engineering design | `modules/<module>/SPEC.md` |
| Task breakdown (task ledger and task cards) for work that needs more than one session | `modules/<module>/IMPLEMENTATION_PLAN.md` |
| Latest session narrative, current resumption notes and fresh-chat advice | `HANDOVER.md` (replaced at each meaningful checkpoint) |
| Debugging attempts and bounded escalation evidence | Relevant module `STATE.md` |
| Independent whole-release review evidence | Lead module `STATE.md` (linked from the Release brief) |
| Approved decisions and approval wording, safely redacted under section 3 | `docs/decisions/DB-###-*.md` |
| Engineering rationale for approved decisions (Standard tier) | `docs/architecture/decisions/` (ADRs) |
| Project-specific rules, spending limits, standing approvals, tier, backup status | `PROJECT_RULES.md` |
| Interfaces between modules | `docs/contracts/` |
| Post-release checks, renewals and costs | `MAINTENANCE.md` |
| Operational installation/data, handover and verified live version, including local use | `MAINTENANCE.md` (release history) |
| Everyday opening, stopping, access and recovery instructions | `OWNER_GUIDE.md` |
| The current approval request | `DECISION_BRIEF.md` |

For example: record a test result once, in the module's `STATE.md`. `STATUS.md` and `HANDOVER.md`
carry only the overall outcome and a pointer. Do not append earlier handovers or use the latest
handover as a second home for lasting constraints, approvals, debugging history or the next action.

### Current guidance and retained history

Keep one current executable procedure per active task. When a plan changes, reconcile that
procedure and label superseded instructions as historical, with a pointer to the current card.
Retain prior evidence, approvals and cumulative attempts; never edit archived decisions to tidy
history. Carry still-applicable criteria, checks and limits into the current card or link their
authoritative source explicitly. Historical imperatives are not instructions to replay work.

Place the current obligations index immediately after the module STATE introduction, before
session history. Keep pointers to unresolved and cross-cutting duties; use verified None or
explicit Unknown, not an empty section implying closure. Existing records can be reconciled
during authorised work; read-only reviews report gaps without repairing them.

STATUS keeps the owner-facing position: stage, availability, actual use, blockers, pending
decision, single next action and concise evidence pointers. Detailed counters, test totals and
completed follow-up narratives stay in their authoritative records. HANDOVER is a resumption
snapshot, not another current procedure or next-action list.

### Bare-template maintenance history

For a verified bare reusable harness, the [clean-harness skill](../.agents/skills/clean-harness/SKILL.md)
may keep the current template clean while preserving completed harness development records in Git.
This exception permits removal of current-tree copies only after their exact content, approvals,
evidence, cumulative attempts and final report are committed and recovery is verified. Archived
approval content remains immutable in retained Git history. Do not rewrite history to clean a starter.

Routine closeout cleanup is included in an approved harness-maintenance outcome when records belong
only to that completed outcome, the exact remove/reset manifest has been checked, recovery is verified,
and no active task, unresolved obligation, exhausted retry allowance, user data or unknown ownership is
hidden. No second cleanup approval is needed for that covered outcome. Anything outside these conditions
uses the ordinary approval procedure; folder names alone never establish permission to remove content.
This is not standing authority to delete working data or established-project records.

Commit durable, public-safe evidence from scratch work into normal maintenance records before cleaning
it; ignored .local files are not Git backups. Never force-add secrets, private data or unknown recovery
material. Leave such files untouched and resolve their disposition separately. Inspect all outgoing
Git history before a first public upload: removing a file later does not remove its earlier contents.
Verify the approved remote commit before claiming off-machine recovery; local commits alone are not backup.
Missing Git or failed recovery blocks removal, not safe read-only investigation.

Work on a maintenance branch while records are active. Keep the published default branch at its
last verified clean starter commit; do not push an active maintenance checkpoint to that branch.
A maintenance branch may be backed up only within the approved destination and privacy scope.
Advance the default branch only to a reviewed clean starter commit, preserving ancestor evidence.
Keep active records until complete. After the evidence checkpoint, reset only reviewed harness-specific
startup content and remove only manifested completed maintenance records. Keep reusable procedures,
placeholders, current limitations and changelog revision summaries. A separate clean export may omit
active maintenance records while the development workspace retains them; do not pretend active work is done.
Keep backup/account configuration for this harness in Git-local configuration and retained maintenance
history, not in new-project defaults. Preserve still-needed obligations in current records until closed.

For later harness maintenance, locate decisions and cumulative attempts with Git history, including
removed paths (for example git log --all -- docs/decisions modules). Use the next unused decision ID
in that lineage. An export without Git retains version summaries only and carries no historical approval;
obtain the source repository history before resuming an old maintenance task. Pre-Git evidence is not
claimed as migrated; unknown historical attempts remain unknown. New projects start their own lineage
and inherit no maintenance, spending, service, transfer or release permission.

This exception never resets an established project's records or gates. For an established project,
prepare a separate template export without altering its source, data or history.

### Project tiers

The tier is recommended in the first decision brief, recorded in `PROJECT_RULES.md`, and can be
changed later by a brief.

- **Lite**: a small application with one main purpose, one to three modules, no regulated or highly
  sensitive data, and few external services. It **omits** ADRs (archived decision briefs are the
  decision record), a separate `ARCHITECTURE.md` (use the short overview section in
  `TECH_STACK.md`), and contract documents (unless two modules exchange data, in which case
  write one short contract). `TESTING_STRATEGY.md` covers unit tests, one end-to-end check of the
  main workflow, and regression checks.
- **Standard**: everything in this harness.

Both tiers always keep: `PROJECT_RULES.md`, `STATUS.md`, `ROADMAP.md`, `REQUIREMENTS.md`,
`TECH_STACK.md`, `TESTING_STRATEGY.md`, `HANDOVER.md`, `DECISION_BRIEF.md`, archived briefs, and
module `SPEC.md` / `STATE.md` files. Create `OWNER_GUIDE.md` from its template when setting up the
project; make it usable by M1. Create `MAINTENANCE.md` at first release/local handover, or earlier
if operational use without a handover is discovered (section 9).

Lite records may contain only applicable headings, concise entries and links; omit unused template
sections instead of filling repeated boilerplate. Retain required facts, approvals and evidence.
Use `LITE_TRIAL.md` to assess the owner's experience during a disposable trial or existing M1/release
checks, with consent and synthetic data. Record observations in the M1 checkpoint in `ROADMAP.md`;
do not invent a novice trial from an agent walkthrough. This adds no separate routine approval gate.

The agent maintains engineering records. The owner's normal interface is the conversation, the
current decision brief and the latest plain-English report; offer the owner guide when needed.
Use concise Lite records and links, not empty boilerplate or repeated facts. Spending ceilings live
only in `PROJECT_RULES.md`; approved briefs retain historical snapshots of what was authorised.

### Conflicting records

If records conflict, do not silently guess. Identify the conflict, establish which record is most
recently approved, and ask for clarification if authority is unclear. Approved decisions and the
actual repository state take precedence over stale summaries. Keep records concise and current.
Do not create documentation for its own sake.
