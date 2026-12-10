# Document maintenance — implementation handoff

Single-session changed-feature maintenance from/returning to change-feature. Authority: [DB-049](../../docs/decisions/DB-049-document-maintenance.md) and [DB-048](../../docs/decisions/DB-048-plan-navigation.md). Criteria: [SPEC](SPEC.md); evidence/attempts: [STATE](STATE.md). Source baseline5a992d4, existing untracked harness-audit excluded. MealMind has an active product worker and uncommitted work: owner requires waiting for its activity to finish.

## Implementation and checks
1. Prepare source policy matrix and lifecycle/template hooks, then check DM1/DM2 with representative scenarios and link validation.
2. Prepare selective MealMind candidates separately in ignored .local/document-maintenance. Read exact affected sections; catalogue unique constraints and inbound links before removals/moves. Do not edit active records.
3. At verified activity completion reload Git/records and reconcile concurrent changes; fresh original/candidate hashes gate installation. Install only reviewed text. DM3–DM5 checks include original text retention/move mapping, anchors, current gates and independent non-author review.
4. Save reports and local checkpoints excluding unrelated edits, review the actual complete outgoing scope under each existing backup procedure, perform approved standard backups/fresh recovery and record exact coverage/gaps (DM6). Never upload ignored/private evidence or original branches. No inference that this request approves unrelated product ancestry.

## Boundaries and recovery
No runtime/source/dependency/product/task change, no private input, activation/interruption/release or history rewrite. Existing records show only synthetic previews and no operational application data; this work touches documentation only. Exact originals plus Git protect affected text. No new contract or service. Existing cumulative histories retained. Any access blocker is distinct from a behavioural correction attempt.

## Return result
Pending. STATUS owns the combined next action; plan-navigation source portion already verified at5a992d4.
