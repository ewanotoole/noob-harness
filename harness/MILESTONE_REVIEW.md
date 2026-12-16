# Milestone progress and quality

Use this procedure for delivery work in manual sessions and Auto Build. The [review skill](../.agents/skills/milestone-review/SKILL.md) is auxiliary. It checks the route to the next approved usable result. It cannot alter scope, acceptance or authority. Keep [cumulative effort and independent work selection](08-modules.md#cumulative-effort-for-one-outcome), [debugging limits](13-debugging.md), [completion checks](09-completion.md), project obligations and [Auto Build controls](../ORCHESTRATION_BOLT-ON.md#milestone-review-routing) in force.

## Preserve quality before claiming progress

At ordinary work selection and each review, compare the hardest open prerequisite with the proposed next step. Challenge easy-task selection, repeatedly postponed work, pressure to skip legitimate investigation, premature implementation and unresolved design risk. Trace the affected requirement, credible consequence, evidence and verification point. A time threshold invites review, never a target to beat. A difficult investigation may be the right next step even with no counted advance.

For a user-facing journey covered by the review, use [product-design](../.agents/skills/product-design/SKILL.md)
to compare the available screens and transitions together against the selected references.
Reuse relevant evidence. Preserve read-only limits. No additional milestone event or approval step.

At each existing full review identify the earliest approved result the owner can try. Compare the remaining steps, hardest prerequisite and owner interruptions with the previous assessment. Name what actually moved closer and explain any increased distance despite credited work. Apply [section 8](08-modules.md#cumulative-effort-for-one-outcome) using observed progress and outstanding duties. A working helper can advance its own requirement without demonstrating the product journey. Keep genuine investigation and due safeguards. No new scoring or separate review.

Apply [engineering judgement](08-modules.md#engineering-judgement-and-proportionality) and [evidence sufficiency](13-debugging.md#evidence-sufficiency) to the proposed route. Check against actual delivery evidence whether anything needs building or repairing, including [test support](13-debugging.md#automation-for-attended-tests). Compare remaining effort and risk with the simplest viable alternative. Challenge both missing and excessive checks, including repeated owner work. Retain uncertain protections while resolving gaps. Reuse the existing assessment and dispositions.

For **each** recommendation to omit, simplify or postpone work, identify the original obligation and use one classification below. Record the listed fields against primary evidence in the assessment. Never treat a classification or a successful guard result as permission.

| Classification and code | Required evidence and action |
| --- | --- |
| Unnecessary / unnecessary | proof that no outstanding requirement, mandatory check or credible material risk depends on it. Keep it if uncertain. |
| Already covered / covered | proof of sufficient candidate- and environment-matched evidence. Check changes, affected readers and explicit freshness requirements. |
| Premature / premature | why waiting is safe, accountable owner, original due trigger and required proof. Keep open in the obligations index with a pointer from the dependent card or acceptance gate. Recheck at every handoff and before the trigger. Never roll the deadline forward through a review. |
| Simplifiable / simplifiable | alternative and proof of equivalent protection. Verify the replacement against the original failure and acceptance criteria before relying on it. |
| Essential / essential | why the work or investigation remains required. Retain uncertain protections here until resolved, regardless of schedule. |
| Scope reduction / scope-reduction | brief reference or pending trigger. Keep the requirement in force until a [Decision Brief](03-approvals.md) receives explicit approval. |

At entry and before dependent implementation, use, acceptance or release, check due obligations against the proposed action. Missing proof blocks the affected action. Repeated deferrals require explicit challenge against the **original** trigger. Cite the original assessment for unchanged open items. Only a separately authorised change can supersede a binding condition. Even an approved change does not rewrite the earlier history. Never remove, weaken or silently delay mandatory checks, security, privacy, data integrity, financial controls, regression, independent reviews, owner acceptance or release gates. Never credit deferral alone as delivery.

### Reconsider the milestone

At each existing full review compare the parent outcome and the earliest owner-checkable
result with the previous review. Identify the task evidence, the decision or capability that
changed and the milestone conditions still outstanding. Include cumulative effort and owner
interruptions across related activities. A conclusive negative result can eliminate an option.
An inconclusive result leaves the question open. Neither demonstrates the desired behaviour.

When successive reviews leave the same usable result distant or further away, reassess the
milestone structure in this review, even if helpers received advancement credit. Trace the
blocking dependency to its source. Compare keeping the route with a thinner end-to-end
demonstration, a different order of permitted outcomes and deferring optional preparation.
Consider whether a prerequisite belongs at a later gate. Apply the [selection comparison](08-modules.md#choose-the-next-outcome)
and the quality dispositions above. Explain why an option is unavailable if no alternative fits.

Record the conclusion with the existing review and return one next action. Retain the route
only with a specific remaining question, useful evidence and a stopping condition. Otherwise
redirect within authority, propose a material change under [section 7](07-changes.md) or stop
with the precise release condition. Preserve all original criteria, owners, deadlines, attempts,
M0 exit, M1 owner acceptance and release gates. Do not move work across a binding boundary by
renaming it. No new review signal, arbitrary time or activity cap, automatic split or reset.

### Challenge a technical stop

At each full review, finish the comparison with the last review in plain language. What can the
user now do or what necessary uncertainty was resolved? Which dependency still prevents the next
usable result? Count decisions and helper checks at their true scope. If the same step still cannot
be tried, redirect effort to the smallest observation that changes the route. Continue a difficult
investigation only with a distinct question, credible way to settle it and stopping condition.
Preserve useful independent work and [all deferral conditions](#preserve-quality-before-claiming-progress).

Before treating a technical difficulty as terminal, the writer and existing independent milestone
reviewer must challenge it against primary evidence. The reviewer independently tries to disprove
the proposed stop. Cover these questions once in the existing assessment.

1. Which exact approved behaviour or safeguard is at risk, and at what point is proof required?
2. Which source makes the condition binding? Distinguish owner choice, approved contract,
   observed platform limit and an agent's proposed method. Trace inherited restrictions to their origin.
3. Under the actual exposure, how could omission hurt someone? State the credible consequence
   and uncertainty. Missing documentation alone cannot establish impossibility.
4. What simpler equivalent evidence or bounded trial could distinguish the outcomes? Compare
   with the existing route. Separate prerequisites to proposing a test from facts only it can establish.
5. What safe investigation is still available, who can perform it and what result changes the decision?

For example, requiring one trusted service need not imply a database must identify each release.
Test whether all permitted versions enforce the same protections. A newly accepted risk or an
explicit single-version rule still needs the owner's decision before departure.

Finish permitted investigation within the existing activity where possible. Otherwise route one
distinct justified next result, an approval for a concrete change or an evidenced stop with a
release condition. Never infer consent, grant access or ask the owner to research an engineering gap.
Stop unsafe work immediately. Owner stops, actual holds, time limits, uncertain execution and exhausted
attempts take precedence. This challenge gives no extra diagnostic attempt. Use the existing blocked
signal for a newly blocked mandatory dependency with no alternative. Reuse a still-valid independent
challenge for unchanged evidence. If necessary review evidence is unavailable, keep progression paused
and explain the gap. Do not launch a review merely because a run ends.

## One source of evidence

Use Python 3.12+ from the project root. Run `python -B harness/milestone_review_guard.py M0` with the actual milestone. Pass each current known completed launch, manual entry or completed ledger activity as `--known ID` when reconciling. Compare with run and ledger evidence since adoption, including interruptions. The helper reads PROJECT_RULES.md, STATUS.md and ordinary module STATE files with [verified sealed volumes](VOLUMES.md#reading-and-recovery), checking local Git membership where available. Reserve these for public project records inside the checkout. Never use private inputs, links or execution from records. It cannot discover a wholly unrecorded session, prove the truth of a claim or adjudicate permissions.

Each milestone has one lead module and a single chronological sequence **across modules**. Use existing STATE records below their obligations indexes. One writer only. Place a line beginning MR1 followed by one JSON array outside code fences beside the evidence it cites. Use one unique simple ASCII Markdown heading per evidence section in that same file. Anchor tokens are lowercase, spaces replaced by hyphens, no leading hash. Use only stable non-sensitive identifiers (ASCII letters, digits, slash, period, underscore, hyphen or colon, starting alphanumeric, at most 120 characters). No transcript. Adjust example identifiers to the actual work.

At new project setup designate the first lead STATE before delivery starts. An established project needs a verified dated starting assessment, accountable reviewer and explicit cutoff. Never initialise a missing history to zero by assumption. On authorised milestone transition keep prior records and create the new baseline only after checking predecessor gates and carrying forward open obligations. Blank starter, read-only requests and unrelated harness maintenance do not create product history.

```text
MR1 ["M0",0,"baseline","start-M0","starting-assessment","new","5","3","10"]
MR1 ["M0",1,"start","run1/L01","save-check","design","save"]
MR1 ["M0",2,"finish","run1/L01","save-check","done","output","AC1"]
MR1 ["M0",3,"signal","cost-change-1","cost-evidence","effort"]
MR1 ["M0",4,"start","run1/L02","review-one","review","M0"]
MR1 ["M0",5,"review","run1/L02","review-one",3,"independent",[{"class":"premature","obligation":"AC2","why":"requires device","owner":"client lead","due":"before phone acceptance","proof":"device trace"}]]
```

- Fields 1–5 are milestone, consecutive event number starting at zero, type, identity, and evidence anchor. Start and result share identity and module. Other IDs are unique. At most 4096 characters per line. Use short evidence pointers for detailed justification. Baseline mode is new, self or independent.
- Record start at entry using run/launch ID or a stable manual ID. An authorised interim entry uses its reserved ID and the special format below. Name category and stable outcome. A verified executable next step is the exit for replan. Categories are plan, replan, design, investigate, build, test, fix, integrate and completion. Count one delivery invocation, even with administration, failure, blockage or abandonment. Do not count commands, individual checks or support agents separately. If recorded separately, pure administration, backup, status, waiting and support use those exact categories and finish with "excluded","none","-". Read-only skills write nothing. No product count for the milestone review itself.
- Finish once at safe closeout with done, failed, blocked or abandoned, then advancement and obligation ID (or "none","-"). Count only a newly satisfied criterion, required output meeting exit conditions, accepted decision removing a blocker, verified dependency removed, working increment, newly executable step or authorised elimination of unnecessary work. Codes in that order are criterion, output, decision, dependency, increment, executable, removed. A proposal, document volume, new criteria, task split or repeated check alone is none. Check the meaning against the existing obligation and original evidence. Reject unsupported or repeated credit even under new IDs.
- Waiting, interrupted activities and partial reviews retain the original open start. Reconcile execution, ownership and evidence before resuming that work, never duplicate the count or start ordinary delivery over it. Only the explicit [owner-directed review exception](#owner-directed-review-exception) supports one named intervening activity. A failed review never resets counts. Reconcile a replacement reviewer explicitly to the same review event and record the actual new invocation and identity, never reuse a completed worker.
- Record a signal once per distinct reason and evidence at a safe boundary outside any start/finish pair. Codes: effort when section 8 growth changes the work needed for a required output or an existing forecast, adds a prerequisite to the shortest route or invalidates the next result; blocked for a newly blocked mandatory dependency with no eligible alternative; exit before recommending milestone completion with unreviewed evidence; owner for each explicit fresh review request. If an active worker discovers a signal, retain it in its evidence and record it immediately after finishing. Coalesce concurrent reasons. Never resignal an unchanged reviewed circumstance. Preserve mandatory holds first.
- Review result fields are the exact sequence **immediately before its start**, self or independent, and a list of quality dispositions. Each object has class, obligation and exactly the fields named in the quality table (proof, why, owner, due, alternative or brief as applicable). Use [] only when recommending no omissions, simplifications or postponements. Require a new evidence heading. Record the decision rationale and open duties in prose, not in the counter. Only a completed supported review resets interval and streak through its cutoff. Cumulative effort, lifetime count, attempts, unresolved risks and holds survive.

### Activity by outcome

Use the existing final field of a delivery start for the [parent outcome](08-modules.md#choose-the-next-outcome).
Retain the exact approved identity on a reserved interim activity and the original key on
replans. Preserve past rows and the meaning of every advance. For a scoped read-only summary
add `--outcome save` to the usual guard command. Repeat the flag only for verified aliases of the
same result. Pass the same known IDs. Keys are exact, public and scoped to one milestone.

The optional `outcome_activity` groups closed delivery invocations across workers, review intervals
and modules, including failed, blocked, abandoned and authorised interim finishes. Duplicate keys
count once. It omits review and administrative entries. First and last finish numbers delimit
observations, not elapsed work. Any unmatched key gives `unmatched_keys` instead of partial totals.
A RECONCILE decision withholds the summary. The ordinary decision, cutoffs, inline duties,
exceptions, counters and exit codes are unchanged.

Check the actual activities and cost evidence. A reused or broad key cannot establish attribution.
A key match cannot prove complete history, time spent, owner effort, task completion, outcome
value or readiness. Keep those judgements with the writer and reviewer. No retroactive credit.
Apply existing advancement rules at the original closeout.

### Independent review within an outcome

A useful challenge can be short. Check the [review question](OUTCOMES.md#2-challenge-the-smallest-sufficient-scope) and [cost observations](OUTCOMES.md#8-measure-administrative-effort-proportionately). With no mandatory milestone review due, a focused technical challenge can use an independent Verifier. It earns no review reset or milestone credit.

When the current worker's assessment itself triggers REVIEW before a recommendation is settled, finish the assessed event once at its safe boundary. Record the signal and verify REVIEW first. The same writer may retain the unfinished proposal while a fresh non-author performs the full milestone-review procedure as a read-only internal reviewer. Require supported isolation, inherited settings, reviewer capacity and confirmed control. In Auto Build the parent verifies the boundary and route. The writer records the existing review start and result under a distinct review identity, not a second delivery. Preserve the exact cutoff, primary evidence, reviewer attribution, every quality disposition and the reviewer's ability to block. No writer edits to the reviewed candidate during review, no nested reviewer delegation or implied authority.

After a valid result and recheck, the writer can reconcile the findings and present the resulting brief within the same invocation using one administrative closeout. No extra progress credit for that reconciliation. Reopen affected review if a change invalidates its evidence. A genuine new task, independent completion or release, earlier recovery requirement, owner stop or unconfirmed review forces the applicable boundary. Use the dedicated review route for an assessment already due at entry, a distinct milestone-wide outcome, an explicit dedicated checkpoint or when internal independence, scope, model or controls cannot be met. Unsupported review remains blocking.

### Owner-directed review exception

A paused milestone review is still due. Use this narrow procedure only for an owner explicitly directing a bounded change of sequence during an open review. A status question, urgency, routine confirmation or an agent recommendation cannot substitute. Preserve the exact redacted instruction, purpose, original cutoff, decision ID, stated end condition and necessary separate authorisations. Resolve an ambiguous instruction first. Require confirmed inactivity of the reviewer, commands and delegates. No overlapping writers. Owner stops, safety, cleanup, deadlines, resource limits, debugging, build reviews and release approvals still prevail.

For new exceptions only, use the existing lead STATE sequence. For example after review start 4, append `MR1 ["M0",5,"exception","run/L03","owner-direction","run1/L02","stopped","DB-201","prepare-input","first-stop"]`. The unique reserved launch identifies one bounded outcome. Reference a real approved decision and a specific end condition in the evidence. The checker verifies structure only. Verify permission and expiry against the actual owner wording before each step. After reconciling the display require REVIEW with matching `exception_only`, authority, outcome, expiry and original cutoff. Never treat this as ordinary ALLOW. No other launch is eligible.

At entry use `MR1 ["M0",6,"interim","run/L03","input-work","build","prepare-input"]`. An unfinished entry permits reconciliation of that same invocation only. Record its normal finish with actual disposition and `"none","-"`. Preserve evidence and attempt counts. The work counts once without advancement. Stop at the first completion, interruption requiring a stop, owner withdrawal, expiry, boundary change or failed prerequisite. For a conclusively unused reservation record `cancel` with the reserved ID, evidence heading and `"unused"` instead. Never cancel an uncertain launch.

After either exit RECONCILE requires [independent replacement](#interrupted-review-replacement) against the original cutoff before ordinary delivery. Retain the later activity count and no-progress streak beyond that cutoff. Assess the intervening evidence and any new trigger separately before relying on it. The exception cannot renew itself or authorise a second activity. A legacy suspension stays unresolved until explicitly reconciled against its real evidence. Never invent retrospective permission, timestamps, events or credit.

### Prospective interval changes

For a new baseline append the three verified interval values as decimal strings in inline, no-progress and full order. Legacy baselines retain their original form. Check that settings are unchanged against approved history, or reconstruct each boundary before relying on a legacy replay. Uncertain history requires reconciliation even if arithmetic passes.

At a separately approved change, close any activity and satisfy due reviews and inline checks first. In the same checkpoint as the settings change, record one `intervals` event at the next sequence with the decision ID, evidence heading and verified old and new triples. For example, `MR1 ["M0",11,"intervals","DB-301","interval-change","5","3","10","4","3","8"]`. Earlier events retain their original thresholds. Preserve all counts. Apply new intervals on subsequent counted results, never retrospectively. Verify the decision and its effective boundary as well as the chain and current settings. A setting alone grants no permission.

### Interrupted review replacement

An unfinished review first returns RECONCILE. Resume the same unfinished reviewer when possible. If unavailable, the authorised writer must first verify the original worker, delegates and commands stopped, recover the saved state and outstanding review, and reconcile actual IDs, evidence, holds and consent. No replacement on uncertain execution, during a stop or in a read-only session. Preserve the original start, reasons, module and cutoff. Only reserve a fresh non-author for that same review after confirming all ordinary authority and recovery conditions.

Record one `replace` event in that module with a unique new launch ID, new local evidence heading, the interrupted launch ID and literal `stopped`. For example, `MR1 ["M0",5,"replace","run2/L01","confirmed-stop","run1/L02","stopped"]` after example start 4 and **instead of** its result. Record the verified stop and both worker identities in the usual evidence as they become known. Reconcile the derived display, then require REVIEW with `recovery_only` matching the reserved ID and `cutoff` matching the sequence before the original start. Do not write another start. Confirm the reservation has never been dispatched before launching. A previously launched reservation can only resume its own unfinished invocation or require a newly reconciled replacement. No blind replay.

The replacement records its independent result with its own ID, a fresh evidence heading and the original cutoff. Only that completed review accounts for the interrupted chain. Include closed IDs in later known-result checks. Until then supply earlier completed IDs and reconcile all interrupted and reserved identities separately. No delivery, extra credit, permission or counter reset follows from a reservation. A malformed, mismatched or stale state blocks dispatch.

## Checkpoints and routing

Run at resumption, after activity closeout, at run end and before dispatch. Reuse a result only for identical inputs. For normal Auto Build delivery, the worker owns closeout including the result and derived display. Parent checks the compact result and identity against launch evidence before progression. No concurrent edits. Read-only reports flag gaps only.

- **RECONCILE (20)** blocks new dispatch. Inspect missing, unsafe, inconsistent or incomplete records. Recover from evidence. Never assume zero. For stale display only, compare the reported position to the previous snapshot and known launches, especially if counts fell. Once explained, update STATUS at the authorised checkpoint and rerun. Never blindly lower the position. Preserve held work and pending human decisions. An unfinished entry permits reconciliation and safe completion of that same activity only. A stopped review may be reconciled using the specific replacement or owner-exception records above. Never dispatch under RECONCILE.
- **ALLOW (0)** removes only this check. If inline is true, at this existing closeout name the latest evidenced advance and next useful result, verify one claim against its evidence and challenge outstanding protections. In Auto Build the parent checks the cited claim in the worker's closeout handoff before accepting it. Correct unsupported credit with recorded rationale, recompute and honour any stronger trigger. Record one acknowledgement such as `MR1 ["M0",11,"inline","check-5","inline-check"]` then refresh. No extra reviewer, reset or standalone report.
- **REVIEW (10)** requires the applicable review route above. A named recovery or explicit exception reserves only the stated invocation. Otherwise route to milestone-review. Full review takes precedence over inline. Require it at the full interval, the consecutive counted non-advance limit, two consecutive counted replans for the same outcome without an executable step, or a fresh signal. No ordinary delivery until completed. Only the verified, named exception can intervene. At startup, a new owner request or uncovered exit condition may require review before a signal can be written. Route accordingly and record the signal at the first authorised writer boundary. A genuine stop or higher gate always takes precedence.
- Keep one literal display line in STATUS, e.g. `MR-POS M0 5 1 0 0 1` for the example. Values are milestone, last event, counted total since baseline, since full review, consecutive non-advances and full reviews. Link the last review, state any due action and one next step. HANDOVER preserves due work and blocked return checks. Exclusions and chat/run changes never reset counts. A counted advance clears only the streak. A run end alone does not trigger review. Before a later run preserve consent, delivery and hold conditions.

Keep the three positive PROJECT_RULES settings together. Full interval must be a multiple of the inline interval. Defaults are 5 for inline, 3 for consecutive non-advances and 10 for full review. Normal settings authority applies. After two full reviews use ordinary closeout once to report whether either changed direction, prevented specific unnecessary work or caught unsupported credit. Use existing attributable telemetry only, otherwise count calls and say token cost unknown. If neither helped, recommend reconsidering cadence. Never trigger a review of the reviews.
