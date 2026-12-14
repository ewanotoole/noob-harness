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

Apply **all twelve** [mandatory approval triggers](../AGENTS.md#approval-always-required) in the root rules, regardless of size. Read that list in full. Only the [covered backup procedure](03-approvals.md#platform-confirmation-and-existing-authority) distinguishes platform confirmation from a new project decision.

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
