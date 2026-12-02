# Maintenance Record

> Draft at first release/local handover, or when earlier operational use is discovered. This is the home of deployment history,
> maintenance arrangements, renewals and actual costs. Never record secrets here.

## Maintenance arrangements

- **Who initiates check-ups:** [Named owner or agreed responsible party]
- **Check-up interval:** [Monthly by default, or agreed interval]
- **Last check-up:** [Date or None]
- **Next check-up due:** [Date and timezone where needed]
- **Reminder arrangement:** [Manual / Requested but not configured / Configured, with reference]
- **Reminder evidence:** [Where configured, responsible account, observed confirmation; or None]
- **Who pays and from which account:** [Owner and pointer to `PROJECT_RULES.md`]
- **Recovery checks:** [Pointer to PROJECT_RULES coverage/interval and latest separate Git/files, runtime, data and account/key recovery outcomes; name unprotected categories, never secret values]

A due date is not an automation. Configure a reminder only when requested. A reminder to initiate
a check is not evidence that the check ran or permission for an unattended deployment.

## Release history

- **Operational installation:** [Local path or hosted environment; observed evidence, or Unknown]
- **Working data location:** [Safe location/description, without secrets; or Unknown]
- **Handover status:** [Not yet approved / Approved in brief ID / Verified; never infer approval from use]
- **Operational use first established:** [Date and actual evidence/owner feedback]

- **Currently verified live version:** [Version/commit and environment, or None / Unknown]
- **Current environment condition:** [Verified operational / Verification pending / Failed / Rolled back / Unknown]
- **Most recent deployment attempt:** [Row/reference below, or None]

| Date/time | Candidate version/commit | Target | Release brief | Outcome | Resulting verified live version | Verification / recovery evidence |
|---|---|---|---|---|---|---|
| | | | | | | |

Record every attempt, including failure or rollback. A failed attempt must not replace the verified
live version with an unverified candidate. If the previously verified version is no longer running,
state that or Unknown; do not imply it is still healthy. Detailed checks live in module `STATE.md`.
The Release brief links the optional independent whole-release review choice and primary evidence
in the lead module STATE; do not copy review details or model recommendations into this record.

## Renewals and recurring costs

| Item | Provider | Renewal date | Cost and billing period | Owner account |
|---|---|---|---|---|
| | | | | |

Compare actual costs with the approved ceilings in `PROJECT_RULES.md`. Do not duplicate ceilings here.

## Check-up log

| Date | Checks performed / unavailable | Updates prepared locally and evidence | Backup / isolated restore evidence | Actual costs vs approved limits | Findings / decisions / release needed |
|---|---|---|---|---|---|
| | | | | | |

## Accepted risks

| Date | Risk | Approval brief |
|---|---|---|
| | | |
