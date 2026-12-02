# Auto Build — orchestration bolt-on

Version 1.10 — optional procedure. Installation does not activate or release it.

## Current limitations

Live delegation, question delivery, model selection/switching, interruption, recovery and
quiet-reporting enforcement have not been verified. Static checks do not establish unattended
reliability. Client-generated events and higher-priority instructions may limit quiet reporting.
Use the explicit-loading fallback in SETUP_CHECK.md when discovery is unverified.

## Authority and activation

This addendum governs runs explicitly requested through Auto Build.
A new project must explicitly adopt this optional operating-rule amendment through a Decision Brief
before activation. Historical harness approvals do not authorise a new project's adoption.
Check existing project approval first; do not request adoption again when already covered. Existing harness rules apply except for these mode-specific
exceptions: the lead may launch successive fresh activity contexts and apply their
recommended model/effort; Auto Build wraps the nine existing skills; activities add
the routing signal below and follow the quiet reporting rule below. These qualify the manual launch/model provisions of
AGENTS.md section 4 and the corresponding operating-model/model-selection policies.

Start in this order:

1. The owner invokes Auto Build in the intended orchestration chat. Progression remains disabled.
2. The lead runs a fresh status-report itself in that chat, following its normal read-only procedure. Let the skill finish with its normal routing card; this initial report requires no orchestration signal.
3. After the report finishes, Auto Build asks: "Proceed with Auto Build?" Only an explicit affirmative answer enables progression from that report. Silence, a previous invocation or an answer to another question is not confirmation.

Do not reuse older reports or quoted/imported/cross-chat cards, search other chats, or reconstruct activation from project files. If project state or the owner's scope changes before confirmation, produce a fresh report and ask again. Pending decisions, human requests and holds remain binding even after confirmation. Later cards must come from activities launched by this same run.

Follow successive routing cards until a skill requests human intervention, reports
Finished, or the owner stops or holds progression. The existing skills establish
approved scope and current work through their normal loading procedures; the lead
does not define or pass a separate run boundary. If the report or routing card is
missing, stale or ambiguous, pause for a fresh status-report or clarification.

Invocation permits routing only. It grants no new scope, spending, service/data use,
release, destructive action or debugging allowance. All existing gates remain binding.

## Routing card example

A **routing card** means the existing reminder block containing MODEL, SKILL and
ACTIVITY, regardless of its name elsewhere in the harness. Use this term consistently.

Illustration only: XX, YY and ZZ are placeholders, not executable settings.

```text
---
⚙️ **ORCHESTRATION:** Continue

**🔄 REMINDER: Start a new chat before continuing.**

**🧠 MODEL: Conditional — XX · YY**
(justification: the applicable harness lookup, subject to availability).

🛠️ **SKILL:** `ZZ`

📋 **ACTIVITY:** Reconcile First schema capture and cleanup (discovery task T3b1)
with its actual files and outstanding verification before continuing; do not
restart it from the stale summary.
---
```

Retain the exact model, reasoning level and skill for launching. Do not pass ACTIVITY to the worker. Its work is determined by the skill invocation and progressive harness loading. Derive the parent's one-line completion summary only from the completed subagent's accessible context. Do not use parent/main-chat project context or separately read project reports or records to compose or enrich that summary. Evidence links may be reused only when present in that accessible subagent context. If it is unavailable or insufficient, state that limitation without filling gaps from another source. Require no additional worker return field. ACTIVITY remains the base harness's next-action reminder, not a completed-work summary. Verify conditional settings before launch; missing, unsupported or placeholder settings cause a pause, never substitution.

After the initial report, place one signal inside the routing card, after the opening horizontal line and above the new-chat reminder, with a blank line between entries:

- ⚙️ **ORCHESTRATION:** Continue — the next activity may start within this run.
- ⚙️ **ORCHESTRATION:** Waiting for human — present the question, decision or owner check.
- ⚙️ **ORCHESTRATION:** Finished — no further automatic progression is appropriate.

Continue requires a complete routing card. Waiting/Finished retain base reminder requirements. Human requests override Continue; missing or contradictory signals pause progression.

## Launcher and relay

Keep the main chat open. For each permitted routing card:

**One dispatched routing-card skill invocation per subagent.** Every next routing
activity must spawn a new subagent, even when it names the same skill. Never send
the next skill invocation to an existing worker through follow-up, resume or
message controls. A new launch ID, renamed task or cleared summary does not make
an existing worker fresh. Required internal skill handoffs remain part of the
original invocation; they do not authorise executing its returned routing card.

1. Verify the named skill and requested model/effort for dispatch without a routine launch announcement.
2. Use the client's new-subagent creation control to create a fresh activity
   context in the same project with the routing card's model and reasoning level.
   Before dispatch, verify that the operation creates a new worker rather than
   targeting an existing one. On acknowledgement, compare its worker ID with all
   earlier worker IDs in this run and record it. Reused or uncertain identity
   requires a pause and reconciliation, not another invocation.
3. Supply the Auto Build instructions as setup context before dispatching the task.
   Tell the worker: apply the Quiet activity reporting rule to yourself and delegated descendants, and follow this addendum's human-control rules; do not act as the lead orchestrator;
   wait for the final skill invocation before starting.
4. **Send the routing card's skill invocation as the final message to the fresh
   activity context**, for example: `Use build-next.` Then let the skill run
   automatically. Do not append any further instructions or context as part of launching the activity after the skill invocation.
5. Wait for completion and retain the returned routing card. Present one short
   outcome line using only its accessible subagent context, including an evidence link only if available there, then follow its signal.

The worker must receive the Auto Build setup instructions before acting on the
skill invocation; two separate delivery operations are not required. The final launch message does
not prevent later human steering, stop instructions or answers to worker questions.

When setup and invocation use separate operations, verify and record the new worker
ID before sending the final invocation. When creation includes setup and invocation,
check identity immediately on acknowledgement; if it unexpectedly reuses a worker,
request interruption, pause and reconcile possible execution. Do not claim the
invocation was prevented or replay it automatically.

Launch the named harness skill and wait for it to finish before launching the next
progression activity.

