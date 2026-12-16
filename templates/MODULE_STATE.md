# Module State — [Module name]

> The one home for this module's progress, test results and defects (`AGENTS.md` section 5).
> Other records only point here.
> In Lite, use concise applicable entries and omit empty optional sections. Never omit required
> criteria/test/review evidence or erase existing defects, approval links or debugging history.

Apply the [required document treatments](../harness/05-records.md#required-document-treatments);
adjust this link for the saved module path. Separate [run metadata](../ORCHESTRATION_BOLT-ON.md#launch-tracking-and-progress-guard) from completed results below the index.

## Current obligations index

Follow [sealed evidence rules](../harness/VOLUMES.md) for adopted modules. Preserve original anchors and keep active duties here.

Link [time-sensitive duties](../harness/16-sessions.md#time-sensitive-duties), outstanding quality protections, original return triggers and the last assessment. Keep [milestone events](../harness/MILESTONE_REVIEW.md#one-source-of-evidence) beside evidence below this index. Adjust saved links.

[Keep a short pointer-only index to still-applicable blockers, cumulative defect/recovery histories,
pending decisions, accepted review gates, resource/accounting or cleanup duties and dependencies.
Include cross-cutting issues even when outside the active task's feature. Put facts/evidence in their
existing authoritative sections or records; do not duplicate them here. Read applicable targets before
dependent actions. State None only after verification, and Unknown where unresolved.]

| Obligation / ID | Authoritative section or record | When needed |
|---|---|---|
| | | |

Maintain this index at meaningful checkpoints without removing historical evidence. [Refresh by duty](../harness/05-records.md#keep-the-reading-path-short) and keep supporting links below it. Existing STATE
files without an index remain supported: use current status/handover and inspect headings and relevant
history; expand to broader reading if necessary. Absence from an index never proves an issue is closed,
an attempt count is zero or an action is approved.

- **Module ID:**
- **Status:** Not started / In progress / Blocked / Complete
- **Last updated:**
- **Active task:** [Task ID and title from the plan's ledger, or None]
- **Branch:**
- **Implementation plan / handoff:** `IMPLEMENTATION_PLAN.md`
- **Latest owner report:** `REPORT.md`
- **Candidate availability:** [State under `AGENTS.md` section 9]
- **Live release evidence:** See `MAINTENANCE.md` if released; do not duplicate release history

## Progress against acceptance criteria

[Use existing evidence entries to link the stable parent and record what changed for it.
Carry earlier costs, owner interruptions and unsettled work across handoffs. Link the previous
assessment for repeated work. Keep the criterion results below distinct from activity counts.]

| Criterion ID | Status (Not started / In progress / Passed / Failed / Blocked / N/A) | Evidence |
|---|---|---|
| | | |

## Historical evidence and completed work

Group completed navigation by subject below current obligations. Keep the period and direct volume links here when using [linked module history](../harness/05-records.md#linked-module-history). Adjust for the saved location.

[Date each entry. Past observations and commands are evidence, not current instructions.
Point to the current plan for resumption; retain cumulative attempts and approval links.]

-

## Current implementation

[Concise description and relevant file paths.]

## Verification log

For checks supporting an acceptance criterion, build completion or release, give a short trace
from the observed result or point to an existing report. For a manual check, name who performed it
and what they saw. State when no safe trace is available and the resulting evidence gap. Keep the
entry concise and redact secrets and personal data; do not paste full logs by default.

| Date | Task | Command/check | Environment / candidate | Result | Evidence trace or gap | Notes |
|---|---|---|---|---|---|---|
| | | | | | | |

## Independent review

### Build review (required under the shared Definition of Done)

- **Reviewer:** [Separate review agent / fresh session / structured self-review]
- **Date:**
- **Findings and how each was resolved:**

### Task entry checks (ledger work)

> Each task session reviews the previous task before starting; the first reviews the plan. It is independent only if
> run in a fresh session that did not write the code; otherwise record structured self-review.

| Task checked | Date | Reviewer (fresh session / structured self-review) | Checks re-run and result | Findings and resolution |
|---|---|---|---|---|
| | | | | |

### Whole-release review (optional until accepted)

> Lead module is the home of this evidence; other modules and the Release brief link here.

- **Choice / checkpoint:** Not requested / Awaiting owner choice / Accepted, pending / Complete / Declined
- **Owner response, date and reason:** [Include explicit cancellation if an accepted review is later cancelled]
- **Release scope / exact candidate:** [Links and actual version/commit]
- **Reviewer and fresh-session/context evidence:** [Identity and separation from implementation; no self-review relabelled as independent]
- **Reviewer model/effort:** [Observable settings or Unknown]
- **Requirement and boundary coverage:** [Approved IDs, decisions and evidence inspected]
- **Checks actually rerun and results:** [Link verification log entries; distinguish inspected previous results]
- **Gaps / unavailable checks:**
- **Findings, severity and resolution:** [Link defects and any fix evidence; critical/high findings block release]
- **Coverage after candidate changes:** [Reviewer confirmation and repeated affected checks for the final candidate, or Pending]

## Debugging attempts and escalation

> Keep the history for each defect across chats, models, reasoning settings, handoffs and compaction.
> Unknown history must be reconstructed or disclosed; never restart its count at zero. Counts continue across
> tasks, sessions and reopened tasks; name the task in the evidence column.

| Defect ID | Cumulative attempt # | Date / session | Model/effort (or Unknown) | Materially different approach / hypothesis | Evidence and observed result | Change / recovery reference |
|---|---|---|---|---|---|---|
| | | | | | | |

[At material growth or a full review, compare progress, interruptions, repeated work and review value with earlier evidence. Link any change to the remaining steps. No per-action log.]

- **Cumulative failed corrections per defect:** [Counts or Unknown, with evidence]
- **Blocker classification:** [Diagnosis / access / environment / missing evidence / product decision]
- **Blocked brief:** [Reference or Not applicable]
- **Authorised diagnostic pass:** [Pass ID, owner response/brief, question, evidence, allowed actions, success/stop conditions, return point]
- **Diagnostic result:** [Actual new evidence and testable hypothesis, or No useful new evidence]
- **Single follow-on correction, if justified:** [Attempt reference within existing scope/approvals, tests and result; or Not authorised / Not justified]
- **After unsuccessful escalation:** [Stop; separately agreed next plan or specialist/environment/scope options]

Record diagnostic passes separately from correction attempts, retaining the cumulative correction
count. A different model or new chat does not grant another two-attempt allowance.

## Defects and known limitations

| ID | Severity | Description | Status / workaround |
|---|---|---|---|
| | | | |

## Dependencies and contract status

- Consumed contracts:
- Provided contracts:
- Compatibility verified:
- Outstanding dependency issues:

## Decisions and deviations

[Link archived decision briefs and ADRs. Record approved deviations from the specification.]

## Completion evidence

[Fill in only when complete: acceptance criteria results, test results, review outcome, commit
references, and a link to the Module Report.]
