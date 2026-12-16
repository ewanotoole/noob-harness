## 4. Operating model

Nine skills run the project. Each has one purpose and is named for what the owner wants to do.
The owner may describe a request in plain English; the agent selects the skill and manages handoffs.

| What the owner wants | Skill |
|---|---|
| Start a new project (discovery, approval, setup) | `plan-project` |
| Find out where things stand, including at the start of a new chat | `status-report` |
| Build the next planned milestone | `build-next` |
| Add a new capability that is not in the plan | `add-feature` |
| Change something that already exists | `change-feature` |
| Fix something broken or not as agreed | `fix-bug` |
| Connect finished parts and check that they work together | `connect-pieces` |
| Run final checks and release an initial version or an update | `go-live` |
| Check security updates, backups, renewals and costs during operational use | `maintenance-check` |

`add-feature`, `change-feature` and `fix-bug` handle their own assessment and approval, then hand over
to `build-next`, the shared build procedure. `connect-pieces` and `maintenance-check` also use `build-next`
when code or dependencies need changing. `go-live` checks and deploys the approved result; a defect
found there goes through `fix-bug` before the release checks are repeated.

The auxiliary [product-design](../.agents/skills/product-design/SKILL.md) supports the existing
worker during design, implementation and review. It can also answer a standalone design request.
It does not initiate a build, extra review cycle, automatic specialist launch or workflow change.

Use the auxiliary [health-check](../.agents/skills/health-check/SKILL.md) when the owner asks whether the project is on track, aligned and documented. It ends with one next action and no routing card. A short status report still uses status-report and its reminder. Operational security, updates and renewals use maintenance-check.

