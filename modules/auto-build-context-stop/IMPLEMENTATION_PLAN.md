# Auto Build context boundary stop — single-session plan

- Request type: Changed feature; change-feature returns through build-next single-session work.
- Authority: [DB-047](../../docs/decisions/DB-047-auto-build-context-stop.md), plus owner instruction “Let's do the check, then look to implemenation”. The pre-implementation check is recorded in STATE.
- Outcome/criteria: [SPEC](SPEC.md); technical boundaries in [design](../../docs/maintenance/auto-build-context-stop.md).
- Starting checkpoint: 3aff3a3, maintenance/privacy-cleanup-20261203. Preserve unrelated untracked harness-audit skill.
- Isolation: new helper/tests use synthetic logs in temporary directories only. Actual Codex state is read-only. No operational runtime/data or installed MealMind rules are changed. Harness candidate files are added before dispatch-rule activation; no Auto Build run is invoked here.
- Files: harness/context_guard.py and harness/tests/test_context_guard.py; owning module records; PROJECT_RULES, Auto Build skill/bolt-on, applicable reminder exception, testing/setup/human guidance and revision records.
- Dependencies: Python standard library only. No service, cost, network, worker launch or new chat.
- Steps: (1) Verify report-boundary correlation read-only; (2) build mark/check reader and synthetic tests; (3) only after passing checks install the 75% setting/dispatch rule/card in this harness; (4) regressions, independent review, record reconciliation and local checkpoint.
- Checks: identity/index rollover, immutable fixed boundary and correlation before/after it, bounded one-request lag, invalid/missing settings/window, incomplete logs, below/equal/above and changed window, temporary 1% STOP, full CLI ALLOW/STOP/BLOCK. Existing record-validator tests and changed-record links. Synthetic dispatch consumes the CLI decision; does not prove agent adherence.
- Return: owner report with local availability and live-trial limitation; another project's installation and live trials retain their gates. No transfer authority from this plan. Local checkpoint required; off-machine backup remains unverified.
- Cumulative history: [STATE](STATE.md); no failed code corrections yet. No ledger: one coherent bounded outcome.
