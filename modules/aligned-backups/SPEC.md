# Aligned backups — specification

Approved harness-maintenance criteria under DB-029; no product requirements or runtime changes.

| Criterion | Acceptance |
|---|---|
| AB-01 | New projects default to the same reviewed Git commits locally and on an approved remote, without routine transformed-copy histories; permissions remain gated. |
| AB-02 | Privacy and ignore review precede the first commit; secrets/machine paths do not silently enter history; discovered historical problems stop affected transfer rather than trigger unapproved rewriting. |
| AB-03 | Substantial authorised work closes with covered backup and remote verification or an explicit local-only gap; uncommitted changes and unpushed refs are distinguished; no timer assumed. |
| AB-04 | Important excluded/ignored artifacts, working data and recovery access have an inventory, owner, destination/retention or explicit gap; code-only backup cannot imply full recovery. |
| AB-05 | Initial/changed-route and agreed periodic recovery checks distinguish Git/files, runtime rebuild, application-data restore and key/account access. |
| AB-06 | Exceptions record rationale, limits, original-history coverage, upkeep and exit/migration conditions; upgrades preserve approved schemes, exclusions and pending work without importing source permissions. |
| AB-07 | Existing task/approval/release/privacy gates, skill identities and bare-template cleanup boundaries remain; user changes preserved; independent review and clean-starter recovery pass. |

Owner check: read recovery policy and its links from setup; compare the established-project upgrade
procedure against a project with an approved separate snapshot. These are instructions, not a
guarantee that future agents or external backup services will always obey them.
