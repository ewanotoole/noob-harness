# Prompts and Phrases

Use your own words or copy these. Replace anything in [square brackets]. The agent handles routing
and internal context; you do not need to run every skill in sequence.

## The five you need

Everything else in this file is reference. You can ignore it until you need it.

| You want to… | Say |
|---|---|
| Continue setup | Use plan-project. |
| Build: planning, each task and the final review | Use build-next for the next action in STATUS.md. |
| See where things stand | Use status-report. |
| Fix or change something | Use fix-bug, change-feature or add-feature, then describe it in plain English. |
| Pause | Stop. Don't change anything else. Explain what you were about to do and why. |

At substantial milestones, ledger-session ends and the end of every status report, the reminder includes the next model/effort,
justification, skill and activity. Other small single-session tasks and internal handoffs do not require it.
You choose settings and whether to start a chat. Open the project folder in the new chat and say the build line above. If skills are not found automatically, say:

> Read AGENTS.md in full, then .agents/skills/build-next/SKILL.md and follow it for the next action in STATUS.md.

The router loads the relevant session procedure and task evidence. You do not have to select
files or paste a context packet. For a read-only check of routing, say:

> Identify the next build task and its required reading under harness/LOADING.md. Explain its permissions, blockers and required checks. Do not build or run external actions.

## Starting and continuing

**Check the setup**
> Follow SETUP_CHECK.md and tell me whether this harness is ready to use, with evidence. Don't build anything.

**Start a project**
> Use plan-project. I want to build: [one or two sentences].

**Fallback when automatic skill discovery is unavailable**
> Read AGENTS.md in full, then .agents/skills/plan-project/SKILL.md and follow it. I want to build: [idea].

**Is the project on track, aligned and documented?**
> Use health-check for a read-only project review with ratings, progress, navigation, risks, outlook and a next action without a routing card.

**Where are we? (read-only)**
> Use status-report. Tell me what works, what is live, any decisions or backup concerns, and the single next action. Then stop.

**Build the next step (planning, one task, or the final review)**
> Use build-next for the next action in STATUS.md.

**Pick up where we left off and continue building**
> Load the project context and do the next build session using build-next (planning, one task, or the final review). Stop at any unresolved owner checkpoint or approval gate.

**Not sure which skill applies**
> Here is what I want: [plain English]. Use the appropriate skill and explain your choice briefly.

**Connect finished parts**
> Use connect-pieces. Connect the ready parts and show me how to check they work together.

**Release an initial version or a later update**
> Use go-live to check this release and prepare the Release brief. Wait for my explicit release approval before deploying.

**Monthly check-up**
> Use maintenance-check. Check updates, backups, renewals and costs. Tell me what was and wasn't checked. Prepare local updates within the agreed permissions; don't deploy them.

## Optional Auto Build

Use this when you want successive project activities to run from the next-action reports.
Auto Build wraps the nine existing skills and pauses for your decisions, approvals and checks.
No separate adoption decision is needed. Installation or invocation alone does not start
progression: read the fresh report, then explicitly approve the run when asked.

**Start in the project chat you intend to keep open**
> Use auto-build.

**Fallback when the skill is not discovered**
> Read AGENTS.md in full, then .agents/skills/auto-build/SKILL.md and follow it.

Read the fresh status report. When asked "Do you approve starting this Auto Build session?", you can reply:
> Yes, proceed with Auto Build.

That confirmation enables progression from this chat's fresh report. It does not approve new
scope, spending, external services, data transfers or release. Older reports and confirmations
from another chat cannot start this run.

**Pause until you explicitly resume**
> Pause Auto Build until I explicitly resume.

**Resume a held run**
> Resume Auto Build.

Resume releases the hold; outstanding approvals and checks still apply. Answering an earlier
question or asking for status does not release the hold.

**End the run**
> Stop Auto Build.

