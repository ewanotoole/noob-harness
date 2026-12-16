## 10. Controlled autonomy and approvals

### Who decides

Look at the whole proposed outcome, including cumulative effects, failure paths and downstream
users. Compare with the approved requirements, [design references](../PROJECT_RULES.md#design-references),
contracts, active limits and explicit instructions. Check [existing permission](03-approvals.md#before-creating-a-brief)
before asking. A design-only decision still permits design only. Earlier exclusions, fixed
methods, deadlines, owner holds, independent reviews and separately gated actions remain binding.

| Situation | Action |
|---|---|
| A mandatory trigger or other explicit checkpoint lacks coverage | Stop the affected action. Explain the practical choice or permission in the required brief. Ask an ordinary question for missing intent alone. |
| A consequential internal choice stays within permission and preserves the agreed outcome | Decide and verify. Record the rationale, affected consumers, evidence and residual limitations in existing records. Summarise the effect at the next normal checkpoint without interrupting work. |
| A routine detail stays within those same limits | Proceed with applicable checks and normal records. No extra question, log or report. |

**Show equivalence before relying on it.** Trace affected users and callers. Preserve the
approved experience, supported inputs, error and recovery behaviour, data meaning and ownership,
permissions, retention, protection, costs and future commitments. Check compatibility and safe
reversal. Match evidence to the consequence, including denials and failures where relevant.
A similar screen, an unchanged field name or an intention to test later is insufficient.
If uncertain, investigate safely. Hold the affected action if permission remains unresolved
and apply section 10 item 12. Do not reinterpret a new risk as an implementation detail.

For example, a compatible internal lookup change in two modules can be reported with its
compatibility checks. A different protection method needs evidence of equivalent enforcement,
including on failure. An extra verification step for people, a shorter retention period, a
previously valid input becoming invalid or a different trust boundary requires owner authority.
An alignment fix within the approved layout is routine. Recheck a series of small edits together.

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

Apply **all thirteen** [mandatory approval triggers](../AGENTS.md#approval-always-required) in the root rules, regardless of size. Read that list in full. Only the [covered backup procedure](03-approvals.md#platform-confirmation-and-existing-authority) distinguishes platform confirmation from a new project decision.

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
