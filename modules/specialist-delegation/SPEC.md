# Bounded specialist delegation — proposed specification

**Approved Option A** under [DB-044](../../docs/decisions/DB-044-bounded-specialists.md).
Candidate implementation/trial is authorised; normal adoption waits for the stated evidence/review.
No product or run authority is added. The proposal headings below retain the reviewed contract.

## Request and existing authority

Owner request, verbatim, 4 December 2026 (no redactions):
> I'm pretty sure I've seen a subagent spawn a subagent, e.g. for reviewing entry check, is that evidence enough that this would work? I like the idea though. Lets go ahead with a decision brief

Existing [DB-036](../../docs/decisions/DB-036-subagent-auto-build.md) allows independent review
delegates with inherited settings and one sequential progression worker. The current bolt-on
forbids nested implementation/progression, not its expressly permitted reviewer. The observation
is case-specific evidence of nested reviewer creation, not proof of universal capacity, context
isolation, stop/recovery reliability or efficiency. No GSD permissions/runtime are imported.

## Proposed roles and ownership

| Role | Contribution | Limits |
|---|---|---|
| Investigator | Inspect relevant code/contracts, answer one technical question, identify hypotheses and evidence | Read-only local inspection; no fixes, installs, runtime starts, private inputs, network or project-test execution by default |
| Verifier | Examine plan/test sensitivity, criterion coverage, implementation evidence or record consistency | Read-only findings; no test/criteria rewrites, new approvals or completion declarations |

Diagnosis is an Investigator mode, not a new retry channel. Record reconciliation is a Verifier
mode, not another writer. Existing independent review may use the Verifier definition only when
the delegate did not author the implementation. A specialist whose recommendations materially
shaped it is not its independent final reviewer. Optional specialists supplement required checks;
their inspection never replaces executed behavioural tests.

The worker owns implementation, task scope, contracts, shared-record edits, test execution,
evidence integration and the normal activity return. The Auto Build parent retains progression
and covered backup ownership. No new owner-facing lifecycle skills or second task database.
Internal role definitions belong under the existing build workflow.

## Proposed dispatch contract

1. Delegate a precise question only when useful. Supply role, task/criterion IDs, authoritative
   record pointers, read boundary, exclusions, holds, relevant attempt history, expected evidence
   and stop condition. No private values, log dumps or transcript substitute for project authority.
2. One optional specialist active per worker at a time; sequence required review and reserve its
   capacity first. No specialist descendants, implementation, progression dispatch, external messages
   or sidebar chats. Do not assume completed agents free slots.
3. Inherit settings without overrides. A bounded prompt is not proof of a fresh context. Use actual
   supported host behaviour; disclose unestablished inheritance/context isolation. Missing settings
   or control support prevents optional dispatch, never silently substitutes a model.
4. Retain identity, question and result pointers in existing task STATE evidence. Clarifications
   may follow up the same unfinished question; uncertain acknowledgement requires reconciliation
   before another launch. No endless recycling of a completed investigation into unrelated work.
5. Return a direct answer, source locations/evidence, uncertainties, blockers and recommended next
   step. This short specialist result does not replace the activity report/routing card. The worker
   verifies relevance and source freshness; disagreements require evidence, not majority voting.
6. Keep lasting facts once in their owning record. No routine progress stream; prompt necessary
   questions/hazards/holds through existing controls and the single approval interface. Higher-priority
   host instructions remain binding. Specialists cannot grant or reinterpret permission.
7. Stops/holds propagate through supported controls to every descendant. Message delivery alone is
   not confirmed cancellation. Reconcile execution before replacement; preserve attempts and duties.
8. Optional unavailability or an unhelpful result returns work to the worker within existing scope.
   Required review gates still apply. No task-size bypass, speculative extra corrections, reset of
   debugging allowances or unnecessary owner questions about ordinary engineering choices.