No further activities should start. A command already running may not stop instantly; the agent
must explain its state. To restart after stopping, use auto-build again, read the new status report
and explicitly confirm. The same fresh start is required if continuity after interruption is uncertain.

Keep the main chat open while Auto Build uses fresh subagents for successive activities,
automatically applying each card's exact supported model and reasoning level. Missing/unsupported
settings or fresh-worker capacity pause; no silent fallback. Expect one short completion summary
and required questions. Live subagent orchestration, question delivery, model switching, interruption,
recovery and quiet reporting remain unverified; unsupported controls require explanation and,
where required, a pause. See [the governing procedure and limitations](ORCHESTRATION_BOLT-ON.md).

Routine worker/reviewer progress messages and parent wait-by-wait narration are suppressed.
Required questions, blockers, stop notices and completion reports remain prompt. Higher-priority
host instructions may require brief interim updates; client activity labels cannot be hidden by
the harness. Old sidebar histories remain; archived unfinished work needs your explicit direction
before reopening or transfer, and must be reconciled before any replacement activity.

## Design advice and mockups

> Use product-design to compare the current journey with my selected demo. Identify approved exceptions and show the most important gap. Do not redesign or implement it.

> Show the proposed change in a local interactive mockup using the same example and layout as the original. Explain what would feel different and which parts are simulated.

## Adding, changing and fixing

> Use add-feature. I'd like the application to: [new capability].

> Use change-feature. [Feature] currently does [behaviour]. I'd like it to [desired behaviour].

> Use fix-bug. I did [steps], expected [outcome], and saw [actual outcome].

The agent assesses impact, obtains any required approval, and uses the shared build procedure.
For a released or operationally used application it identifies the separate release step; built does not mean live.

**Use a local preview for real work**
> Use go-live for a lightweight local handover. Check opening/stopping, the exact version, working data and recovery, and prepare one Release brief. I do not need hosting.

**A preview is already in daily use**
> I already use this application for real work. Protect its installation and working data before any edits or write-capable checks, and assess what local handover is still missing. Do not stop it or claim an earlier approval.

**Try Lite with a non-developer**
> Help me run the optional LITE_TRIAL.md procedure alongside the existing checkpoints, using safe example data. Record actual feedback and help needed; do not claim a trial passed before the owner tries it.

## Understanding and checking

**Review harness consistency (read-only)**
> Use check-harness. Review this harness for policy consistency, correct links, skill routes, workflow logic and fitness for purpose. Report findings without changing files.

For comparison, add: “Also compare the installed harness at [project folder], preserving its approved adaptations in the assessment.”

**Recommend a model for the next phase**
> Use the pinned session lookup for my next task. For this requested comparison, check official guidance and explain relevant alternatives, speed/usage trade-offs, sources and the date checked. Use any available picker evidence without requiring an account inventory. If options are unknown or unavailable, say so and give explicit conditional advice. Do not switch settings or log which settings I used.

**Advise whether a fresh chat would help**
> Tell me whether a fresh chat would help this task and why, separately from any model recommendation. If I agree to move, prepare the project handover and a short opening prompt during authorised work. Don't create a chat or reset approvals or debugging attempts.

**Status and tool advice only (read-only)**
> Use status-report. Show the next skill, relevant model/effort advice and whether a fresh chat would help. Report any missing handover information without editing files. Stop after the report.

> Explain that in plain English, with an example, and tell me what you recommend.

> Keep routine updates focused on what I can use and the next action.

> What will this cost to build and run? State your assumptions and when you checked prices.

> Show me how I can check this myself, including where to open it and what I should see.

> Show me the owner guide. How do I open and stop the application after restarting my computer?

> What could go wrong if I approve this? How would we recover?

**Independent review (fresh session or different reviewer)**
> Read AGENTS.md and modules/[name]/SPEC.md. Review code and tests against the acceptance criteria. Look for tests that could pass with broken behaviour, missing checks and changes outside scope. Report findings; don't change files.

