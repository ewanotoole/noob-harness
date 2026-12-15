# Setup Check

The agent runs this check when the harness is first opened or moved to another agent/environment.
The owner may ask: "Check that this harness is set up correctly, without building anything."
This is a setup procedure, not a skill. Use `plan-project` to initialise a new project.

## Check safely

1. Confirm the selected project folder by its full path and inspect existing work. Do not initialise
   or modify a parent folder. Identify whether this is a fresh template or an established application.
   Establish actual operational use and real working data, including local previews, under section 9.
   Report unknowns; before any later write-capable action, protect the working installation/data.
   For an established-project installation/upgrade, use [upgrade compatibility](harness/01-authority.md#updating-an-established-projects-harness); inspect project-specific backup approvals/exclusions and pending recovery work before merging any new default.
2. Read `AGENTS.md`, identify the actual mechanism by which this environment loads instructions,
   and state whether automatic loading is verified, explicit loading is needed, or it is unknown.
   Verify platform-specific advice using the environment's help or current official documentation;
   do not invent a discovery path. Configure a loader only within the user's authorised scope,
   preserve its existing content, and do not change harness rules just to make them discoverable.
   For an installation or upgrade use the [compatibility check](harness/COMPATIBILITY.md) and verify approved adaptations.

3. Enumerate `.agents/skills/`, open each `SKILL.md` and check its declared name against its folder.
   The current distribution contains **17 skills: nine core lifecycle skills and eight auxiliary skills**.
   The nine core skills are:
   `plan-project`, `status-report`, `build-next`, `add-feature`, `change-feature`, `fix-bug`,
   `connect-pieces`, `go-live`, `maintenance-check`.
   The auxiliary skills include `product-design` (mockups, design advice and comparison with chosen references), `milestone-review` (Python 3.12+ local guard and delivery review), `health-check` (read-only project review), `auto-build` (optional progression between activities), `clean-harness`
   (template maintenance), `show-dashboard` (open the local dashboard), and `check-harness`
   (read-only policy, link and workflow review), plus `harness-audit` (model-compatibility review). Report missing, additional
   or mismatched entries rather than assuming this count proves completeness. Inspect auxiliary
   prerequisites without invoking those skills during the setup check.
   Identify whether automatic skill discovery is verified
   or whether explicit file loading will be used. Explicit loading is a supported fallback.
4. Check local Git availability and read existing repository status without changing it. Before a
   stack is chosen, mark runtime/package-manager checks Not yet applicable. After selection, check
   the needed tools and versions, actual install/test/build commands, and secrets exclusions.
   Distinguish a missing tool from one that has merely not been checked. Do not install it here.
5. Run a harmless status exercise: read `.agents/skills/status-report/SKILL.md`, report the current state,
   and stop. Compare file contents and Git state before/after to confirm no project files changed.
   Use tool execution modes that avoid incidental index writes (for Git, disable optional locks,
   for example with `GIT_OPTIONAL_LOCKS=0` for that read-only invocation). This exercise validates the current
   explicit-loading route; it does not prove automatic loading in a future fresh chat.
6. Report Ready / Ready with limitations / Not ready, with each check's observed evidence and exact
   remaining action. Core harness readiness requires a verified instruction-loading route, all nine
   readable core skills and a passing read-only exercise. Report the eight auxiliary skills separately,
   including file completeness, prerequisites and unverified capabilities; missing auxiliary files
   mean the distribution is incomplete even if the core is ready. Missing prerequisites for the
   requested build make that build Not ready even if discovery works. Never claim the application
   or Auto Build is ready just because the core setup passed.

During authorised setup, record lasting verification results in the responsible setup module's
`STATE.md`, with pointers in `HANDOVER.md` and blockers/next action in `STATUS.md`. A rolling handover
must not be the only home of recovery/setup evidence. During a read-only request, report results in chat without updating records.
The status exercise itself writes nothing; later setup recording is a separate authorised action.

## Optional Auto Build checks

If Auto Build is included or requested, check that
[its skill](.agents/skills/auto-build/SKILL.md) and
[the governing addendum](ORCHESTRATION_BOLT-ON.md) are readable and their instructions agree.
No separate project-adoption Decision Brief is required. Check that invocation alone cannot
start progression: a fresh report must finish before explicit run confirmation. The report names
the underlying next work skill and keeps the parent chat open. This setup check does not activate
Auto Build or launch activity workers; historical approvals cannot start a run.

Check that `harness/context_guard.py` is present, Python is available, and PROJECT_RULES.md has
one valid AUTO_BUILD_PARENT_CONTEXT_STOP_PERCENT setting. The synthetic context-guard test
command in TESTING_STRATEGY.md is safe with isolated fixtures; do not change the real percentage
or launch workers for setup. Live checks require an identified parent and separate mark/check
round trips under the bolt-on. Unsupported local telemetry must block dispatch, not be treated
as zero. A threshold-ended run directs restart in a fresh chat; ordinary active runs keep the
parent open. Neither file checks nor synthetic results prove live enforcement.

Distinguish file/discovery checks from live capability evidence. Live subagent orchestration, question delivery,
model selection/switching, interruption, recovery and quiet reporting remain unverified unless
specific evidence establishes otherwise. Report known client limitations and unknown controls;
readable files alone cannot establish reliable unattended operation.

When the owner later invokes Auto Build, it must produce a fresh status report in that chat and
ask "Do you approve starting this Auto Build session?" before progression. Outstanding action approvals and owner holds
still apply. See the [governing addendum](ORCHESTRATION_BOLT-ON.md) for the owner sequence and controls.

## If automatic discovery is unavailable

Open the project folder in a new chat and explicitly load the rules and the chosen skill:

> Read AGENTS.md in full, then .agents/skills/status-report/SKILL.md. Give me a status report and stop.

For action, substitute the appropriate skill file. The agent loads any internal handoff skills;
the owner should not copy records between chats or choose tool-specific installation paths.

For an explicitly requested Auto Build run, use:

> Read AGENTS.md in full, then .agents/skills/auto-build/SKILL.md and follow it.

This fallback still requires a fresh report and explicit progression confirmation.

## Loading verification

During initial setup or an approved harness update, check affected local links/anchors, all installed
skill identities and routes listed in step 3, and consistency between core rules, policies and templates. Use
available read-only tooling or equivalent manual inspection; record checks and limitations.
No particular checker script or runtime installation is required.
Follow `harness/LOADING.md` for the explicit-loading fallback too: root rules are read in full,
but supporting policies and project sections load only when required. Check that a fresh read-only
task assessment retains current authority, blockers, cumulative history and operational boundaries.
Missing or duplicate section targets require a broader read or a stop, never a guessed excerpt.
This check validates the installed files; it does not prove automatic loading or model compliance.
Do not repeat the setup exercise or load every installed skill at every build session.

## Optional specialist capability

Read the [internal specialist procedure](.agents/skills/build-next/references/specialists.md) when
assessing delegation. Distinguish observed worker-to-specialist creation, actual context/settings
evidence, available review capacity and cooperative stop from unverified hard cancellation or
general reliability. Do not launch a trial merely for setup discovery; use explicit bounded authority.
Role-reference files are not additional lifecycle skills. No new service/model setting is implied.
