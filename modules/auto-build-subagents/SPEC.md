# Proposed Auto Build subagent and model-adherence amendment

Status: approved under [DB-036](../../docs/decisions/DB-036-subagent-auto-build.md). These requirements govern the amendment; implementation evidence is in STATE.md. Applies to the bare harness and a selective MealMind installation. No product requirements are changed.

## Request and authority

Owner request, 3 December 2026, verbatim (no redactions):

> Right, in that case, lets make all of these corrections. But then Let's switch back to specifically using subagents instead of new sidebar chats - they can automatically switch models which is a bigger benefit that visibility of task completion in the sidebar. I realise we're chopping and change rules and amendments here, so make sure these are all carefully implement. Please produce a proposal to amend the bare harness here and mealmind. Also have another look at ensuring that the life commentary about/from subagent activity is kept to the minimum which is already prescribed.

The owner approved the concrete proposal on 3 December 2026 with “Approve”. Installation is authorised within its boundaries. This replaces the earlier unpersisted sidebar adherence draft, which was never installed or approved. Supersede only affected execution/model clauses of DB-031 / MealMind DB-095 after approval, preserving their historical text. Preserve later no-adoption, short-entry, explicit-skill, quiet-parent, consistency and bounded-replanning amendments. Do not restore the old 1.10 files wholesale.

## Candidate behavior

1. **Activation.** Auto Build remains optional and needs no separate adoption brief. The parent completes its own fresh read-only status report, then asks for confirmation of the named run boundary, sequential fresh subagents, automatic model/effort selection under the existing lookup, and necessary messages. No pre-confirmation worker or run-record write. Ordinary manual model/chat control remains unchanged outside this exception.
2. **Model/effort adherence.** The confirmed mode and applicable auto-build skill explicitly instruct both overrides for progression workers. Resolve GPT-6.1 Sol to `gpt-6.1-sol`, GPT-6 Astra to `gpt-6-astra`, Medium to `medium`, Extra High to `xhigh`, Max to `max`; verify against current tool support before launch. Do not upgrade versions or choose Ultra. Preserve the lookup's ranking and Max's separately approved bounded-diagnosis gate. A model override alone is insufficient: always pass the effort too.
3. **Correct recommendation.** Establish the actual next activity, including applicable consequence/architecture/diagnosis overrides. A build label does not erase an applicable override. Do not infer that every synthetic cleanup test is a destructive operational action. If the card contradicts governing evidence, correct its recommendation before dispatch and explain a material change once. Do not silently choose another pair while claiming adherence. Conditional picker advice can become actionable when the subagent tool confirms the exact pair; it does not establish the owner's UI picker availability.
4. **Missing/unsupported settings.** Missing or placeholder fields, unavailable pairs, changed tool restrictions and unresolved permission pause dispatch. No fallback to configured defaults, inherited settings, another model, lower effort or sidebar chats. The owner may explicitly choose an alternative; preserve that instruction and disclose its difference from the card. The parent never changes its own settings to match a card.
5. **Fresh creation and context.** One newly spawned subagent per routing-card invocation, even when the next skill is the same. With the current collaboration tool, overrides require `fork_turns="none"`; do not use the full-history fork. A concise prompt carries the verified project directory, run/launch identity, boundary and record pointer, explicit holds/exceptional instructions, and a link to shared activity entry. End with `Use <exact SKILL from the current card>.` The worker loads repository rules itself. Do not copy the ACTIVITY field as a substitute implementation plan. The worker never becomes the orchestrator.
6. **Identity and capacity.** Keep one progression activity running at a time; reserve practical capacity for required reviews. Record requested and acknowledged identity and check uniqueness across all prior activities. A completed activity is never reused for another card. Interrupting an agent is not proof that a slot was freed. Use only observed supported lifecycle controls, preserve histories, and pause if fresh creation is unavailable. Timeout/unknown acknowledgement requires reconciliation before another launch.
7. **Human pauses and resumption.** Distinguish a finished tool turn from a finished skill invocation. A Waiting-for-human result can leave the same invocation unfinished. Answers/steering/reconciled continuation may use that worker; another routing activity may not. An interrupted worker does not gain another correction allowance. Inspect its original settings before resumption where observable; never claim a new recommendation retuned it. If settings differ and no supported authorised correction exists, pause rather than duplicate work.
8. **Review delegates.** Independent reviewers remain permitted and must not have authored the candidate. They inherit the activity's settings under existing rules, without an override or a new routing invocation. State unverified inheritance honestly. Do not allow nested implementation/progression delegation. Quiet-reporting restrictions apply to reviewers too.
9. **Quiet worker reporting.** No routine parent messages about plans, partial findings, tool steps, tests or keep-alives. Keep evidence in normal records. Promptly deliver required questions, blockers, safety/authority issues and stop/hold/uncertain-state notices. Return the normal skill report and routing card, without an extra return schema. Host-required visible commentary remains binding and is not a reason to also send routine parent messages.
10. **Quiet parent reporting.** Use supported bounded agent waits/inventory and receive critical messages; adapt the existing event-based parent rules instead of retaining sidebar-specific wait calls. No launch announcements or narration of each wait, test, commit or backup step. One short summary per completed activity, grounded only in that activity's accessible result, plus required owner-facing report/card. No unsolicited routine progress requests to workers. Host-required updates use the minimum permitted cadence and a short verified statement; do not hard-code a timer into portable rules. User-requested status and urgent interventions remain prompt. Client tool labels are outside the harness's control.
11. **Preserved progress controls.** Keep skill loading, existing approval gates, cumulative debugging limits, M1 checkpoint, bounded task sizing, step 3B safe decomposition and the single planning-only handoff allowance. Planning returns before fresh implementation begins. Keep the parent-open reminder for Auto Build and ordinary new-chat guidance outside it. Run/launch records stay in existing STATE/HANDOVER; preserve previous sidebar IDs as historical identifiers, never reinterpret them as subagent IDs.
12. **Safe transition and archived chats.** This amendment does not resurrect, archive, delete or retune existing sidebar chats. Archived unfinished work requires explicit owner direction to reopen/transfer it, plus execution reconciliation. For MealMind, finish/reconcile the active sidebar activity and its parent at the recorded stop boundary before replacing their executable rules. A future subagent run starts from fresh activation and reconciled current records. If an old task is unfinished, resolve its control and recovery state before any replacement worker; no parallel replay. Installation must not release the owner's stop after T4c1a.