**Optional independent whole-release review**
> Use go-live and include the optional independent whole-release review for this candidate. Prepare the records and a short opening prompt for a fresh reviewer context. The reviewer must independently load the approved requirements, inspect the exact candidate and actual results, and distinguish tests rerun from evidence merely inspected. Don't select a different model, create a user chat, fix code or deploy as part of the review. Keep it as a release checkpoint until resolved.

**Opening a prepared independent release review in a fresh chat**
> Read AGENTS.md and the go-live skill. Follow the independent-review scope and exact candidate recorded in the lead module STATE. Independently load approved requirements and decisions, inspect the candidate and primary evidence, and perform only authorised safe checks. Record coverage, actual checks, gaps and findings in the lead module STATE. Do not implement fixes or deploy. Preserve the pending release checkpoint.

## Permissions and harness updates

> Prepare a decision brief to record spending limits in PROJECT_RULES.md: one-off [amount], monthly [amount].

> Propose this harness-rule update for review: [change]. Explain its effects and recovery approach before applying it.

> Apply the harness changes I have just approved, update references and version history, and check consistency.

> At release, help me choose who will initiate maintenance and whether to set a reminder. Don't claim a schedule exists until it is configured.

## Pausing and recovering

> Stop. Don't change anything else. Explain what you were about to do and why.

> Don't proceed until I approve. Prepare a decision brief.

> That is outside what I approved. Explain how to recover the last change, preserving my other work, before doing it.

> You are stuck. Prepare a blocked brief with options and a recommendation.

> Review the existing failed-attempt history and classify the blocker. If deeper diagnosis could help, recommend one bounded diagnostic pass with clear success/stop conditions. Don't change settings or begin another speculative retry cycle. Keep the cumulative attempt count.

> Do not install, buy, deploy or send anything. Tell me what you would do instead.

> I may have pasted a secret into this chat. Don't repeat it. Tell me what to do.

## Approving

> Approve DB-[number], Option [letter].

> Reject DB-[number]. [Reason, optional.]

> Request changes to DB-[number]: [desired changes].


## Requested model advice

Routine reminders follow [section 18](harness/18-model-selection.md). On request, discuss broader choices without changing settings or the pinned defaults. Official sources checked 2026-11-30: [Models](https://learn.chatgpt.com/docs/models) and [Model selection](https://developers.openai.com/api/docs/guides/model-selection.md).

- Sol supports everyday coding; Astra suits demanding engineering/analysis. The owner's routine pins are GPT-6.1 Sol and GPT-6.3 Astra, even where newer versions are offered.
- Choose GPT-6.1 Sol Medium for the Auto Build parent. Ordinary builds use GPT-6.3 Astra Low (Light on desktop), subject to section 18 overrides.
- GPT-6.1 Terra is a fast, efficient option for visual understanding and navigating apps; OpenAI's current software-engineering ordering puts Terra below Sol and Astra. It is not an engineering upgrade. Exact cost comparisons need current pricing evidence.
- GPT-6 Luna suits focused, repeatable extraction/transformation tasks. It supports Max, not Ultra.
- Light (desktop/IDE) or Low (CLI), Medium, High and Extra High are the actual labels; higher reasoning can increase time and usage. Max gives longer reasoning on one task. Ultra distributes divisible work across parallel subagents, rather than adding more single-agent reasoning beyond Max.
- Max may be hidden in desktop app settings. For Ultra, use Settings > Configuration > Ultra in model picker slider; CLI exposes supported Max/Ultra through /model > More reasoning…. Availability is model/client/account dependent.

> Should I use Ultra for this task? Explain whether the work has independent parts, the coordination/checking needed, and whether single-task reasoning is the better fit. Do not start parallel work or change settings.

Ultra requires an explicit owner request because the harness has no general parallel-subagent workflow. Asking for advice is not such an execution request. Existing authorised independent reviews still inherit settings. Max is not a routine recommendation except for section 18's authorised reasoning/diagnosis pass. No model/effort change resets attempts or grants another correction.
