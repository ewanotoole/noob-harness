# Project Rules

> Project-specific settings agreed with the user. These add to `AGENTS.md`; they can never weaken it.
> Changes to settings record an approved decision, citing its brief ID (for example DB-002).
> Operational backup evidence may be refreshed during authorised work without approving the same
> settings again. Preserve existing values; replace template placeholders during initialisation.

## Project size and documentation level

- **Tier:** [Lite / Standard] — approved in [DB-###]

## Spending limits

If these are not filled in, the limit is **zero**: nothing that costs money happens without approval.

- **One-off ceiling:** [amount and currency; default 0]
- **Monthly recurring ceiling:** [amount and currency; default 0]
- **Covers:** hosting, domains, external services, APIs, paid software, usage-based charges.
- Anything above these limits needs a decision brief.

## Backup

- **Remote repository:** [Not configured / provider and private repository name]
- **Owner account:** [Whose account holds it]
- **If the user declined a remote backup:** accepted risk recorded on [date] in [DB-###]
- **Application data backup (database/files):** [Approved approach, or Not applicable]
- **Last verified code backup:** [Successful push date and commit/evidence, or Not verified]
- **Data backup/restore evidence:** [Pointer to module STATE and maintenance log when created]
- **History model and approval:** [Aligned reviewed local/remote history for a new project / approved exception and its decision; preserve existing arrangements]
- **Approved refs and outgoing scope:** [Branches/tags, included history, privacy conditions and exclusions]
- **Acceptable loss window and cadence:** [Agreed tolerance; covered backups at substantial session closeout; recovery-test interval and responsible owner]
- **Backup procedure / exception upkeep:** [Procedure link; source-to-backup mapping if needed; migration trigger and pending decision, or Not applicable]

### Recovery coverage inventory

Record settings/coverage here; link detailed results rather than copying them. These placeholders
are not approvals or proof of recovery. Follow [coverage and recovery](harness/12-recovery.md#coverage-and-recovery-beyond-git).

| Category | Owner and approved destination/method | Retention / reproducibility | Evidence and exclusions / gap |
|---|---|---|---|
| Code and required Git history/refs | [To agree] | [To agree] | [Not verified] |
| Important ignored/untracked assets and evidence | [Inventory before excluding] | [To agree] | [Not verified / justified Not applicable] |
| Working application data | [To agree before operational use] | [To agree] | [Synthetic restore before real use] |
| Account and decryption recovery access | [Owner-controlled independent recovery; no secrets here] | [To agree] | [Verify access without exposing values] |

### Installed harness adaptations

[For an established project: affected policy/setting, approval and retained constraints; source/installed
revision, merge/defer result and pending migration. An upgrade must not overwrite this information.
Use the existing project procedure and linked decisions; new projects inherit no prior permissions.]

## Account ownership

Accounts should be in the user's name or organisation, so the user can always access and move the
project.

| Account / service | Provider | Owner | Notes (no secrets) |
|---|---|---|---|
| Code repository | | | |
| Hosting | | | |
| Domain name | | | |

## Data, regulation and secrets

- **Personal or sensitive data handled:** [None / describe]
- **Regulation flags raised:** [None / list, and whether professional advice was recommended]
- **Where secrets are kept:** [For example a local `.env` file, ignored by Git]

## Standing approvals

Pre-approved categories only. Standing approvals can never cover spending, sending data to a new
place, deployment, destructive actions or force-pushing.

- [None]

## Maintenance arrangement

The owner, interval, due date and reminder status are agreed at first release/local handover and
maintained only in `MAINTENANCE.md`. If operational use is discovered earlier, record actual use
and gaps there immediately during authorised work; do not imply that maintenance is already agreed.

## Project conventions

Outside the confirmed Auto Build progression exception in the bolt-on, the user selects AI models and reasoning levels. Advice is available on request, at substantial milestones and ledger-session ends, and at the end of every status report under AGENTS.md section 4; [selection guidance](harness/18-model-selection.md) governs the pinned session lookup, objective overrides and conditional availability. No new model-used, effort-used or account-option logging is required.
Changing model, effort or chat does not change spending/data permissions or reset debugging history.

[Language and style conventions, naming, commit-message style, anything specific to this project.]

## Project-specific constraints

[Anything the user has required that is not covered elsewhere.]

## Installed optional orchestration template

Auto Build 1.16 / harness 1.31 provides sequential fresh subagents with routing-card model/effort
selection and bounded replanning, without a separate adoption brief. Every run still requires
invocation, a fresh report and explicit confirmation. No product or maintenance approval is
inherited from template history. See the bolt-on for the narrow automatic-settings exception.

## Auto Build activity-entry amendment — 3 December 2026

[DB-033](docs/decisions/DB-033-auto-build-activity-entry.md) installs Auto Build1.13 / selective harness1.27: short run-specific launches
load the shared activity-entry procedure. [Checks and limits](modules/auto-build-entry/STATE.md). Existing1.12
permission rules, product next action, active-run metadata and backup obligations remain unchanged.
This amendment does not activate, relaunch or steer an activity.


## Auto Build backup-consent amendment — 3 December 2026

[DB-037](docs/decisions/DB-037-auto-build-backup-consent.md) approves Auto Build1.16 / harness1.31.
Explicit run backup scope and parent-owned transfer/recovery preserve all existing permissions,
privacy exclusions, cadence and checks. Installation does not activate a run or release a hold.
[Evidence and live limits](modules/backup-run-consent/STATE.md).

## Question waiting and recovery — 4 December 2026

[DB-039](docs/decisions/DB-039-question-waiting-recovery.md) installs harness 1.33 question waiting and recovery.
No assumed answers or optional timeouts. Auto Build 1.17 short confirmation, existing run consent,
product work and backup/privacy rules remain. [Verification and limits](modules/question-persistence/STATE.md).
Local checkpoint only; this approval excludes uploads. Desktop effectiveness remains unverified.

## Task completion reporting — 4 December 2026

[DB-042](docs/decisions/DB-042-task-completion-reporting.md) installs Auto Build 1.18 /
harness 1.35 in the bare harness only. No optional worker-progress narration; one task
summary after required closeout. Required interventions and host precedence remain.
[Evidence and limits](modules/auto-build-entry/STATE.md). No upload or run authority added.

## Verification and record-validation amendment — 4 December 2026

[DB-043](docs/decisions/DB-043-verification-record-validation.md) authorises harness1.36 verification
quality and read-only record checks. [Evidence](modules/record-validation/STATE.md) owns actual
installation/testing and recovery. No change to approvals, spending, backup privacy or run authority.


## Focused planning amendment — 4 December 2026

Selective harness 1.37 approved in [DB-045](docs/decisions/DB-045-focused-planning.md). Structural readiness replaces context-based sizing; checked tasks proceed to build unless new evidence invalidates them. [Evidence](modules/focused-planning/STATE.md). Existing owner holds, pending decisions, product next action and recovery restrictions remain. No run resumes through installation.


## Bounded specialist support — 10 December 2026

[DB-044](docs/decisions/DB-044-bounded-specialists.md) authorises harness1.38 / Auto Build1.19:
read-only Investigator/Verifier roles, one accountable worker and existing control boundaries.
[Evidence](modules/specialist-delegation/STATE.md) owns the bounded trial, checks and local recovery.
No product change, model override, new run/resume, external upload or relaxation of backup scope.

## Bounded edge-case reviews — 10 December 2026

[DB-046](docs/decisions/DB-046-bounded-edge-case-reviews.md) installs selective harness1.39. [Evidence](modules/edge-case-reviews/STATE.md). Product next action, holds, checks and backup restrictions remain unchanged.
