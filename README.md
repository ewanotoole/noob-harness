# N.O.O.B Harness

Harness revision: **1.70** — [change record](harness/CHANGELOG.md).

A development framework for an AI coding agent, designed so a non-developer can supervise the
work through plain-English decisions, working examples and checks they can try themselves.

Before choosing tasks, the agent compares what each available result would let you do or decide.
For example, a local save can work while persistence after a restart remains open. Progress reports
explain that difference. When several reviews leave the same result out of reach, the agent
reconsiders how the milestone is organised. You still decide material changes.

During Auto Build the agent explains who needs to act and what would allow work to continue.
Before a technical stop, the reviewer challenges the proposed method against the result you need.
Related preparation can share one decision. A verified internal handoff mistake can be corrected
once within the same confirmed run. Your stops, real approval boundaries and safety limits still apply.

## About the N.O.O.B harness

N.O.O.B is a deliberately contrived backronym for "Non-developer Oversight, Orchestrated Builds".

Over the course of about a year, I developed an interest in agentic coding through watching YouTube content. During that same period, I had been sitting on an idea for an app that would address a couple of personal frustrations, but had struggled to translate that idea into something tangible using AI.

Eventually, the combination of accumulated knowledge and growing frustration with the problems I wanted to solve prompted me to start developing this harness.

N.O.O.B has been designed explicitly from the perspective of a non-developer looking to build high-quality applications through AI-assisted development, whilst mitigating many of the pitfalls commonly associated with "vibe coding". It is an attempt to bring greater structure, discipline and oversight to a development process in which the person directing the work lacks a traditional software engineering background.

## Start here

When installing this harness into a project directory, do not include the root-level
`README.md` or `PROMPTS.md` files. Keep them separately as human reference guides. Do not
remove or overwrite any `README.md` or `PROMPTS.md` that already belongs to the project.

