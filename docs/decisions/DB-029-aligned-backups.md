# Aligned backup defaults and safe upgrades — DB-029

Approved Change request · 2 December 2026

## Decision and authority
Apply the reviewed six-part backup-default proposal and explicit upgrade compatibility protection.
Section 10(11) applies; the direct owner request below approves the previously presented outcome.
No duplicate approval needed. The change is to the reusable harness, not an installed project.

## Outcome
New projects default to one reviewed Git history locally and on the approved private remote;
privacy is addressed before commits, checkpoint backups are verified, excluded material is
inventoried, recovery levels are distinguished, and alternative backup schemes require an explicit
bounded exception. Upgrades must retain established project-specific approvals and exclusions until
a separately reviewed migration changes them. A default is not permission to override an exception.

## Alternative, costs and responsibilities
Leaving guidance implicit retains the observed gaps. The selected explicit procedure adds no
dependency, service, account, spending or background task. Agents perform checks during authorised
setup, work closeout and upgrades; owners still control destinations, sensitive scope and migrations.

## Risks and reversibility
An unconditional new default could conflict with installed projects or force private history into
GitHub. Scope defaults to new projects and retain existing arrangements through a compatibility
assessment. Preserve local baseline19e9792 and actual startup bytes. If this recommendation turns
out to be wrong, selectively restore the changed rules while preserving later/user work.

## How you'll know it worked
Fresh-project aligned backup and privacy/coverage checks are reachable from setup and closeout.
An established separate-snapshot project retains its private destination, exclusions, original
history and pending recovery tasks after a simulated upgrade. Remote mismatch, ignored evidence,
missing keys and dirty working files cannot produce a complete-backup claim. Independent review,
links/skill routes, protected hashes and clean-starter recovery checks pass.

## Boundaries
Rules, project-settings template, setup/testing/maintenance references, version1.23 and local
recoverable maintenance closeout. No actual project migration, account/remote changes, upload,
history rewriting, new encryption tool, automation or application-data processing. Existing roadmap
punctuation corrections are unrelated user changes and remain unstaged. Completed maintenance
records may leave the starter only under the verified Git-history cleanup exception.

## Owner request
Verbatim:
> Let's make those changes to the harness. When i make subsequent changes to the harness and to apply these to mealmind, will you make sure that these specific backup changes won't clash with the unique changes you've had to apply to the MealMind project?

Understanding: implement the reviewed backup defaults now and require future installations to
reconcile project-specific backup arrangements rather than silently replacing them. Does not
authorise installing this revision into MealMind now. Redactions: none.

[Specification](../../modules/aligned-backups/SPEC.md) · [Plan](../../modules/aligned-backups/IMPLEMENTATION_PLAN.md)
