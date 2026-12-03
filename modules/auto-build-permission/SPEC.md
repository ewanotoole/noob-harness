# Auto Build permission amendment — specification

Approved by [DB-032](../../docs/decisions/DB-032-auto-build-permission.md), 3 December 2026.
Reusable harness requirements only; no MealMind product requirement or interface changes.

- ABP-1: No separate adoption brief on first use or subsequent use.
- ABP-2: Invocation -> fresh read-only report -> explicit affirmative run confirmation -> dispatch.
  Silence, decline, preselected answer, old consent, imported reports and installation never dispatch.
- ABP-3: Route the underlying next skill, never auto-build; reject malformed recursive cards.
- ABP-4: Auto Build setup/activity cards keep the parent chat open; manual reminders remain.
- ABP-5: Preserve sidebar-only sequential progression, fresh identity, owner settings, human gates,
  stop/hold, uncertain-state reconciliation, cumulative debugging and one bounded planning handoff.
- ABP-6: Preserve project adaptations, original bytes, historical approvals and current product task.
  Reconcile current adoption references; do not rewrite historical evidence or reactivate prior runs.

How the owner can check this by hand: invoke Auto Build in a chosen project chat; observe the fresh
report, underlying next skill and confirmation question. Decline or leave unanswered: no activity
chat should start. A later separately confirmed run provides live evidence, not this installation.
