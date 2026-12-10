from pathlib import Path
import hashlib, json
ROOT=Path(__file__).resolve().parents[2]
targets=[ROOT, ROOT.parent/'MealMind']
policy='''
### Bounded edge-case reviews

Before a review, identify the candidate, approved criteria, supported conditions, relevant
invariants (properties that must remain true), review boundaries and required checks. Discovery
and triage precede remediation; a review finding grants no permission to change scope.

For each material finding, give its source location, affected supported behaviour or invariant,
reproduction/failing test or concrete diagnostic/static evidence, and credible consequence.
Distinguish confirmed defects from hypotheses. A failure need not already have occurred in use:
a demonstrable unsafe path or invariant violation is evidence. Unsupported possibilities are
questions for bounded investigation, not automatic defects or reasons to add safeguards.

Use the existing severity scale, recording likelihood/exposure, operational impact and uncertainty
alongside severity. Do not invent numerical probabilities. Rare credible security, privacy or
data-integrity failures must not be dismissed for rarity or lack of a production incident.
Critical/high defects and unmet mandatory criteria/checks remain blocking. Record non-blocking
findings during authorised write-capable work in the existing module STATE defects table with rationale, owner/next action and a
revisit condition or planned task; no separate backlog system is required. Read-only reviews report findings and suggested disposition without editing records. Deferral cannot waive
approved criteria, compatibility, security, privacy or data-integrity obligations. Fix authorised
blocking defects within scope; other changes follow existing task/change authority.

Stop the review when its defined coverage is complete, required checks pass and no blocking
findings remain; zero findings is a valid outcome. If coverage/checks are unavailable, report an
incomplete or blocked review with the gap, never a pass. Verify corrections and affected regressions
without restarting an unrestricted audit. Reopen completed coverage only for a changed candidate,
changed approved scope or material new evidence, stating what was invalidated. A new reviewer,
chat or another imagined scenario alone is not grounds for another pass. There is no finding-count
ceiling: report every material finding within scope, including a sixth serious defect. Unresolved
work without new useful evidence stops at a specific blocker; existing correction/escalation
allowances never reset. Required independent reviews and release/owner gates remain in force.

Prefer established shared validation and failure/recovery mechanisms for families of failures
where justified; avoid bespoke speculative handlers and unnecessary abstraction. Select tests
proportionately: representative valid/invalid classes, boundary values and transitions, and
regressions for confirmed defects. For stateful behaviour, describe relevant valid states,
permitted transitions and invariants. State machines and property-based testing are optional
techniques when their risk/complexity benefit justifies them, not mandatory infrastructure.
Do not expand approved scope or add verification infrastructure without applicable authority.
'''
for root, number in zip(targets,[46,111]):
    stage=ROOT/'modules/edge-case-reviews/candidates'/root.name
    stage.mkdir(parents=True,exist_ok=True)
    changes={}
    def append(rel,addition):
        old=(root/rel).read_bytes()
        changes[rel]={'before':hashlib.sha256(old).hexdigest()}
        p=stage/rel;p.parent.mkdir(parents=True,exist_ok=True)
        p.write_bytes(old+b'\n'+addition.encode())
    append('harness/13-debugging.md',policy)
    append('AGENTS.md','\nApply [bounded edge-case reviews](harness/13-debugging.md#bounded-edge-case-reviews) when discovering, triaging or reviewing potential failures.\n')
    append('TESTING_STRATEGY.md','\n## Proportionate edge-case coverage\n\nApply [bounded edge-case reviews](harness/13-debugging.md#bounded-edge-case-reviews). Existing named checks and approved acceptance criteria remain mandatory; this guidance does not waive project-specific test matrices.\n')
    append('harness/09-completion.md','\nApply [bounded edge-case reviews](13-debugging.md#bounded-edge-case-reviews) to review scope, findings, deferral and stopping. Finishing a review does not itself satisfy the remaining Definition of Done or release gates.\n')
    append('harness/CHANGELOG.md',f'\n## 1.39 — Bounded edge-case reviews — 10 December 2026\n\nDB-{number:03}: evidence-based findings, risk triage, explicit review stopping/reopening and existing-record deferral; proportionate shared handling/testing. Selective amendment; existing safeguards and project adaptations retained.\n')
    (stage/'manifest.json').write_text(json.dumps(changes,indent=2))
print('Prepared isolated candidates for both installations; five existing files each, append-only.')