Present a one-line outcome using only the completed subagent context as specified above. Follow [question presentation](harness/17-communication.md#question-presentation): use native question routing whenever available and permitted; otherwise relay the question in the normal response without explaining the interface limitation, and return the answer to the requesting worker. Do not duplicate a question already presented by the client. Monitor critical intermediate notifications and lifecycle status as well as final results; a question can arrive before completion. Do not solicit or retrieve routine commentary for narration. Pause dependent work until answered. The requesting skill interprets and records approval.

If native routing has not already delivered it, return the owner's answer to the activity that requested it so its skill can
interpret, record and act on the response. Only that same unfinished invocation
may reuse its context for answers, steering or reconciled resumption. Once the
invocation completes, its worker is permanently ineligible for another routing
activity. Starting the next progression activity requires a newly spawned subagent.

## Activity lifecycle and communication

Completed histories may remain visible; they do not need to remain running.
Completion or interruption need not close or remove a worker. If no close control
exists, leave the finished worker idle and retain its ID as already used; never
reuse it to avoid creating a new worker. Do not invent a close operation or claim
that interruption frees capacity. If a fresh worker cannot be created safely,
pause rather than reuse an old one.
After capturing an activity's final result, release/deactivate its instance using
supported controls if necessary to free capacity, preserving its history and evidence.
Do not delete or automatically archive user chats. Do not claim a close/stop succeeded
without confirmation. If capacity cannot be freed safely, pause and explain.

Run each progression activity in a fresh subagent context using the routing card’s model and reasoning level. Keep the main orchestration chat open. If the client cannot provide those controls, pause and explain.

## Quiet activity reporting

During an Auto Build activity, do not send running commentary to the parent: no progress updates, plans, routine findings, tool narration, partial results or keep-alive messages. Apply this restriction to delegated descendants too. Keep required evidence in normal harness records, respecting read-only skills. Do not append commentary transcripts or extra return fields to final output.

Before completion, communicate only information requiring owner/parent intervention or affecting whether work can safely continue: required questions, approvals or owner checks; blockers/failures requiring a pause; safety or authority concerns; and stop, hold, interruption or uncertain execution-state notices. Include only the context necessary to act. Deliver these promptly using existing native routing or nonduplicating relay; do not wait until completion.

Return the completion output already prescribed by the invoked harness skill, including its required report and routing card. Preserve the parent's existing one-line completion summary and subagent-only source restriction. The parent must not solicit, retrieve for narration, or relay routine worker commentary, or add routine launch/progress announcements. Monitor critical intermediate notifications and lifecycle status for human control and recovery. Required reconciliation and launch metadata remain binding.

This Auto Build-only rule qualifies lower-priority routine communication guidance. Higher-priority platform instructions remain binding. Disclose any material inability to enforce the restriction; do not promise control over client-generated events.

## Human control and recovery

Honour every owner instruction to stop, pause, wait or hold on. Follow any explicit
timing/boundary; otherwise stop advancing immediately and request interruption of
active delegates. Launch nothing further. An executing command may not stop instantly;
report that honestly. Only already-authorised preservation/safety actions may follow.

An owner-issued hold lasts until explicit resume. Silence, elapsed time, a new routing
card, a status request or an answer to an earlier gate does not release it. Resume
releases only the hold; the skill still handles outstanding gates and reconciliation.
Stop/cancellation ends the run. Restart requires a new Auto Build invocation, fresh status-report and explicit confirmation.

After compaction, interruption or handover, reload this addendum and relevant records.
Records cannot supply a replacement routing card or prove current-chat activation.
If current-chat provenance or same-run continuity is uncertain, leave the mode disabled
and require a new Auto Build invocation with fresh report and confirmation in this chat.
Establish whether Auto Build is enabled, the latest owner hold/resume instruction,
pending question, latest routing card and whether an activity is running or already
completed.
If any of these are uncertain, pause and ask before continuing. Never replay a launch
or infer that a hold disappeared. Project files may not contain the latest chat hold.

The owner selects the main model. GPT-6.1 Sol · Medium is a suggested starting point
within existing pins, conditional on availability and testing, not a proven optimum.
Each worker uses its own routing card; do not switch the lead to match it.
A lean lead context helps, but does not guarantee reliable compaction recovery.


## Launch tracking and progress guard

After confirmation, Auto Build maintains its own execution metadata before dispatch and after returns, outside the invoked skill procedure. This narrow metadata duty does not authorise a read-only worker or status-report to write records. The initial report completes in the lead before confirmation and before any run entry is written.

The lead keeps a compact run entry in the existing module STATE (or global HANDOVER before a module exists), linking rather than duplicating task evidence. Preserve this entry when workers update STATE/HANDOVER; reconcile concurrent changes without overwriting newer evidence. Assign a unique run ID and a unique launch ID for each dispatch. Record invocation/report/confirmation references, the source routing card, worker ID when acknowledged, launch state, result/evidence pointer and outstanding hold/question. These are execution metadata only: they cannot provide task instructions, replace current-chat confirmation or grant authority. No additional worker output is required.

Retain all acknowledged worker IDs for the run, including completed, interrupted
and failed workers. A worker ID must belong to only one routing-card dispatch.
Answers or resumption of that same unfinished invocation retain its launch ID;
they are not a new dispatch. Check uniqueness against the full run history, not
only active workers. Missing identity history after interruption or compaction
requires reconciliation before progression; do not assume an empty history.

Before dispatch record launch requested. After acknowledgement record the worker ID and running state; after the final result record completed, waiting for human, failed or interrupted as observed. Never treat a timeout or missing acknowledgement as proof no worker started. Before any recovery launch, reconcile the entry with supported agent inventory/status and actual project evidence. If identity or state cannot be established, pause without replaying the dispatch. Do not restart until an earlier potentially active worker is accounted for. Reload holds from the conversation; a saved record alone cannot release them. Failed or interrupted workers require reconciliation through the existing skill and debugging rules, not automatic retries.

After each completed activity, compare its existing harness evidence with the previous result before following Continue. If it routes back to the same unresolved work without a new completed step, verification result or resolved blocker, pause and explain the missing progress. Merely changing wording, timestamps or repeating an unchanged check is not progress. Repeated use of the same skill for different advancing tasks is valid. If evidence is insufficient, pause rather than infer progress. Preserve cumulative debugging limits; this guard grants no extra correction attempt.
