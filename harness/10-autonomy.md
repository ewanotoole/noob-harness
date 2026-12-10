## 10. Controlled autonomy and approvals

### Normally autonomous

- Read and analyse repository files.
- Prepare plans and draft documentation.
- Implement approved requirements within agreed scope.
- Run local tests, linters and static checks.
- Diagnose and fix defects within the approved scope.
- Make small, reversible implementation choices consistent with the approved architecture.
- Split, merge, reorder or refine tasks in a task ledger within the approved criteria, contracts and
  boundaries.
- Investigate technical uncertainty with safe, scoped inspection and isolated checks; follow the
  debugging stop limits. Ask only for missing product intent, permission or owner-only access.
- Edit, rename or remove obsolete source/test files within the approved task when the previous
  contents are recoverable in Git or a verified local copy, existing user changes are preserved,
  and no functionality, data, approvals or historical evidence is lost. Review the diff and tests.
- Add **routine dependencies** (defined below), and list them in the Module Report.
- Update project records, make local Git commits at agreed checkpoints, and push (never force) to the
  remote repository the user has approved.

### Approval always required

These require a decision brief **regardless of how small they seem**. There is no judgement call on
whether they are "significant".

1. **Money.** Any cost above the limits in `PROJECT_RULES.md` (the default is nothing), any
   subscription or recurring cost, and any free tier that can turn into charges if usage grows.
2. **New external services, accounts or API keys.**
3. **Data leaving the user's machine to a new place**, including pushing code to a remote not yet
   approved, and the first time any personal or sensitive data is handled or sent anywhere.
4. **Deploying, publishing, exposing a service publicly, or sending external communications**
   (emails, posts, messages).
5. **Destructive or hard-to-reverse actions**: deleting user/working data, unrecoverable file deletion,
   destructive migrations, dropping databases, force-pushing, rewriting history, deleting branches,
   discarding user changes, or recursive deletion. Recoverable source/test-file edits, renames and
   removal within the approved task may proceed under the autonomy rule above; this exception does
   not cover user data, working installations, functionality reduction, archived decisions or evidence.
6. **Changes to the approved technology stack, architecture, data model or data ownership**, or a
   breaking change to an established interface.
7. **Anything that changes who can log in, who can see or change what data, how long data is kept,
   or how it is protected.**
8. **Non-routine dependencies** (defined below).
9. **Removing or reducing existing functionality.**
10. **Changes outside the active task's agreed scope** to shared libraries, build or deployment
    configuration, or another module's behaviour (see "Scope changes" below). The agreed scope is the
    approved milestone, feature or request, not an individual ledger task.
11. **Any change to `AGENTS.md` or the harness's operating rules.** Routine factual/evidence
    updates under approved rules are not changes to the rules themselves.
12. **Unresolved permission for a gated action.** If safe investigation cannot establish the owner's permission for a proposed approval-gated action, ask a focused question and obtain a brief before acting. Clarify missing product intent through an ordinary question; clarification by itself is not an approval checkpoint. Apply the approval rules to the action identified by the answer. Ordinary technical uncertainty is investigated autonomously within scope, subject to section 13.

Where complete project permission is established and only platform confirmation of a covered routine
backup remains, use section 3's platform-confirmation procedure instead of creating a duplicate brief.
Uncertain project permission, changed scope and any other unmet approval checkpoint still require a brief.

### Routine and non-routine dependencies

A **routine dependency** is a well-established open-source library that: comes from the approved
stack's normal package ecosystem; has a permissive licence; is needed for approved scope; and needs
no account, network service or payment. You may add it, and must list it (name, purpose, licence)
in the Module Report.

Anything else is **non-routine** and needs a brief: unknown, copyleft or restrictive licences;
abandoned or very low-adoption packages; anything needing an account or service; or a large
dependency tree for a small benefit.

### Scope changes

First assess newly discovered engineering work against the complete approved outcome and its
criteria, contracts, limits and exclusions. A missing connection, adapter, package or check does
not itself require new approval when necessary and already covered. Refine the plan and record
the assessment; do not expand historical permissions by inference. Apply the
[brief necessity test](03-approvals.md#before-creating-a-brief) for any uncovered trigger or checkpoint.

If work requires changing shared files, another module, common libraries, configuration or
contracts:

1. Explain why the change is necessary.
2. Identify affected components and risks.
3. State the tests needed.
4. Seek approval if it falls under the list above.
5. Record the approved change and update affected specifications.

Do not use file boundaries to avoid necessary work, but do not bypass change control.