For established projects, use [upgrade compatibility](harness/01-authority.md#updating-an-established-projects-harness): selectively merge improvements while preserving approved backup arrangements, privacy exclusions and unresolved recovery work. New aligned-backup defaults do not authorise a project migration.

1. Extract `noob-harness` and open that folder itself as the project root in your chosen agent.
   Keep it separate from personal files. For an existing application, ask the agent to assess and
   adopt the harness without overwriting existing files.
2. Ask: **"Check that this harness is set up correctly using SETUP_CHECK.md. Don't build anything."**
   Expect evidence that the instructions and nine skills can be used, a read-only status exercise,
   and a clear result with any limitations. Seeing file names alone is not enough.
3. Ask: **"Use plan-project. I want to build: [your idea]."** If skills aren't discovered
   automatically, use: "Read AGENTS.md in full, then .agents/skills/plan-project/SKILL.md and follow it."
4. Answer short discovery questions and decision briefs. Normally there are three setup decisions:
   what to build and its limits; technology and plan; then backup and account ownership. The agent
   establishes local record keeping first, may create the approved local project after the second
   decision, and resolves backup before starting M1. Extra independent decisions may need extra briefs.
5. Say "Use build-next for the next action in STATUS.md" to build M1, the smallest useful working version.
   The first session plans M1 as a short list of small tasks, each later session builds one, and a final
   session reviews and reports. Try it using the report's steps, then choose to continue, adjust the plan
   or stop. Later milestones remain provisional until then.

## Check the harness

Ask **“Use check-harness to review this harness for consistency, links and workflow logic.”**
To compare an installed copy, add its folder path. The [check-harness skill](.agents/skills/check-harness/SKILL.md)
is read-only: it reports findings and project-specific differences without repairs or application tests.

For model compatibility reviews, use the optional [harness-audit skill](.agents/skills/harness-audit/SKILL.md).
Supply the target model's vendor documentation. It produces findings and proposed edits for review;
applying changes follows the harness's approval rules.

## Everyday use

Describe what you want in your own words. The agent chooses a skill, says why, loads the relevant
records and handles handoffs. You do not need to memorise this table.

| You want to… | Skill |
|---|---|
| Start a new project | `plan-project` |
| Find out where things stand | `status-report` |
| Build the next planned milestone, in small tasks | `build-next` |
| Add a capability outside the current plan | `add-feature` |
| Change something that works as agreed | `change-feature` |
| Fix something broken or not as agreed | `fix-bug` |
| Connect finished parts and check they work together | `connect-pieces` |
| Run final checks and release an initial version or update | `go-live` |
| Check milestone progress and protect deferred work | [milestone-review](harness/MILESTONE_REVIEW.md) (auxiliary) |
| Review project health and document alignment without a routing card | `health-check` (auxiliary) |
| Check updates, backups, renewals and costs during operational use | `maintenance-check` |

In a new chat, ask for `status-report` if you want orientation. It is read-only and stops after
reporting. You can go straight to an action skill when you know what you want; it loads context
itself. "Pick up where we left off and build the next planned milestone" is an action request;
"Where are we?" is not.

`PROMPTS.md` opens with the five phrases you actually need, then has wording you can copy, including
stopping, reviewing and recovering work.

## Optional Auto Build

Before each new activity, Auto Build checks the parent's latest reported context against the
editable percentage in PROJECT_RULES.md (50% initially). When reached, it preserves the next action
and shows an **Auto Build stopped** card directing you to invoke `$auto-build` in a fresh chat.
Missing/unverified telemetry blocks dispatch with an explanation. This is a boundary precaution;
it cannot guarantee avoiding compaction during a long activity. See the
[context gate and restart card](ORCHESTRATION_BOLT-ON.md#parent-context-boundary-gate).

Auto Build follows the project's next-action reports and runs successive activities for you,
using the existing nine skills. Use it when you want work to continue between activities without
manually starting each one. It still pauses for decisions, approvals and checks that need you.

1. In the project chat you want to keep using, say **"Use auto-build."** No separate adoption
   decision is needed. Installing or invoking it alone does not start progression.
2. Read the fresh status report produced in that chat.
3. When asked **"Do you approve starting this Auto Build session?"**, explicitly confirm if you want progression to begin.

The confirmed run normally covers permitted activities in the current approved milestone, including
planning and setup. It waits at genuine decisions and can continue after your answer within that
boundary. Explicit narrower limits prevail; a completed activity alone does not end the run.
Milestone completion ends the run.

Keep that main chat open. Auto Build starts each successive activity in a fresh subagent,
automatically applying the routing card's exact supported model and reasoning level. Missing or
unsupported settings/capacity pause; no silent default or reuse of completed workers. The parent
model stays as you selected it. Before a new planning topic, expect a short explanation of where
you are in the plan, what remains open and why that topic comes next. You get one short summary per completed activity and
questions when your input is needed. The parent uses worker routing cards internally. It grants no additional scope, spending or release permission.

Say **"Pause Auto Build until I explicitly resume"** to hold progression, then **"Resume Auto Build"**
when ready. Answering an earlier question does not release a hold. **"Stop Auto Build"** ends the
run; restarting requires a new invocation, fresh report and confirmation. An active command may
not stop instantly. If continuity after an interruption is uncertain, the agent must restart that
confirmation sequence before advancing.

Live subagent orchestration, question delivery, model switching, interruption, recovery and quiet reporting
remain unverified. The agent must explain unsupported controls and pause where required; this is
not a promise of reliable unattended operation. See the [Auto Build procedure](ORCHESTRATION_BOLT-ON.md)
for its governing rules and [copyable prompts](PROMPTS.md#optional-auto-build) for starting and control.

Routine worker/reviewer progress messages and parent wait-by-wait narration are suppressed.
Required questions, blockers, stop notices and completion reports remain prompt. Higher-priority
host instructions may require brief interim updates; client activity labels cannot be hidden by
the harness. Old sidebar histories remain; archived unfinished work needs your explicit direction
before reopening or transfer, and must be reconciled before any replacement activity.

## What you should expect

- **One clear next action**, with the skill to use. The agent maintains it in `STATUS.md`.
- **Advice for the next session.** At substantial milestones, ledger-session ends and the end of every status report, the reminder includes a model/effort recommendation, reason, skill and activity. Advice is also available on request; you choose and change the settings.
- **Approval when new authority is needed**, after checking what you already approved. Coherent
  outcomes include their necessary engineering steps within explicit boundaries. A choice compares
  viable alternatives; a permission request can present one action without a filler Option B.
  Open the linked brief for the impact on your experience, a realistic example, trade-offs,
  costs and recovery. The panel shows a short question and concise answers. Existing safety gates remain binding.
  Reply naturally or name the decision, for example "Approve DB-004, Option A". The agent records
  what you approved, preserving your wording except labelled redactions of secrets or unnecessary
  sensitive information. Unclear replies or requests for changes are not approval.
- **Design support.** Ask [product-design](.agents/skills/product-design/SKILL.md) to
  compare a flow with your chosen demo or show how a change would feel. Expect a local visual
  example when it helps. Material changes to the experience need your approval. The agent
  reports consequential internal choices at the next checkpoint and handles routine details.
  The number of modules alone does not decide. Privacy, spending and release controls still apply.
- **A result you can try.** Each build report explains what works, what was tested, limitations,
  where to open it and what you should see. Technical evidence stays in engineering records.
- **A clear distinction between built and live.** Local changes are not automatically released.
  Every update to a released or operationally used application needs `go-live` and release approval.
  A local-only application does not need hosting. Before using a preview for real work, ask for a
  lightweight local handover through `go-live`: opening/stopping, data, recovery and one release approval.
  If you already rely on it or it holds real working data, tell the agent; protection applies immediately,
  even without a formal release. A preview label is not permission to edit your working installation.
- **A persistent owner guide.** `OWNER_GUIDE.md` is created during setup and becomes usable by M1:
  opening and stopping the application, local/live versions, access, safe checks and recovery.
- **Recoverable work.** Local commits preserve individual tasks. [Remote backups](harness/12-recovery.md#backup-timing) cover completed pieces and milestones, or ten delivery activities by default, whichever comes first. Earlier safeguards still apply.

## How the harness keeps work manageable

- **Checks that fit the task.** The worker can compare possible causes of a bug, trace a change to its final effect, check whether a protection works or assess a user interaction. For example, a search timeout and a search with no matches may look alike but call for different advice. These methods fit the existing work without adding agents or reports.

- **One worker per useful result.** The worker can seek an independent check while preparing a proposal and explain what would justify another handover. A reviewer can still block the work. Separate build, completion and release checks still apply.
- **Recoverable tests.** Before a test that needs your help, expect clear instructions about what can be corrected safely and when to stop. A missing reply after submission is a reason to check what happened before any further action.
- **Reviews stay visible.** Only your explicit direction can reserve one bounded task during a paused review. The original review remains due and the intervening task earns no progress credit. See [the twelve operating rules](harness/OUTCOMES.md).

- **Progress you can try.** Each full milestone review explains the earliest usable result, what still prevents it and whether you are closer. Expect concrete steps instead of routine time estimates. Ordinary questions can wait. The agent flags obligations that continue during a pause and rehearses timed exercises against real limits.
- **Current work first.** Open STATUS for the next step. Module indexes lead to open duties and earlier evidence. Completed checks may move to linked history after a preservation trial. Original citations still work. The agent checks growth at normal checkpoints and leaves mixed or unresolved records in place.
- **Evidence you can trace.** The dashboard counts marked active work separately from historical ledgers and reviews. Partial coverage is visible. Small fixes and longer builds share the same minimum verification. A required check still has to pass.
- **Decisions that keep their meaning.** Material annexes are tied to the version reviewed. An urgent choice can only take over after explicit resolution or owner-directed suspension of the current one. No unanswered question grants permission.
- **Safe resumption.** A replacement reviewer can finish an interrupted review only after the previous work is confirmed stopped. Earlier events retain their original review intervals. Unreliable context readings block another automatic launch.

## Choosing a model and refreshing context

The agent recommends a model and effort for the next session in the milestone/task-session reminder, at the end of every status report, and on request. You select the settings. [Selection guidance](harness/18-model-selection.md) uses a pinned session lookup and objective overrides, with Max reserved for authorised reasoning/diagnosis passes; unsupported account options are not assumed. Requested comparisons are available in [PROMPTS](PROMPTS.md#requested-model-advice). See AGENTS.md section 4 for timing and the reminder format.

While building larger work, the agent ends every session (the planning session, each task and the final
review) with a clear fresh-chat reminder in the chat window. A new chat is the default then: each task is
built and checked from the project records alone, and the next session reviews the previous task with fresh
eyes. You may continue in the same chat; that review is then a self-review. Outside that routine, a fresh chat
may help at a new work boundary, for an independent review or after repeated confusion. There is no fixed
message count, and longer conversations and supported context compaction do not by themselves require a new
chat. A model change and a fresh chat are different choices. The agent prepares the records needed for
resumption during authorised work; you should not have to carry a transcript across chats. A status-only report writes nothing, even
if the handover needs improving. Outside an explicitly confirmed Auto Build run, the owner starts new chats. Within a confirmed
run, the parent spawns fresh activity subagents under [the Auto Build procedure](ORCHESTRATION_BOLT-ON.md).

If debugging fails twice using materially different approaches, the agent stops the modification
loop and explains a recommended next step in a Blocked brief. It checks whether deeper reasoning
would help or whether access, tools or a product decision is the real blocker. Any agreed escalation
has one bounded diagnostic pass and at most one evidence-backed correction within existing approvals.
If that fails or adds no useful evidence, it stops for a separately agreed plan. Attempts and approvals
survive every chat, model, reasoning-level change and handoff; changing tools never resets the count.

For important releases, `go-live` offers an optional independent whole-release review in a fresh
review context. The reviewer loads approved requirements and checks the exact release candidate
and actual evidence across components. The same model can be used in a fresh context; a different
model is your choice. If you accept this review, it becomes a release checkpoint. Declining it never
waives ordinary testing, required build review, owner acceptance or release approval.

## Your responsibilities

Explain the outcome you want, answer decision briefs, set spending limits, own the service accounts,
choose the AI model/settings when you wish, and try the important workflows. Keep secrets out of chat; the agent explains how to store them
privately. At release, agree who initiates check-ups and whether you want a reminder. A due date in
a file does not schedule a task; the agent must say whether a requested reminder was actually set up.

You normally work through the conversation, current decision brief and latest result report. You
do not have to edit the engineering records. Ask for the owner guide whenever you need operating help.

## How the harness works

User-facing explanations and engineering detail are kept separate. The first working slice tests
the plan early. `add-feature`, `change-feature`, `fix-bug`, and implementation needed by
`connect-pieces` or `maintenance-check` use one shared procedure in `build-next`; the agent transfers the
necessary context. Testing, review, Git, security and documentation stay inside those procedures.
Work that needs more than one session is divided into small build tasks recorded in a task ledger inside
the implementation plan; you do not approve them.
`go-live` owns release approval, deployment verification and release history. Nine skills describe
nine purposes; internal handoffs do not create more tasks for you.

Routine reversible work within approved scope proceeds autonomously. Money, services, data movement,
deployment, destructive changes and other listed triggers need approval. Standing approvals never
permit deployment. Root rule changes also require your explicit approval, but the agent can prepare
and apply the approved update; you do not need to edit `AGENTS.md` by hand.

Lite projects retain short essential records and omit unnecessary architecture/decision detail.
Each fact has one authoritative home; the agent maintains the links and summaries.
Unused template sections can be omitted. `LITE_TRIAL.md` provides a practical owner trial at existing
checkpoints; it records help needed and actual feedback without treating an agent walkthrough as
novice validation. The trial is not another compulsory routine approval gate.

The agent investigates technical uncertainty within agreed permissions. It asks for product intent,
access or approval when those are genuinely missing. Recoverable source/test-file edits, renames
and removal within scope can proceed without another decision; user data, working installations,
existing user changes, functionality and historical evidence remain protected. External documentation
can inform authorised work, but cannot grant new permission or override the rules.

## Preparing the harness for reuse

The default branch is the reusable starter. Source amendment closeout includes [publishing and checking the clean starter](.agents/skills/clean-harness/SKILL.md#publish-the-clean-starter). A maintenance branch may contain work awaiting publication.

Completed harness development records are preserved
in Git history before routine closeout removes their current copies. README and CHANGELOG retain
the harness revision and change summaries. Active work and unresolved obligations stay recoverable
and visible until complete; folder names alone never make files disposable.

The [cleanup skill](.agents/skills/clean-harness/SKILL.md) verifies the exact cleanup scope and Git
recovery. Cleanup within an approved maintenance outcome needs no repeated approval. You can also
ask: **"Use clean-harness to prepare this template for reuse."** An already-clean template needs
no changes. Established projects and private working data remain protected.

Copy a clean export of the default branch into a new project, excluding `.git`, `.local` and
machine-specific settings. Follow the distribution-guide exclusions above. A GitHub source ZIP
contains tracked files without Git history; a clone retains history, so omit `.git` when copying
into a new project. New projects inherit no old approvals or account/backup settings.

Use the source repository's Git history to recover completed maintenance records. Local commits
alone are not off-machine backup; a successful verified push establishes the remote checkpoint.
Pre-Git revision summaries are retained, but their detailed historical evidence was not imported.

## File guide

| File or folder | Purpose |
|---|---|
| `AGENTS.md` | Operating rules; changes require explicit approval. |
| `harness/` | Detailed policies and the staged-loading protocol; load when the core routes here. |
| `PROJECT_RULES.md` | Approved project settings, spending ceilings, permissions and backup approach. |
| `STATUS.md` | Current position and the single next action. |
| `DECISION_BRIEF.md` | The current approval request, or No decision pending. |
| `OWNER_GUIDE.md` | Created during setup from `templates/OWNER_GUIDE.md`. |
| `MAINTENANCE.md` | Created at first release/local handover or earlier discovered operational use; working installation/data, history and care. |
| `PROMPTS.md`, `SETUP_CHECK.md`, `LITE_TRIAL.md` | Everyday prompts, setup verification and optional observed owner trial. |
| `ORCHESTRATION_BOLT-ON.md` | Auto Build procedure, explicit run confirmation, controls and current limitations. |
| `ROADMAP.md`, `TECH_STACK.md`, `TESTING_STRATEGY.md`, `HANDOVER.md` | Plan, technology, checking approach and the latest resumption snapshot. |
| `.agents/skills/`, `templates/`, `docs/`, `modules/` | Agent procedures and engineering records. |
| `src/`, `tests/` | Suggested locations; the actual layout follows the chosen framework. |

Only explicit skill references are treated as skills; ordinary terms such as `date-picker` are not.
No extra packages are needed. Approval/workflow behaviour still needs scenario review and owner trials.

## Limits and safe setup

This harness supplies instructions, not an enforced security boundary. Use a dedicated project
folder and the minimum permissions appropriate to the task. Agent filesystem, command, network
and deployment access must also be configured in the environment. `SETUP_CHECK.md` identifies
what was actually verified; it does not promise compatibility with an untested agent platform.

Never put passwords, keys or private data in documentation or source control. Use the ignored local
secrets file or secret store the agent sets up, and a private approved repository for code backup.
Code backup and application-data backup are separate. Tests and reviews reduce risk; they do not
establish a security audit or prove the workflow has been tested with novice users.

## Verification and record checks

The agent now checks whether task tests can detect the promised failures and ties evidence to the
version tested. A small optional read-only checker flags broken references and structured task/evidence
gaps; semantic review handles prose, approval meaning and legacy formats. See
[record validation](harness/RECORD_VALIDATION.md). No new owner approval step or automatic repair.

## Specialist help inside a task

The implementation worker can use a read-only Investigator for a precise technical question or a
Verifier for evidence/test/record review. One specialist at a time; the worker owns the code and
records. Settings are inherited, required independent review stays independent, and stops/approvals
still apply. You do not manage the agents or learn extra skills. Extra usage/time is possible; no
speedup or token saving is promised. [Procedure](.agents/skills/build-next/references/specialists.md).

## Current verification limits

Backup-consent changes have passed static review; reduced platform interruptions remain
unverified live. Desktop question persistence and recovery also remain unverified.
The bounded specialist trial observed cooperative stopping, not hard cancellation;
effective model telemetry, efficiency and token savings were not established.
Record-validator regression previously skipped a real Windows symlink fixture.
These are limitations of the reusable harness, not an instruction to run another project.
