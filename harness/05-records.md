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
| Current application harness installation and adaptation pointers | `docs/harness/INSTALLATION.md` (settings/authority/evidence remain in their existing homes) |

For example: record a test result once, in the module's `STATE.md`. `STATUS.md` and `HANDOVER.md`
carry only the overall outcome and a pointer. Do not append earlier handovers or use the latest
handover as a second home for lasting constraints, approvals, debugging history or the next action.

### Preserving records during updates

Apply this procedure before any project-record edit, replacement, move or removal, including
initialisation, harness installation/upgrades, Lite simplification and session closeout. A template
is a starting structure, not permission to discard content already in a project. File extensions,
headings or a clean Git status do not establish that text is disposable boilerplate.

1. **Read and classify before writing.** Read the complete affected section with its governing
   context. Before a whole-file replacement, read the entire existing file; a truncated read,
   remembered summary or template is insufficient. Distinguish reusable instructions, approved
   project constraints/criteria, historical evidence, unresolved duties, current summary values
   and genuinely unused placeholders. Inspect inbound references when moving/removing content
   or replacing a summary that other records cite.
2. **Preserve the actual original.** Inspect Git and existing user edits under section 12. Ensure
   the content being changed is recoverable in Git or a verified local copy, including uncommitted
   content; HEAD alone is not a copy of unsaved changes. Never copy secrets into tracked evidence.
   Missing original content, uncertain ownership or an incomplete read stops the affected mutation
   until safely resolved. Read-only reviews report the gap without repairs.
3. **Edit narrowly by default.** Populate placeholders and update affected entries in place. A
   whole-file rewrite is allowed only with a before/after accounting of protected content: retained,
   moved to a named durable home with references updated, or superseded under identified authority.
   Do not silently drop unfamiliar headings, legends, gates, exclusions or old entries. Preserve
   meaning, not necessarily identical formatting. Routine factual updates within approved scope
   need no additional owner approval; changing an operating rule or approved baseline still does.
4. **Keep authority and evidence available.** Preserve archived decisions under section 3; do not
   delete them or move them out of an established project's current records merely because Git
   can recover them. Preserve prior results, cumulative attempts and unresolved obligations in
   their authoritative records. Mark superseded directions historical and link the current version.
   Git recovery is a fallback, not permission to remove required information. The bare-template
   maintenance exception below applies only to its verified scope, never an established project.
5. **Verify the diff and the readers.** Compare against the actual pre-edit content, explicitly
   reviewing deletions as well as additions. Check instructions, limits, criteria, history, gates
   and unresolved duties for unexplained loss; follow changed/inbound references to the relevant
   content, not merely an existing file. A heading/link checker alone cannot prove preservation.
   Resolve unexplained loss before accepting the edit or claiming completion. At a meaningful
   checkpoint record the checked scope, relocations/supersessions and remaining gaps concisely in
   the existing module STATE. After interruption, reconcile actual saved files and originals first;
   do not replay a whole-file write from stale context.

