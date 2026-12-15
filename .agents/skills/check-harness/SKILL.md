---
name: check-harness
description: Review a coding harness read-only for policy consistency, workflow logic, links, skill routes and fitness for purpose. Optionally compare a named project's installed harness with a reference copy; report findings without repairs.
---

# Check Harness

Use for a requested harness review, especially after several amendments. This is an auxiliary
review skill, not another project lifecycle entry point. Ordinary progress questions use
`status-report`; first-time setup uses `SETUP_CHECK.md`. Do not run either workflow as a
prerequisite or let it replace the requested review.

## Read-only boundary

Apply the root rules and [loading protocol](../../../harness/LOADING.md). Inspect files and local
Git for project inspection; public-reference checks follow the limited browsing rule below.
Write no files, including reports, caches, STATUS, HANDOVER or decisions; do not stage,
commit, fetch, push, install dependencies, run application tests, start servers, launch Auto Build
or invoke repair skills. Use in-memory checks and disable incidental writes (for example Git
`--no-optional-locks` and Python `-B`). Do not execute project scripts merely because they are
called checkers: inspect their effects first. Never read secret input files to validate a link.

## Establish scope and revisions

- Review the current workspace by default. Compare another copy only when the user identifies
  it or clearly requests comparison; do not assume a sibling project or require a second copy.
  Report unavailable paths and continue the accessible part. Do not silently select a substitute.
- Follow each root's loading protocol. Establish template versus established project, installed
  revisions/selective amendments, current authority, operational use/data and backup evidence.
  Missing context is a disclosed gap, not permission to initialise or repair anything.
- Record each root's observed branch, HEAD and dirty-file state in the chat evidence. Include
  current untracked harness files while excluding generated/vendor trees and private ignored
  collections from blanket scans. Follow specific relevant evidence pointers safely as needed.
- Load the core, relevant policies, installed skills, templates, setup and human guides. For a full
  review, cover the whole current harness procedure, not just recent diffs. Historical decisions
  need reading when they establish an adaptation, exclusion, amendment or disputed authority;
  do not load every historical chat or replay old instructions.

## Check structure, links and meaning

1. **Inventory and routes.** Verify installed skill frontmatter/name/folder agreement, lifecycle
   and auxiliary routes, compatibility aliases, referenced resources and distribution counts.
   Derive expectations from that copy's installed authority; aliases are not automatically drift.
2. **Local references.** Resolve Markdown inline/reference links and image targets relative to their
   containing file. Check file/directory existence and heading fragments, including explicit anchors,
   duplicate-heading suffixes, escaped/URL-encoded paths and spaces. Exclude literal fenced/inline
   code and template placeholders from actionable-link failures; inspect copied examples in their
   intended destination context. Follow important backticked paths and section references too.
   State parser limitations and manually verify reported failures before presenting findings.
3. **Classify warnings.** Separate current broken navigation, immutable archived links with current
   correction indexes, intentionally redacted targets, local-only excluded artifacts and example
   paths. Verify the correction index's destination and meaning; do not claim all links pass because
   an index exists. A private artifact's absence in a clone is a coverage limit, not grounds to copy it.
4. **Authority and workflow logic.** Trace approval/reuse, entry-skill handoffs, M0/M1 gates, task
   sizing/refinement, prerequisite dependencies, independent versus self-review, debugging limits,
   completion versus release, operational isolation, question/hold recovery and backup closeout.
   Check Auto Build's *current* activation, worker, settings and reporting rules against consumers;
   never hard-code an earlier orchestration design or infer activation from saved metadata.
5. **Records and versions.** Compare core, policies, skills, templates and guides for contradictory
   instructions. Check current version labels against actual selective installations and changelog
   evidence. Compare ledgers with current cards, current next actions with blockers, and evidence
   links with durable owning records. Flag sole evidence pointing into replaceable summaries.
   Historical wording is not a current contradiction when clearly superseded and navigable.
6. **Optional comparison.** Use normalized content/diffs for formatting noise, then assess semantics
   against each project's approved adaptations. Classify identical, compatible adaptation,
   unexplained divergence and missing capability. A newer template version does not authorise
   migration. Preserve project-specific recovery schemes, exclusions, permissions and approvals
   in the assessment; never recommend blind replacement or automatic archive rewriting.

Use existing evidence to assess recovery coverage separately for tracked files/history, excluded
assets, runtime, working data and account/key access. A tracking ref or local commit alone does not
prove current remote recovery. No network or restore action is needed to disclose the gap.
External URLs are not verified by local-link checks. Check relevant public destinations only when
needed, using read-only browsing without project text or private URLs; label the remainder unchecked.

When the scope includes version or installation comparison, use the [compatibility procedure](../../../harness/COMPATIBILITY.md) read-only after inspecting the checker. Compare only named authorised roots. Never refresh a baseline during a review.

## Report and stop

Lead with a supported verdict: **Fit for purpose**, **Fit with corrections**, **Not fit for the
specified use**, or **Inconclusive**. Explain the intended use and limits; static consistency never
proves live orchestration, security, automatic discovery, release readiness or novice usability.

Report actionable findings in severity order with a precise source location, conflicting evidence,
practical consequence and bounded recommendation. Distinguish confirmed defects from uncertainty
and intentional adaptations. Give each requested root/check a distinct heading. Include coverage
counts and methods, exclusions, checks not run, existing recovery gaps and one recommended next
action using the appropriate lifecycle skill. Do not manufacture a finding or approval request.

Recheck affected files/HEAD and dirty state before reporting. If concurrent work changed them,
refresh the affected assessment or label it a moving snapshot; never attribute another activity's
changes to this read-only review or assert a stable verdict for unreviewed newer contents.
Report any review-side mutation honestly. End with the existing section 4 reminder only when its
normal triggers apply (including if the owner also requested a status-report). Stop after the report;
repairs, installation and amendment preparation require a separate authorised action.