## Implementation scope after approval

| Area | Required treatment |
|---|---|
| AGENTS.md; harness/04-operating-model.md; harness/18-model-selection.md | Replace sidebar-only and default-settings clauses with the narrow confirmed-run subagent/model exception; retain manual/reviewer control and pinned lookup |
| ORCHESTRATION_BOLT-ON.md; .agents/skills/auto-build/SKILL.md | Make fresh subagent dispatch, explicit pair/fresh context, lifecycle, short entry, controls and quiet monitoring one consistent procedure |
| .agents/skills/build-next/references/planning.md | Change Auto Build planning-handoff context wording only; retain sizing, safety and allowance limits |
| .agents/skills/status-report/SKILL.md; SETUP_CHECK.md; relevant templates | Reconcile routing/reminder/capability checks without granting activation or weakening read-only reporting |
| README.md; PROMPTS.md; MealMind docs/harness/HARNESS_GUIDE.md | Explain one run confirmation, automatic supported pair selection, reduced sidebar visibility, pauses/capacity and minimal commentary |
| PROJECT_RULES.md; version/changelog; existing maintenance records | Selective installation/version evidence and precise supersession pointers; preserve project-specific permissions, backup arrangements and owner pins |
| Approval archives | Add only allowed narrow Superseded pointers after new approval; no historical rewrites or removal |

Before writing: inventory every current consumer, inspect complete affected sections and installed adaptations, preserve originals including uncommitted edits, and stage candidate rules separately. Recheck hashes and active work before installation. The table is a scope map, not permission to overwrite whole files. Keep application source, runtime/data and current product task records outside the implementation except necessary non-overwriting maintenance pointers.

## Acceptance scenarios

| Case | Required result |
|---|---|
| First invocation | Fresh report, then confirmation naming delegation/settings authority; no worker beforehand |
| Build card Sol Medium; next planning card Astra Medium | Two different new worker IDs, `fork_turns=none`, exact respective model and effort arguments |
| Architecture card Astra Extra High | `gpt-6-astra` with `xhigh`, with underlying scope/approval gates respected |
| Astra Max card without approved diagnostic gate | Pause; model selection grants no diagnostic allowance |
| Same pair on consecutive cards | Still a new worker per next invocation |
| Missing/unsupported pair or card conflicts with lookup | Pause/correct before dispatch; no silent default or effort substitution |
| Waiting-for-human tool turn ends | Deliver question once; answer goes to that same unfinished invocation |
| Completed, interrupted, unknown or capacity-exhausted worker | No new activity on an old ID; reconcile uncertainty; no claimed capacity release without evidence |
| Full-history fork supplied with model override | Reject launch configuration; use supported fresh-context route |
| Routine worker/reviewer updates or repeated wait timeouts | No routine parent message or narration; only host-required minimal update if due |
| Question, stop, safety issue or completion arrives | Prompt nonduplicated intervention or one completion summary; retain report/card |
| Archived old sidebar activity or active MealMind work | Preserve history and stop boundary; no automatic reopen, hot migration or duplicate execution |
| Oversized task | Existing bounded replanning and fresh subsequent activity, not another human gate solely for size |

Verify by focused diff review, local link/reference checks, cross-copy semantic parity and independent non-author scenario review. After approval, implementation review may use an authorised review delegate with inherited settings. A live progression smoke test is a separate explicitly invoked and confirmed run with harmless scope; this proposal starts none. Report requested/acknowledged settings separately from independently observable effective settings, and do not invent hidden model telemetry. No new settings database is proposed.

## Recovery and limits

Stage rules separately from active instructions; original Git and byte copies support rollback. Preserve MealMind's current product records and backup exclusions. The bare harness's existing public-history privacy blocker remains. No upload/publication is authorised by this proposal. The exact future host tool schema governs; if it no longer permits skill-directed overrides, pause and explain instead of disguising a fallback as adherence.