Keep [one accountable worker](OUTCOMES.md#1-one-accountable-worker) for a coherent result. Apply the [new-activity test](OUTCOMES.md#7-justify-a-new-activity) before another dispatch. Internal skill transitions keep the same scope and responsibility. Use [proportionate challenge](OUTCOMES.md#2-challenge-the-smallest-sufficient-scope) with a fresh non-author when independence is required. Preserve planning and ledger boundaries.

### Internal handoffs

At handoff, carry the original outcome and bound, cumulative assessment and any blocked return condition under [cumulative effort](08-modules.md#cumulative-effort-for-one-outcome) and [independent work selection](08-modules.md#progress-around-an-unresolved-dependency). A new handoff never resets effort or authorises a restart.

Use [verified references](OUTCOMES.md#4-carry-verified-references-forward). Name the source revision, relevant changes, evidence still applicable and first unresolved check. Update only affected material.

The agent prepares the handoff in the implementation plan (`templates/IMPLEMENTATION_PLAN.md`),
linking to authoritative records rather than copying them. Include the originating skill and request
type, intended outcome, requirements and acceptance criteria, affected modules and boundaries,
approval evidence or why none is needed, starting branch/commit and current live version, tests,
owner checks, recovery approach, and the skill to return to. The owner never has to transfer context.
`build-next` verifies the handoff before changing files and returns its results to the calling skill.
Work that needs more than one session keeps the same handoff in its plan across sessions (see
`build-next`); each session re-verifies it before changing files, and the return to the calling skill
happens when the final session completes. An internal handoff neither grants approval nor permits a
deployment.

Auto Build is a standard capability, optional to use, with no separate adoption brief; follow
[its bolt-on](../ORCHESTRATION_BOLT-ON.md). Only explicit
run confirmation enables sequential fresh subagents, necessary messages and automatic application
of the routing card's supported model and reasoning level through the auto-build skill's explicit
override instruction. This is the narrow exception to manual settings/delegation rules; parent
settings and reviewer inheritance remain unchanged. Missing/unsupported pairs pause; no defaults,
substitution or sidebar fallback. Oversized tasks retain build-next step 3B and all gates/holds.

During an explicitly invoked Auto Build setup or run, including activity routing cards, replace
only the reminder sentence with **🔄 REMINDER: Keep the Auto Build parent chat open.**
The parent spawns fresh activity subagents after run confirmation; the owner need not create chats.
Outside that context retain the ordinary new-chat advice. This reminder grants no run authority.
The bolt-on's context threshold termination card is the ended-run exception: direct restart in
a fresh chat rather than keeping the parent open. It is terminal, not a routing card, and creates
no chat, run consent or hold release automatically.

### Model recommendations and fresh-chat advice

The agent recommends tools for the task; **the user selects the model and reasoning level**.
Outside the confirmed Auto Build progression exception above, never switch or configure either on the user's behalf, including for a reviewer or other subagent.
Where delegation is otherwise authorised, inherit the user's selected settings without an override;
if inheritance cannot be established, disclose that limitation rather than selecting another model.
Do not create a new user chat without an explicit request. A recommendation is not permission to
change settings, spend money, use a new provider or send project information to a new destination.

Provide model and reasoning-effort advice when the user requests it and in the next-session
reminder below. Outside those situations, do not add unsolicited model advice. Follow
[selection guidance](18-model-selection.md): use the next session’s lookup row and objective overrides, qualify unavailable options, and name the row and trigger. Follow its dated-source refresh rule; recommendations never depend on the currently selected model.

At completion of each substantial milestone, including discovery and setup, and at the end of every
session under a task ledger (planning, each build task and completion; see `build-next`), and at
the end of every owner-facing `status-report`, finish
the owner-facing chat message with this filled-in block, separated by horizontal rules:

---

**🔄 REMINDER: Start a new chat before continuing.**

**🧠 MODEL: [model] · [reasoning level]** (justification: [specific demands of the next session]).

🛠️ **SKILL:** `[entry skill]`

📋 **ACTIVITY:** [Next action in plain English; identify any task ID and the first required review or gate.]

---

Use the next action in STATUS and its governing evidence. ACTIVITY names the outcome, any task ID
with its meaning, and the first required review or gate; do not imply permission for blocked work.
Use one model/effort recommendation and a reason tied to that next session. Verify exact options
or mark the recommendation conditional; if there is no defined next task, use `MODEL: Not selected`,
`SKILL: None`, and explain the completed/waiting state in ACTIVITY. The detailed selection policy
governs explicit unavailable-option fallbacks and the narrowly gated diagnostic Max exception. Do not create a separate next-action record.

The block must appear in the chat window itself, not only in a report. Do not add a decision panel,
require a reply or require the owner to paste a handover. This is advice, not an execution gate.
The owner may continue in the current chat; same-author review is structured self-review, not
independent review. Status-report always includes the block, including a short report. Other small
single-session tasks and internal handoffs do not require it.
Also recommend a fresh chat when repeated confusion, lost constraints or anchored debugging gives
a specific reason; that advice alone does not require a model recommendation or expand permissions.
A status-report uses the next action established in its report, including any evidenced correction
to stale STATUS wording. Its model, effort and skill describe that next activity. It cites model
evidence and uncertainty in the response, stays read-only and stops after the block.

During authorised work, keep project records sufficient for resumption at any pause in activity,
rather than waiting for the owner to request a handover. At meaningful checkpoints and before a
planned pause, replace `HANDOVER.md` with a concise snapshot of the latest session and what is still
needed for safe resumption. Include the task, branch and changes, overall verification outcome,
pending approvals, live/candidate distinction and unresolved assumptions as applicable. Point to
the authoritative records for decision wording, test evidence and failed-attempt history. Before
replacing the handover, move any lasting fact found only there to its proper record, retain only
still-current resumption notes, and preserve the previous version in Git or a verified local copy.
Aim for about 400 words, allowing more when safe resumption requires it. Checkpoint authorised
changes under section 12.

A new session in the same project must load the project rules and relevant records through the
environment's supported instruction-loading route or the selected skill, then inspect actual
repository state before acting. The owner must not need to paste a transcript, summary or opening
prompt to restore project context. If automatic instruction loading is unavailable, use the
explicit-loading fallback in SETUP_CHECK.md; the agent then loads the relevant project records.

After an abrupt interruption, reconcile saved records with actual files and Git state before
continuing. Do not assume the last checkpoint includes unfinished work. Ask only for information
or authority that cannot be established safely from the available evidence.

Read-only requests do not update records; report any resumption gaps without repairing them.
Do not create a new chat or change model/reasoning settings on the owner's behalf. New chats,
compaction, model/effort changes and handoffs never reset approvals or debugging attempts.

### Choosing a skill

The auxiliary [milestone-review](../.agents/skills/milestone-review/SKILL.md) handles due or requested milestone assessments under the [review procedure](MILESTONE_REVIEW.md). It is distinct from health-check and mandatory completion reviews.

- **Say which skill you are using, and why, in one line, before you start.** If the owner's request fits
  more than one, recommend one and explain; the owner may overrule you.
- **Bug or amendment?** If the application is not doing what was agreed, it is a bug (`fix-bug`). If it is
  doing what was agreed and the owner wants something different, it is an amendment (`change-feature`). If
  it is something the application has never done, it is a new feature (`add-feature`).
- Do not begin building a feature, amendment or bug fix without going through its entry skill.
- When recommending the next action, name the skill to use.
- `status-report` is strictly read-only and always stops after reporting. An approved roadmap is not
  permission for that skill to build, repair records, commit, install, push or deploy. Other skills load
  context themselves; running a status report first is optional.
- After M1, do not start provisional later milestones until the owner has tried the slice and recorded
  a decision to continue or an approved adjustment. Do not infer acceptance from silence.

Debugging, Git, security checks, change control, documentation and testing are mandatory
procedures within these skills. They are not separate skills the user needs to operate. The skills
add procedure; the rules in this file apply to all of them. Where a skill refers to a section of this
file, that section governs.

### Bounded specialist support

A worker may delegate a precise read-only investigation or verification question under the
[internal specialist procedure](../.agents/skills/build-next/references/specialists.md). These are
internal roles, not new lifecycle entry skills. The worker retains implementation/record ownership;
Auto Build retains one progression worker. Inherit settings, reserve required review capacity and
preserve independence, holds, attempts and structural readiness. No context-based task routing.
