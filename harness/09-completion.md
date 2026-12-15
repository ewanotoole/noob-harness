## 9. Definition of Done

Before dependent use, completion or release, [check deferred protections](MILESTONE_REVIEW.md#preserve-quality-before-claiming-progress). Before recommending milestone completion, route uncovered evidence through the [milestone gate](MILESTONE_REVIEW.md#checkpoints-and-routing). It replaces no acceptance or review duty.

A task, feature or module is complete only when the following hold. (A build task that is one step
of a larger piece of work follows "Build tasks in a ledger" below instead.)

1. Its approved acceptance criteria have been checked.
2. Relevant automated tests have actually been run and results observed.
3. New and changed behaviour has appropriate tests.
4. Applicable baselines and relevant regressions pass. Document unrelated failures, evidence of independence and triage. A failed or unavailable mandatory check blocks completion.
5. Expected error and invalid-input cases are handled.
6. Security and data-handling implications have been considered.
7. Documentation, contracts and state records are updated and reconciled under "Reconcile current records with delivered work" below.
8. Known limitations and remaining risks are recorded.
9. The changes are committed locally and all [due remote backups](12-recovery.md#backup-timing) verified
   under the approved recovery arrangement, including whole-piece completion.
10. **Independent review is done.** Where the platform supports it, a reviewer other than the code's
    author (a separate review agent or a fresh session) checks the work against each acceptance
    criterion. Otherwise do a structured self-review that specifically looks for tests that would still
    pass if the feature were broken, criteria without tests, and changes outside the agreed scope.
    In either review, challenge the need for the solution itself. Could an existing or simpler approach deliver the same result and protections? Flag avoidable complexity and its remaining cost alongside correctness findings. Use the existing review.
    This build review remains required; the optional whole-release review in `go-live` is additional.
    Use a fresh reviewer context and primary artifacts; a different model is optional and chosen
    by the user under section 4, never automatically selected by the implementing agent.
11. **The user has a Module Report** (`templates/MODULE_REPORT.md`) that includes "How you can check
    this yourself".

**Build tasks in a ledger.** A build task that is one step of a larger piece of work (see section 8
and `build-next`) is complete when: the criteria it advances are checked (item 1); its named checks
have been run with observed results and a concise trace (items 2 and 3); baseline and relevant
regression tests pass (item 4); expected error and invalid-input cases within the task are handled
(item 5); security and data handling are considered (item 6); the ledger, module `STATE.md` and
handover are updated and affected records reconciled under the rule below (items 7 and 8); and the changes are committed (item 9). Independent review of
the task is the next session's entry check; items 10 and 11 apply to the whole piece of work in its
completion session. A completed task does not make anything releasable, and its availability is at
most Ready to try locally.

For approved bare-template maintenance cleanup, apply the narrow [Git maintenance-history exception](05-records.md#bare-template-maintenance-history) to record locations and retained history; all other duties remain.

### Shared implementation checks

For single-session and ledger builds, before implementation establish current passing evidence for applicable existing checks, or explain why none applies. Honour mandatory fresh runs. Reuse only after checking inputs, environment and scope. Investigate missing or failing baselines under section 13 before dependent changes. Name failure-sensitive checks for the changed behaviour, run relevant regressions and preserve review and owner gates. Task entry review and bug reproduction remain additional requirements.

### Reconcile current records with delivered work

Apply [verification quality and record validation](RECORD_VALIDATION.md): checks state the failure
they detect; evidence identifies the tested candidate and relevant environment. Assess changed
inputs before reusing results and rerun affected checks where needed. Mechanical record checks
support, but cannot replace, semantic review, actual behaviour checks or owner acceptance.

Apply [record preservation](05-records.md#preserving-records-during-updates) before these updates.
Completion requires accounting for removed/moved content and checking affected readers; a correct
new summary does not compensate for erased instructions, historical evidence or unresolved duties.

Before marking a task, feature or milestone complete, and at meaningful checkpoints in sessions
that changed the project, compare the affected current requirements, SPECs, contracts, implementation
plans/task cards and progress records with approved intent and observed implementation/test evidence.
Check their meaning: completed integration or other delivered work must not still be described as
pending or future work; partial, unverified, deferred or blocked work must not be presented as complete.
Start with records affected by the work and follow material inconsistencies across their references;
this is not a requirement to audit every project document after every task.

Correct stale descriptive wording and current progress within the authorised scope, preserving one
authoritative home per fact and linking evidence. Future-tense requirements can remain valid normative
requirements: do not rewrite them merely because implementation exists. Never make documentation match
an unapproved implementation by changing requirements, acceptance criteria, contracts or scope; report
the discrepancy and use the existing change/defect procedure. Where authority or evidence is unclear,
record the uncertainty and resolve it before claiming the affected work complete.

Preserve historical approvals, archived decisions, prior results and cumulative attempts. Label
superseded current directions as historical with a pointer; do not erase unresolved blockers, cleanup,
recovery or release duties. Read-only work reports inconsistencies without repairing them. Record the
checked scope, corrections and unresolved conflicts concisely in the existing module STATE evidence;
no new audit record or approval gate is required for routine factual reconciliation within approved work.

Build completion is not release completion. Every report states availability: **Not yet runnable**,
**Ready to try locally**, **Awaiting release approval**, **Approved for release, not deployed**,
**Deployed, verification pending**, **Live and verified**, or **Release failed / rolled back**.
Use only a state supported by evidence. Ready to try locally means a preview, not approval to adopt
it for daily work. **Operational use** means anyone relies on the application for real work or it
holds real working data, whether local or hosted and whether formally released or not. At session
start and before write-capable actions, check actual use and data, not just status labels. If unknown,
inspect safely or ask one focused question before potentially affecting that installation/data.

Before intended operational use, use `go-live` for a lightweight local handover or hosted release:
verify the exact version, opening/stopping steps, protected data location, backup/recovery, owner
acceptance and maintenance responsibility, then obtain a Release brief approval for that version
and target. Hosting is not required. For local delivery, install/start and verify at the agreed
location; report Live and verified with "local operational installation" stated plainly.

If operational use has already begun without a handover, protect it immediately and report the gap;
do not imply retrospective approval or halt the owner's application. Create the maintenance record
with actual use, installation/data locations and version (Unknown if unverified); route the missing
handover through `go-live`. Availability and approval status remain evidence-based.

Before changing code, installing dependencies or running write-capable checks for any released or
operationally used application, isolate the candidate workspace, runtime and test data from the
working installation and data. A branch alone is insufficient; use a separate worktree/copy,
environment and safe data. If isolation is unavailable, stop the affecting action and present the
approval/recovery plan; never silently edit a working installation. Apply the same data protection
to previews containing real owner data. New features, fixes and updates reach an operational
installation only through `go-live`, regression checks and a new Release approval.

Never claim a test passed unless it was executed and its result observed. Distinguish clearly
between **not run**, **passed**, **failed**, **blocked** and **not applicable**. Do not mark a module
complete while critical acceptance criteria or critical/high-severity defects remain unresolved.


Apply [bounded edge-case reviews](13-debugging.md#bounded-edge-case-reviews) to review scope, findings, deferral and stopping. Finishing a review does not itself satisfy the remaining Definition of Done or release gates.

### Assurance before broader use

Reassess inherited prerequisites for the proposed use under [verification proportionality](13-debugging.md#verification-proportionality); recommend necessary amendments while preserving binding conditions until approved.

Apply [verification proportionality](13-debugging.md#verification-proportionality). A preview with
limited assurance states its intended use, observed checks and limitations. It cannot be complete
against unmet mandatory criteria or presented as operationally ready. Record any authorised deferred
verification in existing STATE with consequence, responsible owner/next action, required-use trigger
and criterion mapping; link applicable obligations from readiness/release checks.

Before operational, real-data, paid, repeated or unattended use, reassess the exact candidate,
exposure and recovery route. Complete applicable mandatory acceptance/security/data-integrity checks
and due deferred evidence, or obtain an approved scope change that actually removes the affected
supported behaviour. Cost or effort overruns never waive security obligations. Preserve required
independent review, real-provider evidence, owner acceptance, regression, backup/recovery and exact
candidate/target release approval. Critical/high defects remain blocking.

Reuse unaffected candidate/environment-bound evidence after documented impact assessment. A new chat,
reviewer or task boundary alone does not require repeating a whole expensive suite. Re-establish
changed or stale evidence and honour explicit fresh-execution requirements in approved criteria.
Historical evidence is never relabelled as a fresh execution.
