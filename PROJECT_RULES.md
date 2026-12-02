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

The user selects AI models and reasoning levels. Advice is available on request, at substantial milestones and ledger-session ends, and at the end of every status report under AGENTS.md section 4; [selection guidance](harness/18-model-selection.md) governs the pinned session lookup, objective overrides and conditional availability. No new model-used, effort-used or account-option logging is required.
Changing model, effort or chat does not change spending/data permissions or reset debugging history.

[Language and style conventions, naming, commit-message style, anything specific to this project.]

## Project-specific constraints

[Anything the user has required that is not covered elsewhere.]
