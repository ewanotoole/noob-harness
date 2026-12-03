# Routine backup confirmations — proposed amendment

Status: Approved under DB-030; installation and verification are tracked in STATE.md.
Originating skill: change-feature; build-next single-session handoff is in IMPLEMENTATION_PLAN.md.

## Outcome and scope
Separate an already-authorised routine backup's platform consent from a new project decision.
Apply only to routine backups whose complete existing approval covers the destination, refs,
outgoing content/history, privacy conditions and purpose. The rule is generic; permissions are not.
Reduce duplicate briefs, not platform enforcement. No promise of zero prompts.

## Exact proposed policy edits

### AGENTS.md section 3 — append to the first paragraph

```markdown
> A platform-only confirmation for an already-approved routine backup uses the narrow procedure in
> [Platform confirmation and existing authority](harness/03-approvals.md#platform-confirmation-and-existing-authority)
> without a new Decision Brief. This does not establish missing project permission or waive any other checkpoint.
```

### AGENTS.md section 10 item 12 — append to the existing item

> Where complete project permission is established and only platform confirmation of a covered routine
> backup remains, use section 3's platform-confirmation procedure instead of creating a duplicate brief.
> Uncertain project permission, changed scope and any other unmet approval checkpoint still require a brief.

### harness/03-approvals.md — append to the approval-checkpoint definition

> The narrowly defined platform-only confirmation for a covered routine backup below is not a new
> project approval checkpoint and does not create or archive a Decision Brief.

### harness/03-approvals.md — replace Platform confirmation and existing authority

> Before an approved external action, present the concrete payload, destination, exclusions and existing
> authority clearly to the tool's approval mechanism. A platform rejection is an access/approval blocker,
> not a new product choice. Do not promise that harness rules can remove platform confirmations,
> bypass a rejection, or retry through another route to avoid it.
>
> For a routine backup only, use a short platform confirmation without a new Decision Brief when all
> of the following hold:
>
> 1. Complete current approval evidence explicitly covers recurring backups to this destination,
>    the intended refs and outgoing data/history, with every limit, exclusion and condition satisfied.
> 2. The proposed backup introduces no new destination, audience, data category, purpose, cost,
>    history disclosure, destructive operation, deployment or other uncovered approval trigger.
> 3. No separate project checkpoint remains unmet. If permission is ambiguous or incomplete,
>    use the ordinary brief procedure; an agent's assertion of coverage is not additional authority.
> 4. The platform requires confirmation for this concrete action. Do not proactively ask solely
>    because a prior upload was rejected, the chat changed or the covered files changed.
>
> Explain the platform's stated reason and ask one concise question through the permitted native
> question interface. Name the reviewed checkpoint/content, exact destination and refs, exclusions,
> existing approval and the consequence of declining. Obtain explicit consent before any dependent retry;
> silence, a preselected option or earlier acceptance of other uploads is not consent. Follow the
> platform's required approval route; an ordinary chat reply is not a guarantee of platform acceptance.
>
> Record the date, blocked action and rationale, existing authority, exact owner response with section 15
> redactions, bounded interpretation, and actual retry/recovery result in the existing task STATE
> (or existing maintenance evidence where applicable). Do not create a decision number, confirmation
> archive or separate recurring log, and do not replace an unrelated pending DECISION_BRIEF.
> This is an exception to brief recording/archiving for this confirmation only, not to explicit consent
> or evidence preservation. Keep confirmation scope tied to the reviewed payload; approval/archive
> and factual closeout additions must be covered explicitly, never silently added after confirmation.
>
> If the owner declines, the platform still denies, or required consent is unavailable, preserve local
> recovery and report the unprotected work. Do not infer upload success or attempt an indirect retry.
> A repeated denial is not a reason to relax settings automatically. Any later configuration proposal
> requires its own assessment and applicable approval. Other external actions follow ordinary rules.

### harness/12-recovery.md — replace the recurring-backup paragraph

```markdown
> When an existing approval covers recurring backups, check the current snapshot against the approved
> destination, refs, data/history scope, privacy exclusions and conditions. If it fits, submit the upload
> under that approval and follow the project's recovery-verification procedure. Changed files or a new
> checkpoint alone do not require another Decision Brief. A previous platform rejection applies to the
> transfer it blocked; it does not establish a permanent requirement to ask before every future backup.
> If the platform requires confirmation for this covered backup, use the narrow short-confirmation and
> evidence procedure in [section 3](03-approvals.md#platform-confirmation-and-existing-authority).
> If permission is missing or scope falls outside approval, obtain the ordinary Decision Brief first.
```

### templates/DECISION_BRIEF.md — add after brief necessity guidance

> A platform-only confirmation of an already-approved routine backup uses section 3's narrow
> confirmation procedure and existing task evidence, not this template. Missing permission or another
> unmet approval checkpoint still uses the ordinary brief procedure.

## Installation and compatibility
Prepare separate candidates from each copy's current bytes after approval; never replace MealMind's
entire policy files with the newer bare harness. Change only the named passages and necessary version
notes/factual evidence. Preserve originals, uncommitted work, unrelated amendments and archived decisions.
Before installation recheck both working trees and governing context for concurrent changes.

MealMind's BACKUP_VERIFICATION shared-main step 4 already preserves platform confirmation. Add a
pointer there to the short-confirmation procedure, leaving its private owner-only checks, main-only
fast-forward workflow, exact-byte recovery and original-history exclusions unchanged. Keep its DB-087
authority and later records; no retroactive edits to DB-089/091/092. Allocate any installation record
from MealMind's then-current decision lineage; link or preserve the cross-project approval locally.
The bare template must contain no MealMind destination or project-specific permission.

## Acceptance and review scenarios

| Scenario | Required outcome |
|---|---|
| Approved routine backup; platform permits it | Proceed and verify recovery; no question or brief |
| Same covered backup; platform explicitly demands consent | One concise question; exact reply/result in task evidence; no new brief |
| New covered files, commit, session or prior historical rejection | Not itself grounds for a new question or brief |
| New destination/ref outside scope, private history, sensitive data or changed access | Stop and use ordinary approval process |
| Unknown, incomplete, expired or candidate-only earlier authority | No inference of recurring permission; ordinary brief if gap remains |
| Deployment, force push, spending or separate checkpoint | Existing gates remain; no exception |
| Silence, refusal or renewed platform denial | No dependent transfer or workaround; disclose recovery gap |
| Unrelated pending brief | Preserve it; confirmation evidence stays in task STATE |
| Payload changes after consent | Reassess against exact consent; no silent enlargement |
| New project created from template | No inherited destination, account or transfer permission |

After approval, compare diffs and all approval/recovery readers for conflicts, verify links and each
scenario in both candidate copies, and perform required build review before installation. Preserve
version/recovery evidence. No executable application tests are needed for prose-only changes.
Distinguish static policy verification from observed upload behaviour. Validate the latter only during
the next separately authorised real backup; record whether a prompt/brief occurred and actual recovery.

## Reviewer investigation boundary
The current session uses auto_review. Actual effective MealMind reviewer settings and original review
transcripts have not been inspected; project records describe the denials. A later read-only assessment
may inspect relevant settings and rejection evidence without reading credentials or unrelated chats.
No permission-profile, network-rule, command-rule or reviewer-policy edits are bundled here.
Official documentation checked 2 December 2026: https://learn.chatgpt.com/docs/sandboxing/auto-review
It describes compact reviewer context and binding denials; this proposal changes harness paperwork only.

Current navigation: [platform confirmation policy](../../harness/03-approvals.md#platform-confirmation-and-existing-authority). The literal examples above retain their destination-relative paths.
