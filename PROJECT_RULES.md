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

```text
BACKUP_ACTIVITY_INTERVAL = 10
```

[Backup timing and counting](harness/12-recovery.md#backup-timing). Positive whole number of closed delivery activities between verified backups at most. Earlier triggers still apply. Changes require approval. New projects inherit the default without transfer permission.

- **Remote repository:** [Not configured / provider and private repository name]
- **Owner account:** [Whose account holds it]
- **If the user declined a remote backup:** accepted risk recorded on [date] in [DB-###]
- **Application data backup (database/files):** [Approved approach, or Not applicable]
- **Last verified code backup:** [Successful push date and commit/evidence, or Not verified]
- **Data backup/restore evidence:** [Pointer to module STATE and maintenance log when created]
- **History model and approval:** [Aligned reviewed local/remote history for a new project / approved exception and its decision; preserve existing arrangements]
- **Approved refs and outgoing scope:** [Branches/tags, included history, privacy conditions and exclusions]
- **Acceptable loss window and cadence:** [Agreed tolerance; whole-piece and activity limits above, plus earlier requirements; recovery-test interval and responsible owner]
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

## Design references

[For projects with a user interface, link the owner's selected mockups, walkthroughs, design system,
requirements and approved changes. Identify fixed visual and interaction choices, exploratory
material and gaps. Keep private assets in their approved locations. If no design was chosen, say so.
Use the project's own references with [product-design](.agents/skills/product-design/SKILL.md).]

## Project conventions

Outside the confirmed Auto Build progression exception in the bolt-on, the user selects AI models and reasoning levels. Advice is available on request, at substantial milestones and ledger-session ends, and at the end of every status report under AGENTS.md section 4; [selection guidance](harness/18-model-selection.md) governs the pinned session lookup, objective overrides and conditional availability. No new model-used, effort-used or account-option logging is required.
Changing model, effort or chat does not change spending/data permissions or reset debugging history.

[Language and style conventions, naming, commit-message style, anything specific to this project.]

## Project-specific constraints

[Anything the user has required that is not covered elsewhere.]

### Milestone review settings

```text
MILESTONE_REVIEW_ACTIVITY_INTERVAL = 5
MILESTONE_REVIEW_NO_PROGRESS_INTERVAL = 3
MILESTONE_REVIEW_FULL_INTERVAL = 10
```

[Counting and quality safeguards](harness/MILESTONE_REVIEW.md). New projects inherit defaults without any project permissions.

### Auto Build parent context limit

```text
AUTO_BUILD_PARENT_CONTEXT_STOP_PERCENT = 50
```

Editable integer percentage, 1–99, of the parent's latest reported context window. The
[context boundary gate](ORCHESTRATION_BOLT-ON.md#parent-context-boundary-gate) checks before
every progression-worker launch; equality stops. Missing/invalid configuration or unverified
telemetry blocks dispatch. Keep this setting in one place; synthetic low-threshold tests do not
change it. Adopted for this harness under DB-047; new projects inherit the procedure/default,
not that decision's project permissions.

## Module evidence storage

[Automatic rotation](harness/VOLUMES.md) for all new project modules at setup. Existing projects retain legacy records until separate approval. Bare maintenance records excluded.

## Installed optional orchestration template

Auto Build 1.34 / harness 1.70 provides sequential fresh subagents with routing-card model/effort
selection and bounded replanning, without a separate adoption brief. Every run still requires
invocation, a fresh report and explicit confirmation. No product or maintenance approval is
inherited from template history. See the bolt-on for the narrow automatic-settings exception.