These remain instruction-level controls, not an enforced security sandbox. Host tool restrictions
and operational/data isolation still apply. Broader tools/data/actions require their own existing
authority; this amendment does not grant them to a specialist.

## Bounded validation after approval

Stage candidate rules separately. Create synthetic local fixture documents in isolated scratch
space: intended behaviour, deliberately inconsistent plan and unsupported completion claim with
source references. Parent writes fixtures; specialists inspect only. No application runtime,
real data, accounts, provider/network access, product tests, deletion or upload.

**One trial, at most three new trial agents total:** one demonstration worker, one Investigator
and one independent Verifier. The existing session is the trial parent. One specialist active
at a time; no specialist grandchildren. Check real capacity before starting, reserving required
review capacity. Do not create agents simply to exhaust slots. Existing independent amendment
review remains required outside this trial allocation.

This models parent → worker → specialist without starting Auto Build or inheriting another run's
consent. Investigator identifies the plan gap. Verifier assesses the unchanged fixture independently,
without seeing the Investigator's answer first. Worker verifies/integrates both results. Hash fixture
files before/after; no specialist writes permitted. This is not an adversarial filesystem test.

Observe a bounded cooperative pause/stop at a known message boundary with supported controls;
distinguish acknowledgement from confirmed stopped execution. Do not launch a long-running command
or manufacture an owner approval question. Check unavailable capacity, uncertain launch, exhausted
attempt history, new-service suggestions, unanswered questions and conflicting findings with
protocol scenarios; label simulation versus live observation. Missing critical control evidence
blocks normal adoption. One trial attempt; failure leads to a bounded proposal, not automatic retries.

Record elapsed time, available usage figures (Unknown when unavailable), usefulness and coordination
overhead. No invented token savings or speedup claim from a single demonstration. Comparing efficiency
would require a separately planned matched evaluation. Do not shorten the worker's mandatory reading
or claim reduced context unless actual measurements support that conclusion.

## Proposed acceptance criteria

- SD1: Two internal read-only roles, one accountable writer and no extra lifecycle skill.
- SD2: Bounded nested dispatch observed with actual identities, supported settings/context evidence
  and useful source-backed findings; unsupported controls are explicitly recorded.
- SD3: Independent verification and unchanged fixtures demonstrated; no relabelled self-review.
- SD4: Stop handling observed; capacity, uncertain launch, no-answer, authority and exhausted-attempt
  scenarios retain safe outcomes. Missing critical evidence prevents adoption.
- SD5: Existing scope, service/spending, model, retry, task-size, M0/M1, isolation, release, privacy
  and backup controls remain; no automatic run activation or resumption.
- SD6: Non-author review of candidate rules and trial evidence before normal adoption. If blocked,
  preserve existing reviewer-only behaviour without claiming the trial passed.
- SD7: MealMind selective merge preserves adaptations/product history; freshly check source hashes
  and safe boundary. No installation while affected work is active.

## Intended change surface after approval

AGENTS section4 pointer if needed; operating-model/completion guidance; Auto Build bolt-on/skill
delegation boundaries; build-next entry/planning/work/completion references; internal role definitions;
setup/owner guidance and version/evidence records. No application source, database, architecture,
dependency, credentials, product plan or runtime changes. Preserve reviewer settings and quiet reporting.

Implement/test in the bare harness first. MealMind receives only a compatible selective merge after
checks/review and a safe ended boundary. An active-run interruption needs explicit owner authority;
prior task-specific pause consent is not reused. No automatic resume or new run follows installation.

## Owner check and recovery

Report the delegated question, evidence-backed answer, worker's disposition, controls actually
observed, usage limits and uncertainty. Owner receives the normal activity summary and necessary
interventions. Preserve originals, Git checkpoints and each project's approved recovery arrangements.
This proposal grants no external-upload permission. If unhelpful, stop optional use; any rollback
is reviewed and preserves implementation, evidence, approvals and cumulative debugging history.
