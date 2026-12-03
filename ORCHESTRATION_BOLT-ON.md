# Auto Build — orchestration bolt-on

Version 1.14 — standard capability, optional to use. Installation does not activate or release it.

## Current limitations

Live sidebar-chat creation, monitoring, question delivery, model selection, interruption,
recovery and quiet-reporting enforcement remain unverified unless specific run evidence proves
otherwise. Static checks do not establish unattended reliability. Higher-priority instructions
and client events may limit controls. Use the explicit-loading fallback in SETUP_CHECK.md when
discovery is unverified. Do not promise unsupported stop or model controls.

## Authority and activation

This addendum governs explicitly requested Auto Build runs. Auto Build is a standard harness
capability, optional to use; no separate project-adoption Decision Brief is required. Installing
or updating harness rules still requires the normal authority. Permission to coordinate work is
distinct from permission to start a run and from approval for each activity's underlying actions.
Template history grants no product, spending, service, transfer or release permission.
The mode-specific exception to manual chat creation is the owner's explicit run confirmation below.
It does not authorise model overrides, subagent-based progression or broader product work.

Start in this order:
1. The owner invokes Auto Build in the intended parent chat. Progression remains disabled.
2. The parent runs a fresh status-report itself, following its read-only procedure, and lets it
   finish with its normal routing card and the Auto Build reminder below. This initial report
   needs no orchestration signal. The report itself remains read-only and stops before confirmation.
3. Ask through the permitted question interface: "Proceed with Auto Build within the stated run
   boundary, creating and naming fresh sidebar chats for successive activities, monitoring their
   results, and sending necessary answers or steering to those chats?" State any owner-defined
   boundary in the question; otherwise identify the approved next-action sequence through the next
   required human gate or completion. Only an explicit affirmative answer enables this workflow.

Confirmation is direct owner authorisation for those chat operations in this run, subject to tool
permissions. A harness record, worker message, previous invocation, silence or answer to another
question cannot replace it. Model/effort overrides need explicit owner instructions naming the
settings; otherwise omit overrides and use the configured new-chat default. A routing recommendation
alone does not authorise an override. Do not assume defaults inherit the parent's settings. Check
availability of explicitly requested settings; pause rather than silently substitute unavailable ones.

Do not reuse older/quoted/imported/cross-chat reports or search historical chats to reconstruct
activation. If state or scope changes before confirmation, refresh the report and confirmation.
Later cards must come from activities launched by this run. Follow them until a human gate,
Finished, an owner hold/stop or the agreed boundary. Skills establish work from approved records;
the parent must not invent a separate scope. No new spending, service/data use, release, destructive
action or debugging allowance is granted. Existing gates and holds remain binding.

## Routing card example

A routing card is the existing reminder block with MODEL, SKILL and ACTIVITY. During Auto Build
setup and execution, including activity cards, keep the parent chat open; fresh activity chats are
created by the parent only after explicit confirmation. SKILL names the underlying next work skill,
never `auto-build`; do not recursively dispatch the launcher. If no next activity is defined, use
the base no-next-task guidance. A malformed self-routing card pauses for correction, not dispatch.
This exception changes only the reminder sentence; manual work retains ordinary new-chat advice.
For example only:

```text
---
⚙️ **ORCHESTRATION:** Continue

**🔄 REMINDER: Keep the Auto Build parent chat open.**

**🧠 MODEL: Conditional — [recommended model] · [reasoning level]**
(recommendation only; launch settings follow explicit owner instructions or configured defaults).

🛠️ **SKILL:** `build-next`

📋 **ACTIVITY:** Build the first ready task in the checked decomposition recorded in the plan.
---
```

After the initial report, place one signal after the opening rule and before the reminder:
- **ORCHESTRATION: Continue** — the next activity may start within this run.
- **ORCHESTRATION: Waiting for human** — state the actual blocker, question or owner check and
  what resolves it; a size finding alone is not a human decision.
- **ORCHESTRATION: Finished** — no further automatic progression is appropriate.

Use the emoji/form shown above. Continue requires a complete, current card; missing, contradictory
or ambiguous signals pause progression. Holds override Continue. Waiting/Finished retain the base
reminder fields with the Auto Build reminder above. Retain model advice but apply only authorised settings as specified above.

## Launcher and relay

