# Entry and safety

### 1. Confirm the request type

The request type is **Planned milestone work**, **New feature**, **Changed feature**, **Bug fix**,
**Connection** or **Maintenance update**. Non-planned requests arrive from the matching entry skill
with the handoff in `templates/IMPLEMENTATION_PLAN.md`. Verify its objective, requirement/criterion
links, boundaries, approval evidence, current live version, tests, recovery approach and return skill.
Load the entry skill's task-specific requirements. An incomplete handoff is not permission to guess;
complete the assessment through the matching skill before changing code.

If started directly for a new feature, changed behaviour, defect, connection or maintenance update,
route to its entry skill first and tell the user why. Do not start building a change
that has not been through its entry skill. Follow any "What is different" section in that skill throughout
the steps below.

Exception: where a plan with a complete handoff (originating skill recorded) already exists, as in every
session after a ledger's planning session, start here directly; the plan is the entry evidence. Reload the
originating skill's task-specific requirements each session. Use complete applicable sections (for
example "What is different") and the handoff's named constraints; do not rerun a completed entry
assessment or setup just because its skill originated the work. If those constraints cannot be located
or the handoff is ambiguous, expand reading and return to the entry skill before dependent action.

### 2. Establish context and safety

Apply fresh-chat guidance under `AGENTS.md` section 4. The owner chooses whether to start a chat.

- Load session context under `AGENTS.md` section 16 without invoking `status-report` as a precondition.
  A standalone status report always stops; this action request loads context and continues safely.
- Confirm M0 is complete for product milestone implementation. Explicitly approved bounded M0
  discovery/feasibility work remains within its recorded approval, not permission to begin M1.
  Before later provisional milestones, confirm the M1 owner checkpoint is
  resolved in `ROADMAP.md`; otherwise stop for that checkpoint.
- Read the complete current core `AGENTS.md`, `PROJECT_RULES.md`, `STATUS.md` and `HANDOVER.md`,
  the relevant roadmap entry/checkpoints, and the module's relevant `SPEC.md` and `STATE.md` sections.
  Apply [the loading protocol](../../../../harness/LOADING.md) and the root's mandatory policy triggers.
  Include shared specification constraints, current obligations/blockers and applicable attempt history,
  not only task-labelled paragraphs. Reuse only complete, current session content.
- Read only the relevant contracts, ADRs, source files and tests.
- Inspect Git status and branch. Preserve all existing user changes.
- Confirm scope, dependencies, acceptance criteria and approval status.
- For any released or operationally used application (including local use), verify isolation under section 9
  before edits, installs or write-capable tests. A branch alone is insufficient. Record how the
  candidate is separated from working use/data; apply data protection to previews with real owner data.
  If use is unknown, establish it safely before affecting actions. Stop for a plan if isolation is unavailable.

### Optional specialist support

Once scope/readiness is established, the worker may delegate a precise read-only question using
[Investigator or Verifier](specialists.md). Check supported inheritance/control/capacity first.
The worker remains accountable; no new approval gate or extra planning pass is created.
