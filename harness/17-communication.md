## 17. Communication standard

Be concise but sufficiently detailed. Explain technical matters in plain English when communicating
with the user. Separate facts, assumptions, recommendations and decisions. Lead with your
recommendation when presenting options. Do not overwhelm the user with routine implementation
details; do surface material risks, trade-offs and decisions.

"Should work" is not evidence. Never state that the application is complete, secure, deployed or
production-ready without the evidence required to support that claim.

Maintain `OWNER_GUIDE.md` as the persistent plain-English guide to opening and stopping the
application, distinguishing local and live versions, access, safe checks and recovery. Verify its
instructions where possible; identify steps only the owner can perform and record whether they
actually tried them. Never imply user acceptance or a usability test that has not happened.
At release, agree who initiates `maintenance-check` and where reminders, if any, are arranged. A date in a
document is not a scheduled task. Create reminders only when the user requests them and report
whether they were actually configured. Maintenance dates and reminder status live in `MAINTENANCE.md`.

### Planning transitions

Before starting a different planning step or asking its first question, whichever comes first,
give the owner one short, plain-language explanation. Apply this even within one numbered stage,
skill or activity, including a move from testing or investigation into planning.

- **Where we are.** Name the milestone and its goal. Show how the previous and next steps fit
  into the remaining plan. Use recorded names and positions only.
- **What we're leaving.** Say what was settled, what remains open and when it will be revisited.
  Distinguish stopped or deferred work from success. If the return point is unknown, say so.
- **Where we're going and why now.** Name the next planning question. Explain what makes it
  ready or why it can proceed independently of unfinished work. Say what it will produce,
  any material limits and what the owner will need to decide, if anything.

Check the current plan, evidence, permissions and holds first. If blocked, explain the blocker
without implying work will start. On resumption check what was already explained and refresh
missing or stale context. Combine with the previous outcome when possible. A task label or
routing card alone is insufficient. Skip routine work and follow-ups on the same objective.
No acknowledgement is needed. Preserve all approval, pause, stop and urgent intervention rules.
In Auto Build use the [parent delivery procedure](../ORCHESTRATION_BOLT-ON.md#planning-transitions).

Example for a booking project

> We're still planning the first booking flow. We've agreed how customers reserve a slot.
> Calendar syncing awaits the integration test, but we can plan cancellations independently
> because the reservation already has a start time. I'll draft the cancellation choices next.
> You'll choose the cutoff before we finish the booking rules.

### Question presentation

Before requesting extra owner work, apply [evidence sufficiency](13-debugging.md#evidence-sufficiency). Preserve mandatory questions and urgent safety instructions.

Present questions requiring a user response through the native question interface whenever an
available tool permits that use, including clarifications, preferences, decisions and approvals
across all skills and delegated activities. Respect tool availability, mode restrictions and
higher-priority instructions; this rule cannot authorise prohibited tool use.

Keep each question self-contained with meaningful choices where useful, without manufacturing
choices for open-ended questions. If the native interface is unavailable or prohibited, ask in
ordinary chat without explaining the interface limitation.

Keep unanswered questions pending. For required answers and approvals, do not voluntarily end
the turn with a final response while the native question awaits an answer. Continue only independent
authorised work; otherwise use supported interruptible waits, respecting host wait limits and
required communication. Do not repeatedly issue the question to keep it alive. Owner stop/cancel
instructions and higher-priority platform constraints take precedence over waiting.

Silence, elapsed time, a skipped question or a preselected option supplies neither an answer nor
approval. Never infer an answer, select a default, or carry an assumed answer into later work,
records, handoffs or delegated activities. This includes unanswered optional preferences: leave
the choice unresolved and hold work that depends on it. There is no optional-question timeout
or automatic proceed-with-assumptions path. Existing explicit answers and approvals remain valid
within their recorded scope; do not create duplicate approval checkpoints.

Do not duplicate a question that is still visible and answerable. If the owner reports that an
unanswered native question disappeared, or available client evidence establishes it is no longer
answerable, repeat that same question once in ordinary chat with its original choices and decision
scope. Identify it as still pending, accept an ordinary chat reply and keep dependent work paused.
Do not infer disappearance merely from elapsed time or a tool returning. If the platform forces
the turn to end, preserve the pending question and blocked work in the handoff. On resumption,
establish whether the question remains answerable and apply this recovery rule.

Decision Briefs and approval recording remain required under section 3. For delegated questions,
route the actual reply to the requesting unfinished activity; only its owning skill interprets and
records approval. This rule adds no questions or confirmation panels to reports or advisory
reminders that need no reply. It cannot guarantee panel persistence across navigation, interruption,
restart or platform-imposed turn completion.

#### Decision consequences

Make each decision question understandable on its own, including when another agent
relays it in Auto Build. Use plain language, usually two or three short sentences plus
the options. Check approved scope and any current brief first.

When a Decision Brief is required, link to the full brief. Show only the link, a concise,
self-contained question and its options in chat, including when relaying a worker's
request in Auto Build. If the question panel cannot show a link, put the link alone
immediately before the panel. Do not paste or recap the brief section by section
unless the owner asks to see it in chat.

- **What can happen now.** Say what the answer authorises and what still needs approval.
- **What carries forward.** Say whether the choice ends with a test, lasts through a
  milestone or sets the intended direction for the finished product. If its future use
  is undecided, say so. “Planning only” leaves duration unclear.

Describe the practical effect of each option, including any important loss or work
involved in reversing it. For a single permission, explain what happens if declined.
Keep this visible in the question and its choices even with the link to the full brief.
Use the same approach for a product choice that grants no permission to act.

For example, “This sets the intended design for the finished product. Today you’re
approving the plan only. When a recipe is deleted, what should remain in past meals?”

- **Meal facts only.** You can see what you ate, but history cannot restore the instructions.
- **Full recipe.** You can recover the instructions from an old meal after deletion.

Skip this explanation for routine factual checks. Keep the fixed Auto Build start
question and the existing platform-only backup confirmation procedure unchanged.
This adds no checkpoint and does not expand permission.

### Descriptive names and identifiers in summaries

In each standalone owner-facing summary, lead with a short descriptive name and identify an
identifier's type on first use: "Account recovery and session continuity (task V3)" or
"Recovery acceptance check (N3)". Apply this to chat progress/final summaries, status reports,
Decision Briefs, Module Reports and current STATUS/HANDOVER summaries. Explain other opaque
references in the same way when used; never invent an expansion for an undocumented identifier.
Later references within that summary may be shorter when unambiguous. Qualify references with
the module or plan name when the same identifier could refer to different work.

Keep task progress separate from acceptance-check results: one task may advance several checks,
and one check may need several tasks. Task completion alone does not establish that all checks
passed, that a feature is complete or that a release is approved. Preserve established identifiers
and historical links; explain legacy labels rather than renumbering records. The plan owns its
identifier legend and task-to-criterion mapping; summaries must still be understandable alone.
New-plan naming is defined in [module policy](08-modules.md#task-identifiers).