**Durable rules and project content.** Reusable definitions and operating instructions belong in
`harness/` or the owning skill. Editable records link to them and hold project-specific facts.
Roadmap notation is defined below; defect severity is defined in
[debugging policy](13-debugging.md#defect-severity). When adopting legacy records, retain embedded
instructions until their complete meaning is preserved in a durable home and readers are updated;
do not remove them solely because this newer convention exists. Moving/changing harness rules
remains subject to section 10(11).

**Replaceable summaries.** STATUS may refresh its current position; HANDOVER may be replaced under
section 4. DECISION_BRIEF resets after resolution and archiving. An [owner-directed suspension](03-approvals.md#scope-and-interruptions) preserves the unresolved original for return. These are
bounded exceptions for current presentation, not deletion authority for lasting facts. Before
replacement, relocate any sole evidence/constraint into its proper durable record and update
inbound citations. A completed roadmap check must not cite a rolling handover as its only proof.
Preserve the prior snapshot for recovery. Keep pending brief response history until resolved.

**Initialisation and Lite.** Unfilled examples and genuinely unused optional sections may be adapted
or omitted. Required controls, populated records, approval conditions and evidence are not unused
placeholders. Preserve project-specific requirements even when an incoming template lacks them.

### Roadmap status definitions

- `[ ]` Not started
- `[~]` In progress
- `[x]` Complete with evidence
- `[!]` Blocked
- `[-]` Deferred or removed, with rationale and applicable approval

A checkbox is a summary, not evidence. Link completed checks to the authoritative module STATE
or other durable evidence record. A status change does not waive acceptance criteria, owner
checkpoints or release approval. Keep milestone dependencies, the M1 owner checkpoint, release
scope/gates and scope-change history when customising a roadmap. Other task/criterion status
schemes keep their own defined meanings; explain legacy notation rather than silently reinterpreting it.

At internal transitions use [change-driven record updates](OUTCOMES.md#5-update-only-records-whose-facts-changed). Put intermediate evidence and attempts in STATE, a changed executable plan in the plan, and a ready permission question in the brief. Refresh STATUS only for actual project position, next action, counters, pending decisions, blockers or coverage. Keep the roadmap for milestone scope, sequencing, criteria, real progress and required change history. Replace HANDOVER at real checkpoints, transfers and pauses. A full Module Report belongs at whole-piece completion. A role change alone does not require every summary to be rewritten.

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

### Keep the reading path short

At an existing checkpoint, update the pointer for a duty when its evidence changes. Add a
top-level pointer only for a new live duty, dependency or required navigation subject. Group
supporting links by subject below the index. Keep the actual risk, original deadline, stop and
return condition visible or directly linked. Keep the current and previous evidence immediately
reachable. Use stable headings and direct links to original results. Avoid chains of summaries.
On closure, retain the result under its subject and remove only the obsolete navigation after
checking for surviving obligations and inbound links. No evidence moves under this rule.

Keep each fact in its owning record. Link to STATUS from a fresh handover for the current action
and recovery position. Replace old directions instead of stacking snapshots. Give the source
and the change once when an approval supersedes a stop. Retain the earlier evidence at its anchor.
When handling Markdown preserve the original encoding, line endings and unchanged text. Check
non-ASCII characters and exact replies against the reviewed original before archiving.

During normal record checks compare the first current and previous links and [navigation coverage](RECORD_VALIDATION.md#navigation-checks)
with the previous checkpoint when available. If the active index grows without new duties, or the
same direction occurs in several places, consolidate pointers at the source. Keep full attempt and
verification evidence. At inspection pressure, use [linked history](#linked-module-history)
only within its eligibility rules. If protected material prevents safe separation, report the
remaining headroom and propose a reader-compatible change before reaching the limit. No automatic
archive, new quota, parallel register or permission based on file size. Read-only work reports only.

At each write, retain the changed fact and its evidence once. For example, a task result belongs in STATE, the ledger links to it and STATUS changes only for a changed position or required counter. HANDOVER points back to the resumption hazard. Avoid repeating successful guard checks, unchanged exclusions or earlier chronology in each narrative. Keep mandatory evidence, exact approvals and readable words with normal spacing.

Keep a finished result under its own stable heading, separate from continuing duties and dispatch notes. Link both ways where the dependency matters. Never detach an event from its evidence or reclassify mixed work as closed. At the existing checkpoint compare the [navigation measures](RECORD_VALIDATION.md#navigation-checks) and actual reading path with the last version. Consolidate redundant pointers under [preservation](#preserving-records-during-updates). Protect every unique fact, current and previous result, link, attempt and deadline. Use only the [authorised history method](#linked-module-history) for eligible evidence.

### Plan navigation

Plans with task ledgers keep a compact navigation section near the top. Link to the active
continuation (or main scope), its ledger, current task card, previous relevant card and evidence,
shared handoff/boundaries and the module STATE current obligations. Use stable headings/anchors;
include applicable shared limits outside the active continuation through their authoritative links.
The index contains pointers, not copied task status, criteria, approvals or a second next-action list.
The ledger owns task status and STATUS owns the project's next action. Where no current or previous
card exists, say None and link the authoritative completion/pause/entry record; a pause does not
make a retained card runnable. If several continuations remain open, index their relevant duties
without declaring a second project next action.

Create/update navigation during planning and reconcile it when a task advances, a card is refined,
a continuation changes or work pauses/completes. Check it against the actual ledger, cards, STATE
obligations and STATUS before checkpointing. Keep later cards as outlines until they become next,
under the existing module/planning rules; navigation adds no planning pass or approval gate.

Distinguish completed work (whose criteria/constraints may still apply) from superseded directions
(which must not be replayed). Label their scope clearly and point to current guidance without
renumbering tasks or breaking existing anchors; retain compatibility anchors when renaming a
heading. Preserve approvals, evidence, cumulative attempts and all still-applicable obligations.

Navigation never replaces the loading protocol or makes its links an exhaustive reading list.
Missing, stale or ambiguous pointers require broader reading and reconciliation against authoritative
records before dependent action, not assumed permission or closed obligations. Legacy plans remain
valid without an index: derive the reading set conservatively and add/update navigation during
relevant authorised edits, not a mandatory bulk conversion. Keep the ledger and cards in the module
plan; file length, context usage or anticipated compaction alone do not justify splitting tasks or
files, deleting history, imposing a size target or weakening required reading.

### Linked module history

For adopted modules apply [automatic evidence rotation](VOLUMES.md). It permits verified closed milestone sections with their events to move together. All other exclusions remain. The following legacy separation method continues for unconverted records.

Keep the current obligations first and group them by outstanding work, including blockers, cumulative attempts, original deadlines, prior evidence, recovery and review gates. Refresh this view as duties open, change or close. Keep completed navigation below it, grouped by subject or period. During normal reconciliation check the first current and previous evidence links, contradictory current directions, duplicated narratives and inspection headroom. Record the result once and link from elsewhere.

The [record checker](RECORD_VALIDATION.md#navigation-checks) advises at 75% of its inspection limit. Assess earlier if competing directions or repeated reading obstruct resumption. Do not repeat an unchanged, assessed warning to the owner. File size alone never requires a move or task split.

Only after a separate candidate pilot demonstrably reduces the active file, preserves all historical citations and passes a fresh review of outstanding duties may the method be reused. During a safe authorised checkpoint with a demonstrated access problem:

1. Select only complete, closed verification narratives. Preserve the entire original including working edits. Exclude mixed or uncertain sections, protected inputs, current directions, unresolved duties, necessary attempt history, approvals and active limits, milestone events and their evidence sections. The ledger, cards and decision archives stay in place.
2. Treat `STATE-history-YYYY-MM.md` beside the module STATE as part of that record. Group by period and subject. Start a numbered volume at a closed-work boundary before the next group would exceed the inspection limit. Never create one file per session or a second task ledger.
3. Inventory readers, all inbound and outbound links, heading suffixes, anchors and fingerprints. Preserve every original target with a direct link to its exact result. New citations link straight to the result. Repair relative links in editable records, never an archived decision. Put the volume index below current obligations and the old-to-new mapping with existing maintenance evidence.
4. Compare unchanged content byte for byte or by hash. Review any link edits and recheck all affected readers, deadlines, counts and evidence against the original. Inspect both the current record and relevant volumes on relocation or reuse. If a check fails, leave the section in place and report the limit. Use scoped manual review for oversized records. Never discard evidence or increase the limit to silence a warning.

### Required document treatments

Apply this fixed matrix by document type; these are requirements, not optional examples. Put the
specified navigation immediately after the title/introduction. Navigation contains descriptive
links to authoritative sections/records, not copied statuses, criteria, commands or approvals.
Use explicit None with a reason where a named category is inapplicable; Unknown remains unresolved.
Keep existing identifiers/anchors and the preservation procedure above. No size threshold applies.

| Document | Required treatment | Refresh/check trigger |
|---|---|---|
| ROADMAP | Top links to milestones, dependencies/sequencing, owner/release gates and scope-change history. Milestone status stays in its milestone; STATUS owns the next action. Separate current delivery direction from dated change history. | Milestone, dependency, gate or scope change; affected checkpoint |
| IMPLEMENTATION_PLAN with a ledger | Use [Plan navigation](#plan-navigation); single-session plans keep their concise handoff without a forced ledger/navigation block. | Planning, refinement, task/continuation transition or pause/completion |
| Module STATE | Current obligations index immediately after introduction, before run/session history. Link unresolved duties, relevant cumulative attempts, current evidence and required reviews; never prepend new run narratives ahead of it. | Result, defect, obligation or run change; every affected checkpoint |
| REQUIREMENTS | Top subject links to current baseline/scope, functional and non-functional criteria, data/constraints, open questions and approved-change references. Distinguish proposed additions from approved requirements and superseded descriptions. | Requirement/approval/scope change; affected checkpoint |
| Module SPEC | Top subject links to outcome/scope, criteria, design/contracts, verification/owner checks, risks/open questions and change history. Keep current design distinguishable from superseded design. | Design, interface, criterion or approval change; affected checkpoint |
| TESTING_STRATEGY | Top links to current checks by component/scope, proposed/unverified checks, data/safety constraints and retained historical procedures. Label each procedure's applicability; historical commands do not become current merely by being retained. | Check, command, environment or scope change; affected checkpoint |
| STATUS | Concise current position, availability, actual use, blockers/pending decision, single next action and evidence/recovery pointers. No appended session or completed-installation diary. | Material position change; meaningful checkpoint |
| HANDOVER | Replace with a concise current resumption snapshot, preserving its predecessor and relocating any unique lasting fact first. Keep only constraints/context needed for resumption and links to durable evidence; no accumulating completed-update narratives. | Meaningful checkpoint, interruption reconciliation or pause |
| Archived decisions | Preserve immutable approval units and existing exceptions. Navigate through a decision index where one exists; do not add navigation or rewrite approved text inside archives. | Update index references when archiving; no archive retrofit |

At affected checkpoints apply [navigation checks](RECORD_VALIDATION.md#navigation-checks) and reconcile the actual linked guidance. New records/templates use this matrix. Existing records adopt it during relevant authorised edits;
no automatic bulk migration or extra approval gate. Read-only reviews report deviations without
repair. Missing/stale/ambiguous navigation expands reading before dependent action; absence never
closes a duty. Verify actual destinations and applicability, not just file existence. Reconcile
statements presented as current against approved authority and observed state; a historical label
must not hide an unresolved requirement, permission condition, defect or recovery obligation.
Other document types keep their established ownership; this matrix is not a universal index mandate.

### Harness installation records in application projects

In an application project receiving harness updates, maintain one concise current installation record
at docs/harness/INSTALLATION.md: installed baseline/selective amendments, source provenance, applicable
project adaptations (links to their authoritative settings/decisions), unresolved installation issues
and recovery/evidence pointers. It is not a chronological rollout diary or a new authority source.
PROJECT_RULES continues to own actual settings/limits; archived decisions own approval wording and
existing maintenance STATE records own detailed results/attempts. Use the installation record as their
navigation home, not duplicated evidence. Generic development history remains with the source harness.

Routine harness-only updates must not add update-history entries to the application's ROADMAP,
STATUS, HANDOVER or PROJECT_RULES. This is the explicit exception to ordinary product scope-change
logging: preserve the request/approval in its required decision record and link it from the current
installation snapshot. Update current settings only where actually changed; do not append a rollout
story. Do not create application feature modules/tasks just to mirror generic source-harness work.
Keep necessary project-specific merge/verification evidence and unresolved duties in their proper
existing record; the installation snapshot points there. Actual product requirement/behaviour changes
still use the ordinary product change records. The source-harness development repository follows its
normal project-record duties. This exception changes record placement, never approval or verification.

STATUS mentions a harness issue only while it affects current project work. HANDOVER includes only
harness facts needed for resumption. ROADMAP retains product milestones/dependencies and relevant
unresolved gates, not repeated completed harness-update narratives. PROJECT_RULES retains current
settings and applicable authority/constraints rather than an installation diary. Once an update is
complete, remove duplicate summaries under the preservation procedure: locate unique facts first,
retain or relocate them to their proper home, preserve old snapshots and reconcile inbound links.
Archived approvals, sole evidence, cumulative attempts and unresolved duties are not disposable.
Do not copy generic source-development records into the application merely to prove installation;
record the exact reviewed source revision and project-specific merge/verification result instead.
A source harness being developed is itself the project: its own maintenance history remains valid
project evidence. These rules do not authorise deleting history or exporting private evidence.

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

### Record validation

Apply [record validation](RECORD_VALIDATION.md) during authorised planning/closeout and requested
reviews: scoped mechanical checks plus semantic reconciliation of criteria, tasks, evidence and
summaries. Report unsupported/legacy coverage honestly. Findings guide investigation; they never
change authority or repair files automatically. Preserve historical evidence and one home per fact.
