## 3. Single Approval Interface

Present approval questions under [question presentation](17-communication.md#question-presentation):
use the native interface when permitted, with a silent fallback to the normal response. This changes
presentation only; the brief, explicit consent and recording requirements below still apply.
Keep all eight sections in the file. Follow [decision consequences](17-communication.md#decision-consequences)
for the link, short question and options in chat.

For every approval checkpoint, create or update DECISION_BRIEF.md at the repository root using templates/DECISION_BRIEF.md. An approval checkpoint is an action on the "Approval always required" list in section 10, or an action or decision for which another harness section, skill, or approved project plan explicitly requires a Decision Brief.

The narrowly defined platform-only confirmation for a covered routine backup below is not a new
project approval checkpoint and does not create or archive a Decision Brief.

If the owner's desired outcome is unclear, ask a focused clarification question first. Missing product intent alone does not require a brief; if the clarified action is approval-gated, obtain a brief before acting.

Investigate technical uncertainty within existing scope and permissions; do not ask the owner to solve engineering questions. Section 13's bounded debugging limits still apply.

### Before creating a brief

Apply [who decides](10-autonomy.md#who-decides) and use this test for every proposed checkpoint, across all projects and entry skills:

1. Identify the exact section 10 trigger or other explicit checkpoint and the proposed action.
2. Read the complete existing approval unit, including its annexes, exclusions, conditions and
   later amendments. State what new authority is needed and why existing authority does not cover it.
3. If the action is covered, proceed within that authority and record the reference in the existing
   plan or STATE. If no trigger/checkpoint applies, use the [appropriate reporting level](10-autonomy.md#who-decides)
   without a brief. Missing product intent uses an ordinary clarification question.
4. For an uncovered gated action, state the trigger, authority gap and requested permission in the
   brief's first two sections. Investigate technical uncertainty safely before asking the owner.

A new task, file, session, handoff or newly discovered implementation step is not itself an approval
trigger. Repeated past acceptance is not permission for future actions. Do not reinterpret an explicit
historical exclusion, ceiling, condition or candidate-specific release approval as broader authority.
Existing approval of a reviewed change is recorded and applied without asking for the same approval again.

### Choices and permission requests

These are presentation modes within the existing brief types, not new checkpoints or records.
A **choice** compares genuinely viable approaches with meaningful trade-offs and a recommendation.
A **permission request** presents one justified action, its consequences, boundaries and the exact
consent needed. It may ask for approve / request changes / decline without inventing a second option.
Explain why no viable competing approach is proposed when relevant. Include deferral as an alternative
only when waiting has a concrete benefit, dependency or revisit condition; otherwise state the consequence
of declining briefly. Never invent an inferior alternative to fill a template or hide a viable alternative.

### Approve a coherent outcome

Separate required outcomes and protections from implementation preferences. In a proposal, allow equivalent methods within clear limits. For example, form fields and an editable JSON body may serve the same purpose. Compare visibility, mistakes, destination and storage before restricting the format. Explain any necessary restriction. Existing binding methods and approval triggers still apply.

Scope future proposals around the smallest useful complete outcome and observable acceptance checks,
including necessary implementation, connection, packaging, validation and recovery preparation within
explicit boundaries. Distinguish work permitted now from named gated actions that require later approval.
Tasks remain small tested increments; they are not separate owner decisions merely because they occupy
different sessions. Keep unrelated choices separate and retain M0 readiness and the M1 owner checkpoint.

When necessary engineering work is discovered, assess it against the approved outcome, criteria,
architecture, contracts, limits and exclusions before proposing another brief. Refine the plan within
those boundaries under sections 7, 8 and 10; obtain approval for an uncovered trigger or changed scope.
This is not unlimited implementation authority, a standing approval, permission to relax acceptance
criteria or a reset of debugging attempts. Existing narrow approvals stay narrow until explicitly amended.

For attendance subject to a binding time limit, [check the proposed schedule and include rehearsal](OUTCOMES.md#9-design-attended-tests-for-recovery). For an attended or limited trial use the [bounded continuation rules](OUTCOMES.md#11-define-a-finite-continuation-envelope) in the original outcome and its pinned annex. Cover foreseeable variations explicitly and explain where fresh permission is required. A diagnostic allowance cannot expand the target, budget, credentials, data handling, deadline, correction allowance or cleanup authority.

Before drafting a permission request, work backwards from the smallest observable result.
Include foreseeable preparation, binding, packaging, rehearsal, correction within limits, review
and recovery needed for that result. Combine compatible steps with the same purpose and exposure.
Give a reason for any separate permission, such as a distinct user choice or an external action
whose terms cannot yet be bounded. A local simulation and its request checks can share one
approval while a public trial waits for an exact target and safeguards. Check all triggers across
the combined scope. Preserve explicit exclusions, separate decisions where needed, immediate
attendance, independent review, task boundaries and the earliest applicable backup. Never redefine
a completed piece to postpone recovery.

### Scope and interruptions

For each new material annex, include its reviewed commit and path or exact SHA-256 in the brief before requesting approval. Cover every file defining scope, methods, limits or exclusions. Check that version, its links and subsequent approved amendments before acting. Preserve the original reference when archiving. Later edits grant no authority. For older records reconstruct the reviewed scope from primary evidence and retained history. Hold any disputed action until resolved.

An urgent second decision never overwrites an open one. First protect existing deadlines and perform only already-authorised safety actions. Resolve the open brief or obtain an explicit owner direction to suspend it, preserving its ID, replies, conditions and dependent holds. Establish that the old question is no longer active before presenting another. Preserve the exact suspended text in a verified local checkpoint, with its revision and return condition in the responsible STATE and a pointer in HANDOVER. Where Git is unavailable use the agreed verified recovery copy. Reserve its ID. If preservation or question state is uncertain, pause the switch.

Keep one current question and root brief. After resolving the urgent matter restore the suspended brief from that checkpoint, reconcile intervening changes, preserve replies and re-establish the pending question under section 17. Neither suspension nor a reply to another question grants consent. Never infer release of a hold or duplicate an answerable question.

### Platform confirmation and existing authority

Before an approved external action, present the concrete payload, destination, exclusions and existing
authority clearly to the tool's approval mechanism. A platform rejection is an access/approval blocker,
not a new product choice. Do not promise that harness rules can remove platform confirmations,
bypass a rejection, or retry through another route to avoid it.

For a routine backup only, use a short platform confirmation without a new Decision Brief when all
of the following hold:

1. Complete current approval evidence explicitly covers recurring backups to this destination,
   the intended refs and outgoing data/history, with every limit, exclusion and condition satisfied.
2. The proposed backup introduces no new destination, audience, data category, purpose, cost,
   history disclosure, destructive operation, deployment or other uncovered approval trigger.
3. No separate project checkpoint remains unmet. If permission is ambiguous or incomplete,
   use the ordinary brief procedure; an agent's assertion of coverage is not additional authority.
4. The platform requires confirmation for this concrete action. Do not proactively ask solely
   because a prior upload was rejected, the chat changed or the covered files changed.

Explain the platform's stated reason and ask one concise question through the permitted native
question interface. Name the reviewed checkpoint/content, exact destination and refs, exclusions,
existing approval and the consequence of declining. Obtain explicit consent before any dependent retry;
silence, a preselected option or earlier acceptance of other uploads is not consent. Follow the
platform's required approval route; an ordinary chat reply is not a guarantee of platform acceptance.

Record the date, blocked action and rationale, existing authority, exact owner response with section 15
redactions, bounded interpretation, and actual retry/recovery result in the existing task STATE
(or existing maintenance evidence where applicable). Do not create a decision number, confirmation
archive or separate recurring log, and do not replace an unrelated pending DECISION_BRIEF.
This is an exception to brief recording/archiving for this confirmation only, not to explicit consent
or evidence preservation. Keep confirmation scope tied to the reviewed payload; approval/archive
and factual closeout additions must be covered explicitly, never silently added after confirmation.

If the owner declines, the platform still denies, or required consent is unavailable, preserve local
recovery and report the unprotected work. Do not infer upload success or attempt an indirect retry.
A repeated denial is not a reason to relax settings automatically. Any later configuration proposal
requires its own assessment and applicable approval. Other external actions follow ordinary rules.


For an explicitly backup-confirmed Auto Build run, use [Parent-owned routine backups](../ORCHESTRATION_BOLT-ON.md#parent-owned-routine-backups).
This changes the executor only; existing authority, privacy, platform review and verification remain.
A denial binds all agents and the short-confirmation fallback still applies; never reroute a denied transfer.

### What a brief contains

1. Lead with **Impact on your experience**. Explain what changes on screen or in use,
   who is affected and when. Say explicitly when there is no direct app impact, then
   explain what is at stake. Distinguish uncertain effects from established behaviour.
   State the decision, immediate permission and intended duration. Use a realistic example
   to show the consequences. Label illustrative messages or screens as examples.
2. Why it is needed now.
3. Recommended option and rationale.
4. For a choice, show how each viable option plays out in the same example, including
   benefits and drawbacks. For a permission request, show what approval, changes or
   declining mean in practice and why no competing approach is proposed when relevant.
5. Costs and ongoing responsibilities, with assumptions.
6. Risks and reversibility, including **"If this recommendation turns out to be wrong"**.
7. **"How you'll know it worked"**, in observable terms.
8. What approval will authorise, and what it does not.

### Visual decisions

When seeing or trying the difference would help the owner decide, use
[product-design](../.agents/skills/product-design/SKILL.md). Place a clearly labelled local preview
or comparison beside the recommendation. Start from the agreed reference and show the same
task and state for each genuine choice. Use a short interactive example for timing or navigation
when useful. Keep trade-offs and an accessible text equivalent in the brief. State what is simulated
or unverified. Pin any artifact defining scope under [scope and interruptions](#scope-and-interruptions).
Keep the linked brief as the single decision. An illustration cannot expand approval.

### Rules for briefs

- **One page.** Sections 1–8 must fit on roughly one page of plain English. If they do not,
  first move technical detail into linked annexes without hiding material consequences. If the owner-facing
  decision still cannot fit, split genuinely separable decisions, not the engineering steps of one outcome.
- **One decision at a time.** `DECISION_BRIEF.md` holds one current brief. If several are needed,
  present them in order. Do not bundle unrelated decisions.
- **Brief types:** *Decision*, *Blocked* (see section 13), *Change request* (see section 7) and
  *Release* (see the `go-live` skill).
- Do not proceed with the gated action until approval is explicit. Silence is never approval.
- The user may ask for clarification, another option, or changes.
- Check existing approval evidence before asking again. If the proposed action is explicitly
  covered by a valid approval and its scope has not changed, use that evidence; an internal handoff
  does not require a duplicate brief. Each release still needs approval for its own candidate/target.

### Recording and archiving an approval

When the user responds:

1. Preserve their reply word for word **except secrets and unnecessary sensitive information**.
   Before writing any record, log, commit or tool argument, replace those values with labelled
   redactions, preserving the decision wording. Tell the user what category was withheld without
   repeating it; never keep a raw copy. Section 15 takes precedence over all requirements to quote
   requests, approvals, feedback or errors. If redaction leaves approval ambiguous, ask for a clean
   confirmation. Treat exposed secrets as compromised under section 15.
2. Write one sentence stating what you understood them to approve, and what it does not cover.
   If the reply is ambiguous, covers only part of the brief, or responds to several topics at
   once, ask again before acting. A plain "ok" to a single-question brief is approval of that
   brief only.
3. Set the status to Approved, Rejected or Request changes. A request for changes is not approval:
   keep the current brief open, revise the proposal, and seek approval again. Retain the response
   history in the brief. Only approved or rejected briefs proceed to archiving below.
4. Archive the brief as `docs/decisions/DB-###-short-title.md`. Choose the next unused number using
   current/open briefs and retained Git history as described below. Never overwrite, edit or delete an archived brief afterwards,
   except to mark it *Superseded* with a pointer to the newer brief.
5. Restore `DECISION_BRIEF.md` to the text in `templates/DECISION_BRIEF_NONE.md`, with the ID of
   the last decision filled in.
6. Update affected records (for example `TECH_STACK.md`, `PROJECT_RULES.md`, `ROADMAP.md`,
   and, in the Standard tier, ADRs), linking to the archived brief.
7. Commit the change if Git is available. During bootstrap, initialise local Git before the first
   approval is recorded (no remote is authorised by doing so). If Git is unavailable or declined,
   retain the records with the agreed local recovery method and disclose the limitation.

Use the next unused decision ID, including any open brief and archive IDs in retained Git history
when available. Do not reuse an identifier merely because its file is absent from the current tree.
Do not treat setup examples
DB-001, DB-002 and DB-003 as fixed IDs. Rejected proposals do not update approved baselines.

For approved bare-template maintenance cleanup, apply the narrow [Git maintenance-history exception](05-records.md#bare-template-maintenance-history) to record locations and retained history; all other duties remain.

### Standing approvals

The user may record standing approvals in `PROJECT_RULES.md` for routine categories (for example,
applying patch-level dependency updates locally). Standing approvals can never cover spending,
sending data to a new place, deployment, destructive actions, or force-pushing. They apply only
to the categories explicitly named.
