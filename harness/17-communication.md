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

### Guiding attended operations

Before asking for hands-on help in setup, testing, release or maintenance, apply [owner effort](OUTCOMES.md#10-include-owner-effort-in-the-engineering-choice). Complete authorised preparation yourself. Derive reliable values where permitted, preserving independent observations. Explain why the remaining actions need the owner.

**Find the right place.** Assume a first visit unless familiarity with this operation is established. Verify the route against an authorised current view or current official guidance. Give a safe direct link where useful, the starting screen, account or project checks and visible control names. Distinguish documented steps from what you observed. If uncertain, say where verification ends. Never guess a menu path. If a label differs, pause the affected action and investigate using safe information such as a missing control name.

**Make entry easy.** First eliminate entry, then consider authorised automatic retrieval, an existing suitable interface or simple labelled fields. Use a text file when it is the simplest reliable permitted option. Prepare the actual destination where authorised. Give its exact location and a descriptive name or purpose. Avoid template copying, renaming, hidden extensions, positional lines, fragile whitespace and hand-built syntax. Map each field to its visible source. Say what to include and exclude, with a fictional example where useful. Check the actual saved input locally before consuming an attempt wherever possible. Identify the field and safe correction without echoing values. Keep [private inputs protected](15-security.md#how-secrets-reach-the-project). Preserve binding methods and seek approval before changing one.

**Guide one manageable group at a time.** Give a short overview, then the purpose, location, action, expected result and safe fallback. State what to report without private details. Combine routine steps without extra acknowledgements. Give time-critical sequences and emergency actions in full before starting. Never insert a chat wait inside them. Keep separate consent and readiness checks.

**If someone gets stuck**, follow [attended test design](13-debugging.md#attended-test-design) before asking them to repeat work. Apply the same principle outside tests. Preserve immediate safety duties and all retry limits.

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

### Blockers and waits

At a material change or when asked for status, lead with what works for the user and what
still cannot be done. Say whether work is continuing, waiting or stopped, who acts next and
what event allows progress. If the agent owns the investigation, give its next check and say
whether the owner needs to act. If stopped, explain the smallest safe route back without
promising an automatic restart. Link technical evidence instead of repeating it.

For example, “The local check passed. The online test is paused because the same reply can mean
two things. I’m checking whether the service records distinguish them. No action is needed from you.”
Only say this when that work is active. For a pending question identify the existing prompt on
request. Keep the [brief format](#decision-consequences), urgent safety messages, native question
rules and fixed start and backup confirmations. No additional updates for unchanged waits.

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

For a Decision Brief, put the explanation in the [linked document](03-approvals.md#what-a-brief-contains).
Keep the practical consequences of each response, risks, significant losses, reversal effort,
examples and recommendation rationale there. Explain what carries forward to a trial,
milestone or finished product, or what remains undecided.

In chat show only a direct link to the completed brief, one short question naming the
decision and concise response labels. Make the immediate permission clear in the question
or labels. Identify the recommended choice. Use meaningful names for genuine alternatives.
If the panel cannot show a link, put the link alone immediately before it. Apply this to
native questions, ordinary chat fallback and Auto Build relays. Do not repeat the brief
unless asked. Preserve exact scope and any separately required warnings or confirmations.

Example after linking the brief: “Approve the proposed checkout flow for the
finished product?” Options: “Approve design only (recommended)”, “Request changes”,
“Decline”.

For a product choice without a brief, keep the question self-contained. Explain its
duration and practical effects, including material reversal costs, in the question and options.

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

At existing reports and handoffs, distinguish three facts briefly. Say what the task demonstrated
and where, what the parent outcome now enables or rules out, and what still prevents milestone
acceptance. If nothing is newly usable, say so. A decision to abandon a route can be useful even
when the capability remains unavailable. Give one next action and link the evidence. Avoid
completion percentages derived from activity counts or extra progress messages.

Keep task progress separate from acceptance-check results: one task may advance several checks,
and one check may need several tasks. Task completion alone does not establish that all checks
passed, that a feature is complete or that a release is approved. Preserve established identifiers
and historical links; explain legacy labels rather than renumbering records. The plan owns its
identifier legend and task-to-criterion mapping; summaries must still be understandable alone.
New-plan naming is defined in [module policy](08-modules.md#task-identifiers).
