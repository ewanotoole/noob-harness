## 3. Single Approval Interface

Present approval questions under [question presentation](17-communication.md#question-presentation):
use the native interface when permitted, with a silent fallback to the normal response. This changes
presentation only; the brief, explicit consent and recording requirements below still apply.

For every approval checkpoint, create or update DECISION_BRIEF.md at the repository root using templates/DECISION_BRIEF.md. An approval checkpoint is an action on the "Approval always required" list in section 10, or an action or decision for which another harness section, skill, or approved project plan explicitly requires a Decision Brief.

If the owner's desired outcome is unclear, ask a focused clarification question first. Missing product intent alone does not require a brief; if the clarified action is approval-gated, obtain a brief before acting.

Investigate technical uncertainty within existing scope and permissions; do not ask the owner to solve engineering questions. Section 13's bounded debugging limits still apply.

### Before creating a brief

Use this test for every proposed checkpoint, across all projects and entry skills:

1. Identify the exact section 10 trigger or other explicit checkpoint and the proposed action.
2. Read the complete existing approval unit, including its annexes, exclusions, conditions and
   later amendments. State what new authority is needed and why existing authority does not cover it.
3. If the action is covered, proceed within that authority and record the reference in the existing
   plan or STATE. If no trigger/checkpoint applies, make the scoped engineering choice and report it;
   do not create a brief. Missing product intent uses an ordinary clarification question.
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

### Platform confirmation and existing authority

Before an approved external action, present the concrete payload, destination, exclusions and existing
authority clearly to the tool's approval mechanism. A platform rejection is an access/approval blocker,
not a new product choice. Record the rejection and explain any required confirmation; use the existing
brief types and permission-request mode if a brief is required. Do not promise that harness rules can
remove platform confirmations, bypass a rejection, or retry through another route to avoid it.

### What a brief contains

1. Decision required.
2. Why it is needed now.
3. Recommended option and rationale.
4. Viable alternatives and practical trade-offs for a choice; for a permission request, the consequence of declining and why no competing approach is proposed when relevant.
5. Costs and ongoing responsibilities, with assumptions.
6. Risks and reversibility, including **"If this recommendation turns out to be wrong"**.
7. **"How you'll know it worked"**, in observable terms.
8. What approval will authorise, and what it does not.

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
