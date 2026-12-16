## 16. Session start and end

For delivery, apply [milestone recording and checks](MILESTONE_REVIEW.md) before work and at closeout. Reconcile known identities, due obligations and interrupted work. Record entry before delivery and finish once at the safe boundary. Check triggers before selecting the next action. Read-only requests never write markers.

### Time-sensitive duties

At entry, when a duty arises, before a wait, long step or handoff and on return, check what continues during a pause. Ordinary planning can wait for the owner. Give no countdown or warning for a response that can safely wait. Keep one pending question and never infer consent from silence.

For a real continuing obligation, identify the trigger, time zone, cutoff or uncertainty, responsible actor, necessary authority and closure evidence in the existing record. Before starting the exposure explain what must happen even if contact is lost. Alert the owner while action is still possible if authority is missing, the cutoff is uncertain or waiting could leave insufficient time to act and verify. State what continues, the consequence and who can do what now. Preserve the original limit on resumption. Report material changes including overdue or unverified closure. Never assume a fresh window.

Prioritise authorised safety actions. Apply [decision interruption rules](03-approvals.md#scope-and-interruptions), respect refusals and hold dependent work. Unrelated safe work may continue. This grants no file access, scheduling or monitoring outside an active session. Read-only sessions report only.

### Session checks

At session start (including when going straight to an action skill):

1. Read this file, `PROJECT_RULES.md` and the root status/roadmap records.
2. Inspect repository and Git state.
3. Identify the active stage and relevant module.
   Establish actual operational use and protected installation/data under section 9, even if a local
   application is labelled only Ready to try locally. Read-only requests report gaps without repairs.
4. Read only the specifications, contracts, source files and decisions needed for the task.
5. Summarise current status, backup status, and the next safe action.
6. Give fresh-chat advice where section 4 calls for it, without starting a new chat. Preserve existing
   attempts and approvals before continuing work.

For `status-report`, these checks, the summary and section 4's filled-in reminder are the entire
task. Include the reminder for the next activity, then stop. Do not alter files or proceed to work. Describe stale or conflicting records and recommend a correction without making it.

At the end of a meaningful session:

Apply [automatic rotation at authorised writer closeout](VOLUMES.md#normal-closeout) before appending module evidence. Read-only sessions never stage changes.

For sessions that changed the project, apply [record triggers](05-records.md#required-document-treatments) and [the recovery boundaries](OUTCOMES.md#3-protect-recoverability-at-the-right-boundary). Reconcile all affected records. Write only changed facts and mandatory checkpoint entries. An internal challenge alone does not create another session, handover, commit or backup. Read-only work still writes nothing.

1. Update the module `STATE.md` with work completed, commands run and actual test outcomes,
   defects and blockers.
2. Update `STATUS.md` for changed position, next action, mandatory counters or verification and recovery pointers.
3. Replace `HANDOVER.md` with the latest concise narrative and current resumption notes. Carry
   forward unresolved context only after checking that it remains true; move lasting facts to their
   authoritative records before removing them from the handover.
4. For changed milestone facts, gates or required scope history, update `ROADMAP.md` using [record preservation](05-records.md#preserving-records-during-updates).
   Check removed content and inbound evidence references as well as current status; do not replace
   an established plan with a fresh template or leave proof pointing only to an old handover.
5. Apply [record reconciliation](09-completion.md#reconcile-current-records-with-delivered-work)
   to affected specifications, requirements, contracts and plans as well as progress records.
   Check current instructions and evidence across the active card, module STATE obligations,
   STATUS, ROADMAP and HANDOVER: task status, blockers, applicable approvals/limits, availability,
   actual use and cleanup/recovery duties must agree. Label superseded directions as historical;
   preserve evidence and attempts. Follow links to verify meaning, not just file existence.
   Update order alone does not guarantee consistency: after interruption reconcile actual files,
   Git/runtime evidence and records before dependent action. Use available focused checks and
   review; no particular checker script is required, and never report an unrun check as passed.
   Follow [record validation](RECORD_VALIDATION.md): run focused supported mechanical checks where
   available, disclose missing coverage and review prose/authority/evidence semantically. Read-only
   requests only report; authorised factual corrections preserve scope, history and concurrent edits.
6. For a harness amendment, run the [compatibility check](COMPATIBILITY.md) and record drift or coverage gaps before closeout. Leave the repository in a clear, recoverable state. Check [backup timing](12-recovery.md#backup-timing) and distinguish planned local accumulation from overdue recovery. Apply [session-closeout backup verification](12-recovery.md#session-closeout-verification): verify a covered remote checkpoint or explicitly record local-only coverage and the next recovery action. Do not imply ignored evidence or working data is backed up by a code push.

Check the [required document treatments](05-records.md#required-document-treatments) for affected
records at closeout. Keep obligations before history, refresh links and current applicability, and
apply [application harness record separation](05-records.md#harness-installation-records-in-application-projects)
instead of appending completed-update narratives to product summaries.

For each amendment to the reusable source harness, include [clean starter publication](../.agents/skills/clean-harness/SKILL.md#publish-the-clean-starter) in normal closeout. Report the verified default revision or explicitly mark publication pending with the blocker. This step never publishes a project using the harness.

For approved bare-template maintenance cleanup, apply the narrow [Git maintenance-history exception](05-records.md#bare-template-maintenance-history) to record locations and retained history; all other duties remain.

Do not load historical chat logs by default. If information is missing from project records, ask the
user or inspect the relevant repository history; do not invent it.
