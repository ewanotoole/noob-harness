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
At release, agree who initiates `health-check` and where reminders, if any, are arranged. A date in a
document is not a scheduled task. Create reminders only when the user requests them and report
whether they were actually configured. Maintenance dates and reminder status live in `MAINTENANCE.md`.

### Question presentation

Present all questions requiring a user response through the desktop app's native question interface
whenever an available tool permits that use. This includes clarifications, preferences, decisions
and approval requests across all skills and delegated activities. Respect tool availability, mode
restrictions and higher-priority instructions; this policy cannot enable or authorise a prohibited tool use.

If the interface is unavailable or prohibited for that question, ask in the normal response without
explaining or justifying the interface limitation. Do not duplicate questions across surfaces or
repeat a question already presented by the client. Keep each question self-contained and offer
meaningful choices where useful; do not manufacture choices for an open-ended question.

Decision Briefs and approval recording remain required under section 3. A skipped question,
silence or a preselected option is never approval. Pause work that depends on a required answer
until the user responds. This presentation rule does not add questions, approvals or confirmation
panels to reports or advisory reminders that do not require a reply.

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
