# 18. Selecting a model and reasoning level

Use this harness lookup for [section 4](04-operating-model.md#model-recommendations-and-fresh-chat-advice) reminders and status reports. The owner pins GPT-6.1 Sol and GPT-6.3 Astra; do not migrate versions automatically. Recommendations never depend on the owner's currently selected model.

## Establish the next task

Use STATUS and governing evidence for the actual next session, not the previous session or whole project. A build task's routine previous-task entry review does not reclassify it. Missing access, tools, service availability, evidence or a product decision requires resolving that blocker, not increased reasoning.

## Session lookup

For the Auto Build parent recommend GPT-6.1 Sol · Medium for orchestration only. The owner selects it manually. Keep parent settings unchanged. Routing cards and reminders describe the underlying activity using the rows below, independently of the parent.

| Row | Session or override | Recommendation |
|---|---|---|
| Build | Task sessions, single-session implementation, connect-pieces, maintenance-check fixes, and non-material add/change/fix work | GPT-6.3 Astra · Low |
| Decide, design or review | Start-project discovery/requirements/architecture; planning; material add/change/fix assessments; milestone-review and completion/go-live reviews; diagnosis spanning modules | GPT-6.3 Astra · Medium |
| Harness update | Operating-rule changes to AGENTS.md, harness/, .agents/skills/ (formerly skills/) or templates/, section 10 item 11 | GPT-6.3 Astra · Medium |
| Consequence override | Session work covered by section 10 item 5, 6 or 7, including already-approved work | GPT-6.3 Astra · Medium |
| Architecture or contract decision | Preparing a section 10 item 6 brief, including initial architecture/technology-stack selection | GPT-6.3 Astra · Extra High |
| Bounded diagnostic escalation | Owner-authorised bounded pass whose Blocked brief classifies a reasoning/diagnosis problem under section 13 | GPT-6.3 Astra · Max |

Apply all relevant rows: Astra Max > Astra Extra High > Astra Medium > Astra Low. Max applies only to the authorised pass, not preparing its brief or a subsequent correction. Equal-result justification priority: bounded diagnosis, architecture/contract decision, consequence override, harness update, decide/design/review, build. Cite all applicable consequence items in numeric order.

## Verify the available choices

Official sources checked **2026-11-30**: [Models](https://learn.chatgpt.com/docs/models) and [Model selection](https://developers.openai.com/api/docs/guides/model-selection.md). Verified identifiers include GPT-6.1 Sol (`gpt-6.1-sol`), GPT-6.1 Terra (`gpt-6.1-terra`) and GPT-6 Luna (`gpt-6-luna`). Newer documented Sol/Astra versions do not override the owner's pins.

Owner pin updated 2026-12-12 to GPT-6.3 Astra (`gpt-6.3-astra`). The current delegate-tool listing confirms Low (`low`), Medium (`medium`), Extra High (`xhigh`) and Max (`max`) support. This is tool-availability evidence; the 2026-11-30 official-source date above is unchanged and does not verify the newer pin or owner picker.

Use actual client labels: Light in desktop/IDE, Low in CLI; Medium, High, Extra High, Max. A delegate tool's list does not establish the owner's picker. Unknown options require conditional advice, not an account inventory or a request to log settings. Never infer the current selection.

If the recommended effort is absent, explicitly name the first evidenced offered option in this same-model preference order: Light/Low → Medium, High, Extra High; Medium → High, Light/Low, Extra High; Extra High → High, Medium, Light/Low; Max → Extra High, High, Medium, Light/Low. These are the nearest eligible alternatives with higher effort winning ties. If the pinned model or every eligible alternative is unverified/unavailable, retain a conditional desired recommendation and state the limitation; never silently substitute models or efforts.

Before a reminder/status report recommends, a recorded source date over 60 days old requires a read-only official-docs lookup without project text in queries. Refresh sooner for contradictory evidence. Verify every changed OpenAI-model fact against a dated official source. Failed verification leaves the date unchanged: disclose stale evidence and qualify advice. Put source/date evidence in authorised task records or the read-only response. Do not block authorised work to obtain model preferences.

## Write the recommendation

Keep section 4's block unchanged; justify by row and trigger. A status report classifies its evidenced next activity. Blocked work names the gate and permitted resolution, not execution permission. No next activity uses `MODEL: Not selected`, `SKILL: None`, and the waiting/completed state in ACTIVITY. Unknown options use `MODEL: Conditional - [model] · [effort]`.

Never recommend Ultra, Terra or Luna in a routine reminder; Max has only the bounded-diagnosis exception above. For requested comparisons, verify current official guidance, explain task fit and speed/usage trade-offs, date the sources, and qualify unknown model/client/account availability. Preserve the pinned defaults and owner control of settings. Max extends single-task reasoning; Ultra uses parallel subagents for divisible work; Luna does not support Ultra. Max may be hidden in desktop settings. Ultra: Settings > Configuration > Ultra in model picker slider; CLI: /model > More reasoning…. Ultra needs an explicit owner request because this harness has no general parallel-subagent workflow; existing authorised independent reviews remain permitted.

## Preserve control and evidence

Outside the confirmed Auto Build progression exception below, the owner selects settings and chats. Authorised review delegates inherit settings; disclose unestablished inheritance. Preserve independent-review rules, permissions and cumulative debugging limits across model/chat/compaction changes. Add no logging of model/effort used or account options; existing “model/effort if observable” fields remain unchanged.

### Auto Build launch settings

After fresh-report run confirmation, the auto-build skill explicitly instructs the parent to spawn
each progression subagent with the exact routing-card model AND reasoning level under this lookup.
Verify current tool support; use the required fresh no-history context for overrides. Conditional
picker advice does not prevent verified tool-supported dispatch. Correct a contradictory card before
launch; do not infer consequence overrides solely from synthetic cleanup tests. Missing/unsupported
pairs pause, never silently default or substitute. Max retains its separate diagnostic gate.
The bolt-on owns activation, mapping, lifecycle and evidence. Parent settings and independent-review
inheritance stay unchanged; this exception is not a general model-selection permission.