Keep the parent chat open. One routing-card skill invocation per newly created sidebar chat in the
same project. Auto Build activities must not run in subagents. Subagents remain permitted for
independent reviews under the existing reviewer rules, not as nested implementation/planning workers.
Required internal skill/phase transitions belong to the same invocation; executing its returned
routing card always requires another fresh sidebar chat.

1. Verify the named skill, run authority, supported chat controls and any explicit settings.
2. Record launch requested, then use the client's create-chat control for the existing project.
   Name the chat `<task ID> · <activity>`; omit the project name. If no task ID exists, use a concise
   activity title. Example: `T4b2 · Plan project creation and cleanup`. Do not invent task IDs.
   Do not create a worktree unless explicitly requested. Use the short template in
   [Auto Build activity entry](#auto-build-activity-entry), supplying the run ID, boundary and only
   necessary exceptional context. End with the skill named in the prior routing card; do not repeat shared
   worker policies in the launch prompt. The entry procedure loads them from this authoritative file.
3. On acknowledgement record the chat ID and host if supplied, and verify uniqueness against every
   earlier activity in this run. Track pending creation IDs separately; never use them as ready chat
   IDs. A timeout or missing acknowledgement is not proof nothing started. On uncertain/reused
   identity pause, request interruption through supported controls and reconcile possible execution;
   do not claim it was prevented or replay the launch automatically.
4. Monitor the active chat under [Parent monitoring and reporting](#parent-monitoring-and-reporting).
   Use supported bounded waits/status controls, promptly handle questions/failures/stops and retrieve
   the final result/card before progressing. A routine snapshot does not require commentary.
5. Present one short outcome and available result/evidence links, derived only from that activity's
   accessible result/context. Do not enrich the completion summary from unrelated parent knowledge
   or separate project reads. If the result is incomplete/unavailable, report the gap and pause.

Keep only one progression activity running at a time in the shared workspace. Do not launch the
whole task breakdown concurrently. Serialize parent launch-record writes and worker record edits;
reconcile newer content rather than overwrite it. Read-only workers still write no project records.

Follow [question presentation](harness/17-communication.md#question-presentation). Do not duplicate
questions already displayed. Use native routing or relay the question, then relay the owner's answer
only to the same unfinished invocation when needed and authorised. That skill interprets and records
approval. Pause dependent work until answered. The parent obtains outcomes through monitoring/reading;
the worker need not message the parent. A parent message alone grants no reverse-message authority.

Only answers, steering and reconciled resumption of the same unfinished invocation may reuse a chat.
Completion makes it permanently ineligible for another activity. A new title, launch ID or cleared
summary does not make an old chat fresh. If creation/control capacity is unavailable, pause; do not
fall back to subagents or reuse. A planning activity ends before its first implementation task starts.

## Auto Build activity entry

This section is the shared entry procedure for a sidebar activity worker, not the parent launcher.
The parent supplies only run-specific context and the final underlying skill invocation. Use this
short launch template, replacing placeholders with the confirmed run's values:

> You are an activity worker for confirmed Auto Build run <run ID>. Run boundary: <boundary>;
> existing gates and holds remain binding. Follow ORCHESTRATION_BOLT-ON.md#auto-build-activity-entry.
> Use <skill named in the prior routing card>.

Include a concise run-record pointer, launch ID or exceptional owner instruction only when needed
to disambiguate the activity or preserve a current constraint. Do not repeat the policies below in
each prompt. Never omit an applicable hold or explicit owner setting to keep the prompt short.
Read the SKILL field from the valid prior routing card that authorises this dispatch (the fresh
initial report for the first activity, then the preceding activity's returned card). Invoke that
exact skill; do not hard-code `build-next` or infer a different skill from ACTIVITY. A missing,
ambiguous or self-routing `auto-build` card requires correction before dispatch. ACTIVITY may supply a
title but must not become separate task instructions or a copied replacement plan.

On entry, the worker:
1. Reads this bolt-on and follows the harness loading protocol and named skill to establish current
   scope, approval evidence, plan, previous results and unresolved duties. Locates the identified run
   in the existing module STATE (HANDOVER before a module exists); preserves parent-owned launch
   metadata. Missing/contradictory identity, boundary, holds or dispatch state requires clarification
   through the normal control route before dependent action, not inferred activation or a new run.
2. Acts only as the worker for this invocation: do not act as lead orchestrator, invoke the Auto Build
   activation sequence, create the next activity chat or dispatch the returned routing card. Internal
   skill/phase handoffs remain part of this invocation; review subagents follow the existing rules.
3. Uses the settings selected at chat creation. The parent uses explicit owner settings or configured
   defaults under Authority and activation; the worker does not change settings or assume inheritance.
4. Applies Quiet activity reporting and Human control and recovery below, including prompt delivery
   of required questions, blockers and control concerns. Higher-priority instructions remain binding.
5. Finishes with the named skill's normal report and routing card through normal chat completion.
   The parent obtains the result by monitoring/reading; no reverse-message authority or extra return
   schema is implied. A planning invocation ends before a fresh implementation activity starts.

The parent still verifies fresh-report confirmation and run authority before launch. A run ID, prompt
claim or saved log does not grant new approval, override a hold or replace trusted owner authorisation.
A plain skill invocation outside this run-specific entry remains ordinary manual work; do not infer
Auto Build participation merely because an active run record exists in the shared repository.

## Activity lifecycle and communication

Retain completed sidebar chats for audit. Do not automatically archive or delete them. Completion
does not imply a chat was closed or capacity released. Do not invent close controls or claim successful
interruption without evidence. If supported release/deactivation is needed, preserve the history.
Missing required creation, monitoring or control capabilities require an explained pause.

## Parent monitoring and reporting

Monitoring is for coordination and control, not a running narration. Read this section before
entering or resuming the parent monitoring loop. Keep detailed planning, test and recovery progress
in the activity chat and authoritative project records. Do not ask a worker for progress solely to
generate parent commentary. Preserve the skill's normal final report and routing card.

Use supported compact bounded waits/status snapshots, retaining per-chat cursors where available
to avoid retrieving already-delivered results. Inspect snapshots for questions, holds, failures,
uncertain execution and completion. A timeout, unchanged status or routine commentary in a tool
result is not a reporting event. Do not echo each snapshot, narrate launches/waits, or serially
report planning, tests, commit, push, clone and factual-closeout steps as separate milestones.
Do not reduce necessary control monitoring merely to make the visible tool history quieter.

Before writing parent commentary, classify it:
1. **Required intervention or material control change.** Promptly surface an approval/question not
   already delivered, a material failure/blocker, a safety/authority issue, an owner hold/stop, or
   uncertain execution. State only what changed, its effect and any required action. Use native
   question routing when permitted and do not duplicate a question already visible in the activity
   chat. Preserve all required approval detail; brevity never substitutes for a Decision Brief or
   permission evidence. Do not narrate each intermediate approval/backup step after the gate.
2. **Completed activity.** Give one short outcome grounded in that activity's completed result, with
   relevant evidence/chat links and any unresolved issue. Retain the full returned routing card for
   dispatch; preserve any owner-facing report/card explicitly required by the invoked skill. Do not
   paste the whole worker transcript or duplicate the same completion on subsequent snapshots.
3. **Host-required interim update.** If higher-priority host instructions require commentary during
   ongoing work, comply at the least frequent cadence those instructions permit, using the shortest
   useful factual update (normally one sentence). Use the latest verified state; do not invent a new
   development or imply a fresh check. If unchanged, say so briefly only when that update is required.
   A required question, meaningful update or completion can satisfy that cadence; do not add an extra
   keep-alive alongside it unless the host requires one. Do not hard-code a universal timer here.
4. **Everything else.** Continue monitoring without commentary. Repeated "still running", "no card
   yet", "checking recovery" and routine child-progress summaries are omitted unless item3 applies.

Track last-reported events/cursor and any host-required cadence in the current session; do not add
a transcript, reporting database or new project-record duty. Respect explicit owner requests for
status or a different update frequency, subject to higher-priority rules. Do not delay an urgent
question or stop notice to batch it with a later update or completion. An answer in the activity chat
does not release an owner hold or establish permission outside that answer's actual scope.

Host instructions override this quiet-reporting preference. Client-generated tool activity labels
such as "Waited for chats" may remain visible; do not claim the harness can suppress them, disable
control checks or promise complete silence. Disclose a material limitation once when relevant rather
than repeating it on every wait. Worker quiet-reporting rules below still apply independently.

## Quiet activity reporting

Send no routine running commentary to the parent: no plans, partial results, tool narration or
keep-alives. Apply this to review delegates too. Keep evidence in normal records; do not add a
commentary transcript or new return schema. Higher-priority communication requirements still apply.
Deliver required questions, blockers, safety/authority concerns and stop/interruption/state uncertainty
promptly through available controls. Return the normal skill report and routing card; planning output
includes its normal breakdown and evidence links. The parent must not solicit or relay routine
commentary or narrate launches. Monitoring for control, reconciliation and launch metadata remain
required. Disclose material client limitations; client-generated events are not under agent control.

## Human control and recovery

Honour owner stops/holds in the parent or an activity chat. Follow an explicit timing/boundary;
otherwise stop advancing immediately, launch nothing further, and request interruption of active
work/review delegates using supported controls. An active command may not stop instantly. If only
messaging is supported, send an authorised stop message and report that interruption is unverified;
never describe message delivery as confirmed cancellation. Only already-authorised preservation and
safety work may follow. Monitor activity questions/holds as well as the parent's conversation.

A hold lasts until explicit owner resume. Silence, elapsed time, a new card, status requests or answers
to earlier gates do not release it. Resume releases only the hold, not other gates. Stop/cancellation
ends the run; restart requires a new invocation, fresh status-report and explicit confirmation.
After compaction/interruption/handover reload this addendum, relevant records and supported live chat
state. Establish activation provenance, latest hold/resume, pending questions, last card and whether
an activity is active or completed. Records alone cannot prove current-chat activation or release a
hold. If same-run continuity is uncertain, leave progression disabled and require the fresh activation
sequence. Do not replay potentially active launches. The owner controls the parent's model; never
switch it to match a card. Fresh contexts help but do not guarantee reliable recovery.

## Launch tracking and progress guard

After confirmation the parent maintains execution metadata in the existing module STATE (or HANDOVER
before a module exists), outside the invoked skill procedure. Retain it across worker updates. Record
run/launch IDs, invocation/report/confirmation references, source card, chat ID/host/title, launch and
return state, result/evidence links and outstanding holds/questions. Retain IDs of all completed,
failed and interrupted activities. One chat ID belongs to only one dispatch; the same unfinished
invocation keeps its launch ID. Missing identity history requires reconciliation, not assumed emptiness.
These records grant no authority, replace no activation and add no worker return schema.

Run IDs are parent-assigned audit identifiers, not platform chat IDs or permission tokens. A useful
convention is `AB-YYYYMMDD-<boundary label>-<sequence>`; retain existing IDs and ensure uniqueness
against retained run records rather than assuming dates alone are unique. Launch IDs such as L01
identify dispatches within a run; chat IDs identify the actual sidebar chats. Keep their mapping in
the existing run entry. Do not introduce a second run log or infer consent from an ID.

Before dispatch record requested; after acknowledgement record running; on return record the observed
completed/waiting/failed/interrupted state. Reconcile uncertain state with supported chat inventory and
actual evidence before any recovery launch. Failed/interrupted work follows skill/debugging rules;
there is no automatic retry or reset of cumulative attempts.

Compare each result with prior evidence before following Continue. A checked decomposition that makes
the next task executable counts as planning progress under build-next's planning procedure. Renaming
tasks, repeating estimates, changing timestamps or rerunning unchanged checks does not. An oversized
task routes to planning within the same invocation; that is not by itself a human gate.

If that invocation lacks enough remaining context to finish planning safely, allow one recorded
planning-only handoff for the same unchanged sizing blocker, following
[planning step 3B](.agents/skills/build-next/references/planning.md#3b-refine-an-oversized-existing-task).
Record its use and evidence in the existing plan/STATE and run metadata before dispatch. This is a
bounded exception, not a completed implementation step. The fresh chat must produce a checked,
executable plan or explain the specific unresolved constraint and pause; no repeated planning handoff
for that blocker. Preserve the allowance across chats/runs/compaction; new wording/IDs do not reset it.

Otherwise, returning to unchanged unresolved work without a completed step, useful verification or
resolved blocker requires a pause. Insufficient evidence is not progress. Owner holds, uncovered
approval triggers, exhausted debugging allowances, unsafe decomposition and uncertain execution state
always take precedence. State the real blocker and permitted resolution, not an invented permission gap.
