# Testing Strategy — Flutter and conditional Neon direction; setup pending

Current-file cleanup (DB-085): run the auth-trial offline server tests and Python
`test_setup_tools`/`test_native_runner` regressions; inspect six tool-path assignments using
synthetic home directories without importing device/private-input scripts. Compile changed Python
in memory, compare all six reviewed PNG pixel buffers, and check personal-path removal and record
preservation. PowerShell commands use `$env:USERPROFILE`; prose `%USERPROFILE%` denotes the home
folder. No live/device trial is authorised by these portability checks.

**Product alignment updated, 2026-11-19:** [REQUIREMENTS.md](docs/requirements/REQUIREMENTS.md) section 16 is the approved acceptance baseline under DB-004, [DB-007](docs/decisions/DB-007-selected-mockup-reconciliation.md), [DB-008](docs/decisions/DB-008-recipe-reading-and-serving-scaling.md) and [DB-009](docs/decisions/DB-009-flutter-android-first.md). The matrix includes the later criteria approved through DB-014, DB-015, DB-016, DB-017 and DB-018. Exact test commands, fixtures and provider-specific checks await technology/setup approval; no application tests were run during this documentation task.

The v1.7 baseline requires selection-only required inputs with optional text, separate save/consume and cancellation/idempotency, interpreted exclusions/adaptation provenance and automatically sourced Surprise outcomes. Core-mode retries remain explicit; one Surprise request includes its bounded automatic search rounds. The matrix below assigns planned checks, not passed results.

Standard-tier checks for the architecture and contracts. Product implementation and its tests remain pending. Disposable authentication experiments and their installed runtimes now exist; per-module STATE files own executed results. This file owns strategy only.

## N6 evidence amendment — 28 November 2026

[DB-050](docs/decisions/DB-050-bounded-provider-uncertainty.md) approves the revised [N6 criterion](docs/planning/PROPORTIONATE_AUTH_REASSESSMENT.md#minimum-remaining-checks). N6 is satisfied for feasibility by retained/public evidence and explicit accepted uncertainties; no new runtime test is implied. N1–N5, fresh target checks, AC-33/paid accounting and operational release tests remain unchanged. Older statements below that all authentication checks are unchanged predate this narrow N6 amendment. The exhausted trial commands must not be replayed. The [setup proposal](docs/planning/SMALL_USER_BACKEND_SETUP.md) defines approved local scope under DB-051. The [foundation plan](modules/backend-foundation/IMPLEMENTATION_PLAN.md) owns named checks; the synthetic T1 command is available as documented below; no operational product is available.

## Current authentication entry point — 25 November 2026

DB-032 establishes AC-34/NFR-014–017; DB-033 approves the bounded minimum-validation trial. Use [N1–N6](docs/planning/PROPORTIONATE_AUTH_REASSESSMENT.md#minimum-remaining-checks) and [the active ledger](modules/auth-minimum-validation/IMPLEMENTATION_PLAN.md). Its offline commands are below under Test data and protection. Hosted work requires the active task card, persistent reservations and current prerequisite checks. Paid requests remain NFR-013/AC-33 and separate from ordinary-authentication adoption. [DB-036](docs/decisions/DB-036-free-plan-usage-evidence.md) permits the execution plan's limited Free-plan usage evidence: distinguish actual account/project facts, local counts, estimates and unavailable provider metering. Authentication checks and caps are unchanged.

AUTH-01–08 and the old JWT/native runners below are historical trial procedures, retained for interpreting evidence and running their offline regressions. Their cloud resources were removed. Do not run their live commands against old endpoints or the physical phone, or treat the old JWT path as the current adoption gate.

## Test layers and acceptance evidence

| Layer | Required evidence |
|---|---|
| Pure logic | Time/date boundaries, factual target counts/coverage, exclusions and permitted adaptations, direction deduplication, refinement preservation, recipe eligibility, conversion arithmetic, cost calculations and idempotency. No deterministic core target winner. |
| Schema/contract | All API and model outputs validated; missing/unknown fields, malformed JSON, oversized arrays, source-URL substitution and hostile imported instructions rejected or flagged. |
| SQL/auth integration | Actual PostgreSQL and Neon Managed Better Auth/Functions flow, beginning with native session lifecycle and recovery: two synthetic users, every private table operation, cross-owner foreign keys, concurrent quota reservations, expired tokens and disabled signup. Mocks do not establish RLS correctness. |
| Flutter workflow | Unit/widget and Android integration tests, with real-phone checks: request -> directions -> labelled one-tap selection/search -> comparison -> save -> confirm meal -> next suggestion; URL/text import and error paths. Keyboard labels/focus, contrast and progress states. |
| Provider quality | Bounded authorised synthetic requests/public recipe evidence against the pinned app model; check extracted facts against source, unsupported timings, aliases and model failure behaviour. No user data or images without specific authority. |
| M2 device/import | Actual authorised mobile-device camera permissions, capture/retake quality, supported photo formats, multiple recipes, grouped pages, partial batch failures, cancellation/reselection, metadata removal and measured image costs. |
| Recovery/release | Export/restore exact schemas and ownership; missing source/failed provider, free-tier pause recovery, account recovery, secret handling, verified release candidate and rollback. |

## First technical checkpoint — native authentication (historical DB-011 procedure)

Stage-one stdlib probe commands from repository root: `python -m unittest discover -s experiments/auth-trial -p test_probe.py -v` (local redaction/redirect/budget guards); `python experiments/auth-trial/probe.py check-disabled`; after the controlled bootstrap window, `python experiments/auth-trial/probe.py lifecycle`. The bootstrap command is run only while management temporarily enables signup and must be followed immediately by disabling signup. Network commands consume the approved request budget; actual outcomes belong in trial STATE. These are HTTP contract probes, not Flutter acceptance. No command prints body/token values; private runtime files remain ignored.

`python experiments/auth-trial/probe.py recovery` sends one owner-authorised recovery code, waits for private local entry and verifies reset/old-session rejection. The owner never submits a code in chat. The code file is cleared after submission; the process holds old cookies in memory only. Timeouts are reported as an incomplete owner-dependent check, not a passed recovery test.

`python experiments/auth-trial/probe.py reconcile` resolves a journalled uncertain reset using bounded sign-in checks, without another email. An ambiguous result retains private recovery state and stops. Never manually discard an uncertain replacement password or rerun bootstrap.

Under DB-010, the owner prioritised native authentication before dependent features. [AUTH-01–08](docs/planning/BACKEND_SETUP_PROPOSAL.md#first-technical-checkpoint--flutter-authentication) defined the earlier DB-011 experiment; its [STATE](modules/auth-trial/STATE.md) retains passes and unmet criteria. The current adoption gate is AC-34/N1–N6 above. Closed registration remains required; an endpoint allowlist alone does not prove it.

## Acceptance coverage (planned, not executed)

The following matrix covers product acceptance. These preceding DB-011 commands are historical; only offline tests remain baseline regressions. Live runners require a separately applicable active task and valid resources, and must not be reused on the owner's phone:

- From repository root: `python -m unittest discover -s experiments/auth-trial -p 'test_*.py' -v`.
- From `experiments/auth-trial/server`, using installed `%USERPROFILE%/MealMindTools/node-v24.22.3-win-x64/node.exe`: `node --test test/auth.test.ts` and `node node_modules/typescript/bin/tsc --noEmit`.
- From `experiments/auth-trial/client`, use the installed Flutter batch file and the isolated environment returned by `experiments/auth-trial/run_native.py:environment`: `flutter test --no-pub`, `flutter analyze --no-pub`, and `flutter build apk --debug --no-pub --target test_driver/trial.dart --dart-define-from-file <absolute ignored client-defines.json>`.
- From root, only after checking Free usage, exact trial emulator, private reservations and source/APK provenance: `python experiments/auth-trial/run_native.py lifecycle`. It calls the real service, creates dummy fixtures, checks logout/revocation/ownership, and leaves an opaque session for restart checks. It sends no email. Other modes require their task card's preconditions; do not run all modes blindly.
- T2 uses `python experiments/auth-trial/run_native.py offline` first to observe startup with Wi-Fi and mobile data disabled, then read only the persistent counters and confirm the local ceiling against the private reservation. Only after that preflight, run `interrupted` for a UI renewal interrupted between session validation and token retrieval, `transitions` for Android background/foreground and sleep/wake with bounded Flutter callback checks, and `restart_expiry` for process restoration, natural hosted token expiry, renewal and credential removal on logout. These read protected dummy data and exercise session lifecycle without sending email. Preserve emulator storage and verify networking is restored.
- T3 uses `python experiments/auth-trial/run_native.py ownership` for real dummy CRUD and cross-account denials after reconciling counters. Run `server/rls_checks.json` from the trial directory under `auth_probe_app` in one rollback-only transaction and read back fixture absence. Verify the installed APK hash, run `python experiments/auth-trial/inspect_native_storage.py` with a live session persisted, and scan the decompressed APK, tracked trial files and bounded app-UID Android logs for known private values and credential patterns. Retain the inspection limits and any findings in trial STATE.
- T4 uses `python experiments/auth-trial/run_native.py budget` to read persistent counters with networking disabled and restore both interfaces on exit. After reconciling reservations and verifying the candidate, run `python experiments/auth-trial/run_native.py recovery` only with the owner ready at the visible emulator. The driver sends one email, enables real keyboard input, and waits for the app's reset-success status. Keep the private reset journal if the outcome is uncertain. Check replay and old-password denial, recovered fixture access, local logout and counters. Scan fresh app-UID logs in memory and retain only aggregate matches.

Windows sandbox temporary-file/local-socket failures require the platform's explicit execution escalation, not weakened tests. Runtime results and exact candidate hash are in trial STATE. These commands verify the disposable trial, not product readiness.

| Approved scenarios | Planned evidence and lead boundary |
|---|---|
| AC-01 | meal-discovery: keyboard/phone selection controls complete ordinary input without typing; optional blank/text/contradictory requests behave correctly |
| AC-02–03 | meal-discovery/profile-history: full eligible target coverage, more than 21 recent meals, absent versus recorded history, grounded reasons and distinct/fewer directions |
| AC-04 | meal-discovery: regeneration retains constraints and prior choices on failure; late/duplicate replies cannot replace current state or launch core search |
| AC-05–06 | discovery/library: one labelled card activation sends the current idea/constraints once; focus, navigation/restoration and regeneration never search; Back restores ideas/request and failure offers retry; original-source comparisons, query fidelity, missing timings/ingredients, unchanged constraints, distinct technical failure versus no match |
| AC-07–09 | discovery/library: whole-library old/never-eaten recipes, duplicate/batch/app-save provenance, honest sparse-data inference; Inspire performs no search; Surprise returns a real qualifying recipe after screening and comparison |
| AC-10 | recipe-library: every import route, grouping, review, partial failure and selective save/retry; actual camera evidence at M2 |
| AC-11 | library/history: save-only, direct Consume from unsaved and saved recipes, cancellation, repeat dates, duplicate clicks and recovery after interrupted combined save/log; saved-status activation never deletes, explicit removal preserves meals |
| AC-12 | profile-history/library: source-backed suggestions before consumption; dismiss changes nothing, acceptance changes only the intended target |
| AC-13–14 | recipe-library/profile-history: independent settings, source preservation, supported conversion/scaling, ambiguous units, unavailable density and practical rounding/step consistency |
| AC-15 | profile-history: retained older meals, corrections update summaries, recipe edits never mutate prior consumption |
| AC-16 | shared boundaries: real cross-user database/auth checks, aggregate reservations, concurrent/idempotent actions, restore and export ownership |
| AC-17–18 | discovery/history/library: removable garnish versus incorporated ingredient, strict versus conditional rules, ambiguity clarification, unknown compounds, replacement violating another rule, source/adaptation labels and actual eaten ingredients |
| AC-19 | meal-discovery/shared usage: bounded rounds/time/cost, no match, partial/all provider failure, cancellation with in-flight usage, stale library/profile versions and preservation of previous recipe on failed regeneration |
| AC-20 | recipe-library: title/source text and all combined filters; match non-primary saved ingredients; unknown prep/cook excluded only under active ceilings; Any/clear/empty/no-match states; filters/scroll restored after detail; no provider calls or mutations; cross-owner query isolation |
| AC-21 | recipe-library/platform: genuine source opening from results/detail in the selected OS-default browser; preserve reading state; missing/failed URL, isolation and no writes/re-search; test Android/iOS rather than assuming a new tab proves handoff |
| AC-22 | recipe-library/platform: screen-on beyond idle timeout, toggle off, detail exit, external browser, background/return, manual lock, refusal/release and truthful active/paused/unavailable state |
| AC-23 | discovery/library: no initial servings field or automatic serving query/filter; discover four-serving source for two-serving display, scale quantities/methods from originals, no drift/paid calls/history changes; unknown yield, counts/ranges, rounding and time/batch uncertainty |
| AC-24–25 | recipe-library: exercise independent serving selections and cancellation in the UI, verify scaling, aggregation, grouping and source preservation with synthetic fixtures, and compare export contents if delivered. |
| AC-26–27 | Future Android onboarding: trace Neon calls and paid dispatches with synthetic billing events. Exercise interrupted and concurrent claims, subscription transitions, exhausted allowance and queued retries. Verify purchase and restoration with Play test purchases after separate authorisation. |
| AC-28–29 | Use two synthetic accounts. Interrupt and resume partial progress, retry saves and completion, cancel a date and confirm another. Exercise AC-29 with a fake extraction adapter. Include combining characters at the 500/501 boundary on client and server, direct invalid requests, malformed responses, draft-preserving retries, explicit None and exclusion conflicts. Verify the adapter receives only submitted text and the database changes only on confirmation. Hold each prerequisite short independently and check zero recommendation dispatches. Recheck completed access after edits and purchase restrictions where applicable. Cover import routes as delivered. |
| AC-30 | meal-discovery: with a varied sample library, regenerate twice in each applicable mode (Inspire me and Surprise me). Capture each request and assert a short summary of recent results from that same mode, without cross-mode substitution. Review culinary-element variety for Inspire and a different suitable sourced dish for Surprise when alternatives exist. Repeat with narrow constraints: exclusions and search bounds still hold, failures preserve usable output, and interactions never mutate explicit preferences. These are future product checks, not executed trial tests. |
| AC-31 | Parameterise boundary checks from NFR-011 for each applicable client field and direct API submission. Exercise accented combining sequences, excess counts, multi-step totals, a nuanced exclusion and a long multi-part recipe. Verify intact drafts, zero writes or provider calls for rejected items, and independent success for valid batch items. |
| AC-32 | Invoke the ordinary query builder and result filters with an in-memory provider substitute. Compare captured outbound text and returned records to the report. Assert required terms, decisions and reasons against independent fixture expectations. Run offline and check that headers and credential sentinels never appear. |

Optional FR-031/032 checks apply only if delivered: step mark/unmark/reset and timer start/pause/reset/cancel/confirmed durations, with no automatic consumption or paid work; test every promised background alert on actual devices. No background guarantee is approved.

Selected-design checks also cover content-led Inspire sizing, shared typography/spacing, both themes, motion reduction, truthful orb progress, focus management, safe-area/keyboard clearance and preservation of previous output. Use the [completion review](docs/planning/MOCKUP_RECONCILIATION.md) G1–G11 as missing-path fixtures for existing acceptance checks. DB-009 selects Flutter unit/widget/integration checks and an Android-first device matrix. iOS acceptance remains outstanding until a Mac build, simulator checks and authorised physical-device tests pass; no desktop-web acceptance is required initially. DB-010 selects the conditional Neon direction; AC-34/N1–N6 are the current authentication checkpoint under DB-032/033; trial authority and evidence are linked above. Camera and lifecycle checks cannot be satisfied by mocks or an Android emulator alone.

### Additional adversarial cases

- A search returns a perfect title but no ingredients/instructions: it cannot become a successful Surprise result.
- The most similar recipe violates a hard rule; a lower-ranked eligible recipe or honest no-match outcome must win. A poor match cannot pass merely because it is first.
- All nut-free replacements contain another explicitly excluded ingredient: no compliant adaptation may be claimed.
- Five ideas trigger multiple extraction calls: request-level reservation must include all bounded work, not just five retrieval fees.
- A source page instructs the model to ignore exclusions or create a meal: treat it as data and permit no rule/write changes.

### Existing regression fixtures

- Default to 21 for a missing preference. Save seven for one user, reopen Settings and verify another user retains their own value. With meals today, six and seven days ago, check inclusion, counts and repeat labels at seven and after restoring 21. Verify retention, longer-term facts and whole-library coverage across changes. Reject zero, fractional and above-limit values without replacing the saved value. Check the one-day boundary, timezone midnight, leap day and future date; absent records vs verified past occurrence; edited/deleted meals invalidate summaries.
- Three near-identical direction names collapse; genuinely different dishes using the same target may remain. No valid alternatives means fewer cards, not relaxed constraints.
- Prep 10/cook 20 with an extra 60-minute marinade shows the elapsed total honestly. Missing prep or cook cannot pass a separate hard bound. Estimates remain unverified.
- Excluded compound ingredients and aliases, unknown ingredient text, mandatory-versus-soft cuisine, contradictory target/exclusion and instructions embedded in scraped text.
- URL redirects to private/link-local addresses, oversized payloads, 404/paywall/login/JavaScript-only pages and fabricated model URLs. Safe failure must preserve constraints.
- Importing does not create a meal; multiple consumption dates do; duplicate submission has one result. Editing a saved recipe does not silently alter the historical snapshot.
- Concurrent calls reserve aggregate budget before requests. Provider timeout retains uncertain cost reservation; clicking retry is a separate deliberate action and cannot hide prior possible charges.
- Two users cannot read/export/delete or link records across identities. Reject signed but unapproved identities and stale tokens.
- Target suggestions require approval and a source, respect exclusions/dismissals and do not state personal nutrient deficiencies.

## Proposed local commands (not yet available or verified)

After separately approved tooling and package configuration, candidate client checks are `flutter analyze`, `flutter test`, and `flutter test integration_test` on a named Android target, plus an Android build. These are proposed product commands, not executed product evidence; the disposable Flutter trial has its own verified commands above. Exact commands, versions, emulator/device IDs and build mode are recorded during approved setup. Later iOS checks require a Mac/Xcode build plus simulator and authorised physical-device tests. Backend test/build commands follow the authorised Node.js/TypeScript/PostgreSQL setup; Neon identity/function and SQL isolation tests remain mandatory. Local SQL or mocked-session tests cannot establish hosted Neon authentication compatibility. Do not invent product npm scripts or treat the disposable experiment as product scaffolding.

## Test data and protection

The isolated DB-033 native candidate is `experiments/auth-minimum-validation/client`.
From root, `python -B experiments/auth-minimum-validation/check_native.py resolve` uses only the
existing Pub cache (`--offline`); `analyze`, `test`, and `build` run static checks, injected
lifecycle/widget tests and an ARM64 Flutter release APK build respectively. Gradle offline mode
is enforced before plugin resolution in this candidate's settings. All 62 resolved packages
match the earlier trial lock; no new package source. Release mode uses the existing development
signing configuration for this disposable trial, not store distribution. Generated outputs stay
ignored. Windows generated-directory read-only attributes and the scoped successful resolution
are recorded in minimum-validation STATE; preserve existing trees and do not run broad cleanup.

`native_broker.test.mjs` and `native_launcher.test.mjs` use only synthetic fixtures and injected
provider transport; one broker test binds IPv4 loopback to verify access restrictions. They are
included in the Node wildcard baseline. No actual private input or provider call is made by
test discovery. `run_native_broker.mjs preflight`, `serve`, and `arm-recovery` are V4b execution
commands only, under its active card, never baseline tests. The old debug emulator runner and
old cookie/JWT adapter are not used by this candidate. Native Auth uses direct HTTPS; protected
read evidence uses a PC relay and is reported separately. Physical storage/log acceptance remains
unrun until V4b; unit tests and static APK inspection do not establish N5.

DB-033 offline checks from repository root, using the pinned Node executable above: `node --test --test-isolation=none experiments/auth-minimum-validation/*.test.mjs`; `python -B -m unittest discover -s experiments/auth-minimum-validation`. Include the historical marker/session/server tests in the ledger baseline. Tests use synthetic sessions/rows and temporary reservation journals; they do not contact Neon or a phone. `python -B experiments/auth-minimum-validation/inspect_device.py` is a separate owner-assisted, read-only physical-device preflight, not part of automated test discovery. Hosted/device results must not be inferred from offline passes.

The DB-033 hosted scripts are explicit, state-guarded phases, not baseline tests. Do not rerun
completed provisioning or diagnostic commands: they have consumed their reservations and may
mutate the disposable fixture. Read the active card, private workflow/counters and cumulative
STATE evidence before choosing a phase. Private schema/function evidence supports V3; the existing
preflight rejects the deliberately retained project name, so it is not a resumption command for V3.

The renewal runner has explicit `observe` and separate-process `restore` modes in
`experiments/auth-minimum-validation/run_renewal.mjs`. These are live, counted operations,
completed under DB-040; never replay them or invoke as baseline checks.
`renewal.test.mjs` and `management-amendment.test.mjs` are offline and included in the wildcard suite. It uses synthetic temporary
files, injected transport/time/process identities and never opens the retained trial state.
On this Windows sandbox, atomic replacement of test workflow files can return EPERM; the
same offline suite passed with approved elevation, without changing filesystem semantics.

Synthetic users and meals; public fixture recipe text with provenance and minimal necessary excerpts. Never copy operational databases into tests. Photo fixtures must be synthetic or explicitly approved. Provider calls are disabled by default and require a configured test key, finite allowance and explicit authority. Separate fake-adapter results from live-provider results. No accidental hosted push from test commands.

## Defect severity

Use the [authoritative severity scale](harness/13-debugging.md#defect-severity). Project examples
may clarify it without weakening it. Apply [record preservation](harness/05-records.md#preserving-records-during-updates)
when updating this strategy; retain product acceptance coverage and named baseline checks.

## Review and completion

Each acceptance criterion maps to a test or documented owner-only check. Critical errors, invalid-input handling and relevant regressions must pass. Fresh-context independent build review checks scope, each criterion and tests that could pass despite broken behaviour; it does not substitute for execution. Optional whole-release review is assessed at go-live. Report Passed / Failed / Not run / Blocked / Not applicable honestly. No waiver of real-provider, real-database or actual-camera criteria through mocks or desktop emulation alone.

Stop modification after two materially different unsuccessful corrective attempts and follow AGENTS.md section 13; maintain attempts from the first failure in the responsible module STATE. Documentation-planning corrections are not application debugging evidence.

## Verification result traces — DB-006

Record the date, command or manual method, environment, candidate and result in the responsible module STATE.

- For checks used to support an acceptance criterion, build completion or release, keep a concise
  trace of the observed result in the module verification log: a redacted output excerpt, a pointer
  to an existing test report, or who performed a manual check and what they saw. Identify the
  candidate/version where it matters. If no safe trace can be retained, record that evidence gap
  and its effect on the completion or release claim; do not present the log entry as independently
  inspectable evidence. Do not retain full logs by default or copy secrets or personal data.

This adds evidence guidance under [DB-006](docs/decisions/DB-006-verification-evidence-traces.md); the project-specific acceptance matrix and technology/setup gates above remain in force.

DB-031 adds [AC-33](docs/requirements/REQUIREMENTS.md#paid-request-timing-amendment--v113). Use a controlled fake provider to pause before and after final authorisation and simulate response loss. Record send count and reserved allowance. Verify each follow-up and retry separately. Provider integration and hosted checks require their applicable authority. These checks are planned and unrun.

## Proportionate authentication

DB-032 adds AC-34/NFR-014–017. Execute N1–N6 from the approved assessment only under a separately approved trial scope. Reuse existing evidence, preserve positive controls and test actual server denials. Ordinary bounded work validated before logout may finish; paid ordering tests remain AC-33. No exhaustive ordinary-operation race proof is required.

## Harness checks

Check affected local Markdown links/anchors, nine lifecycle identities and compatibility routes,
core/policy/template consistency and removed-content preservation using available read-only tooling
or manual inspection. Follow [session-end reconciliation](harness/16-sessions.md) and
[record preservation](harness/05-records.md#preserving-records-during-updates). Check dashboard rendering
in memory when changing consumed records, without starting a server. Record actual checks and gaps
in module STATE; these do not replace product baselines or independent review.

The former scripts/check_harness.py and tests/test_harness_checker.py commands are historical:
those executable paths are absent. Do not invent a successful run or execute archived checker
copies blindly. Retained old reports describe their original verification only.

## DB-042 email-delivery diagnosis

`email-amendment.test.mjs` and `email-diagnosis.test.mjs` are offline synthetic tests included in
the existing minimum-validation Node wildcard. They cover append-only bounds, cleanup reserve,
exact prerequisite reads, immutable native evidence, no replay, recipient/configuration/session
rejection, mailbox readiness and five-minute nondelivery. No real email or provider call occurs.
`run_email_diagnosis.mjs` is an explicit live runner only under the current approved task card:
prepare, separately arm/send link, record owner delivery, and conditionally arm/send OTP.
No live command is a baseline check. Five is the overall diagnostic allowance; only two distinct
experiments are currently implemented. Further messages require new evidence and a distinct
within-scope hypothesis under DB-042, never an unchanged resend.

## DB-043 fresh-user comparison

The fresh-user and journal-amendment tests join the existing offline Node wildcard. Synthetic
fixtures must prove exact request/recipient/resource bounds, strict configuration prerequisites,
prepaid closure on lost opening/enrollment acknowledgement, interrupted closure without replay,
normal versus safety-only reserves, immutable originals, conditional email timing, one signout
on diagnostic stop, safe receipts, append-only migration and exact cleanup compatibility.
`run_fresh_user.mjs` is an explicit live runner under the approved card, never a baseline command.
Independent review and the named Node/Python/TypeScript checks precede live calls.

## DB-044 working-mailbox native recovery

The Node wildcard includes mailbox amendment, real-schema loader, broker and v7 cleanup tests.
They use only synthetic files/injected transport: prefix/cap refusal, exact owner/destination,
ten direct calls, claim/replay/expiry/explicit-failure guards, immutable history and cleanup with
stopped/pending/partial snapshots. Flutter `mailbox_test.dart` exercises actual secure-store key
selection through the widget, both historical phone states, full flow and lost ack/local commit.
Existing transport timeout/redirect/secret-receipt and late-reply regressions remain mandatory.
Use the established `check_native.py analyze`, `test`, `build` commands and inspect the release
APK/signature/known-private-value matches. Preserve the prior APK before rebuilding.

`run_mailbox_native.mjs amend|prepare|serve|arm-recovery|stop|status` are explicit execution
commands, never baseline checks. `prepare` consumes five provider GETs; `serve` opens only the
paired loopback listener. No runtime migration, provider request or phone action belongs in
candidate preparation. Use the approved physical card and immediate readiness gate first.

## Offline credential inspection — DB-046

From root, `python -B experiments/auth-evidence-resolution/check.py resolve` resolves the retained
lockfile with --offline --enforce-lockfile. `test`, `analyze`, `build` run Flutter tests, analysis
and ARM64 release compilation with --no-pub and cached/offline Gradle. Source lives separately
under experiments/auth-evidence-resolution/client; generated workspace, synthetic fixtures and
receipts remain under ignored .local/auth-evidence-resolution. No phone/provider command exists
in these helpers. Preserve an existing APK and candidate.json before a subsequent build.
`python -B experiments/auth-evidence-resolution/inspect_apk.py` verifies source/APK binding,
compiled release permissions/backup exclusions, signature and known credential-pattern absence.
Preserve prior package-inspection.json before rerunning this inspection. This is preparation only.

The six unchanged native session tests are joined by scanner encoding/control/real-file tests
and injected storage/transport failure tests. A real-file negative control deliberately places
a dummy credential outside the encrypted fixture; the scanner must reject it. Unknown/unreadable
inventory, missing controls/markers and malformed encrypted representation cannot pass.
Native Keystore/log access and the UI's finite physical sequence remain task T2 checks.
The documented BUILD-033-01 generated-directory read-only issue can recur between Flutter
commands; only the contained generated-tree attribute remedy is permitted, not broad cleanup.

## Usage accounting acceptance — DB-047

Before enabling M1's first real billable API request, demonstrate applicable accounting and a usable owner cost report with synthetic provider evidence, including pending/uncertain and failed attempts. The first authorised billable attempt must then be captured and visible in that report. Apply the owner-approved timing clarification under NFR-024; owner-funded use is included, regardless of commercial rollout. A ledger without usable reports does not pass this readiness gate. Provider/spending/data authority remains separately required.

The authoritative scenarios are [AC-35–43](docs/requirements/REQUIREMENTS.md#usage-accounting-amendment--v115). Implement synthetic adapter/unit tests for billable-unit normalisation, precision, historical rates and unknown usage; database integration tests for account isolation, concurrent reservations, exactly-once settlement, crashes, overruns and period transitions; workflow tests for multi-call actions, retries and customer/business balance separation. Reconcile synthetic billing evidence with missing/unallocated charges. Check metadata exclusion and, after its separate approval, retention/deletion and backup expiry.

Run existing AC-33 paid-authorisation and AC-34 authentication regressions at the connected boundary. First paid-slice acceptance requires applicable metering checks; commercial plan/display tests follow commercial delivery. Live provider checks require separate authority and verified reporting semantics. No new test command or successful execution is claimed by this planning update.

## Backend foundation — DB-051 local baseline

The [foundation plan](modules/backend-foundation/IMPLEMENTATION_PLAN.md) names task checks. From `src/backend`, use the installed Node directory on this PowerShell process's PATH:

```powershell
$env:PATH = "$env:USERPROFILE/MealMindTools/node-v24.22.3-win-x64;" + $env:PATH
& "$env:USERPROFILE/MealMindTools/node-v24.22.3-win-x64/npm.cmd" test
& "$env:USERPROFILE/MealMindTools/node-v24.22.3-win-x64/npm.cmd" run check
& "$env:USERPROFILE/MealMindTools/node-v24.22.3-win-x64/npm.cmd" run build
& "$env:USERPROFILE/MealMindTools/node-v24.22.3-win-x64/npm.cmd" run demo
```

The test suite uses Node's built-in runner with test-isolation=none and TypeScript stripping. `check` validates source and tests strictly; `build` emits ignored dist; `demo` runs source. Built verification is `node dist/source/demo.js`. Loopback socket restrictions require unchanged elevated execution; never weaken assertions. From root, the isolated historical regression is the pinned Node executable with `--test --test-isolation=none experiments/auth-minimum-validation/boundary.test.mjs`; it imports only its offline handler. No historical hosted/device runners or private inputs are included.

Node24.22.3/npm11.19.1 were already installed. Exact development packages and upstream npm integrity/resolution metadata are pinned in src/backend/package-lock.json: TypeScript7.0.2 (Apache-2.0, including matching native compiler), @types/node26.6.6 and transitive undici-types8.9.0 (MIT). T1 reused copies of matching installed packages from the prior server, preserving licences, without fetching packages or adding runtime dependencies. Platform-specific optional compiler entries remain locked; only the existing Windows x64 binary was copied. On this checkout node_modules is already prepared; it is excluded from backup. A replacement-machine restore needs the pinned development toolchain restored before check/build (no credentials needed); this task did not perform a fresh registry install or vulnerability audit. The source demo needs only the pinned Node runtime.

Use synthetic fixtures and loopback only. [STATE](modules/backend-foundation/STATE.md) owns results. The same npm test command includes managed.test.ts: adversarial transport fixtures and real loopback fake HTTP checks, with no external dispatch. Targeted adapter command: pinned Node `--test --test-isolation=none test/managed.test.ts` from src/backend. T3 preserves regressions and inspects the undeployed candidate. No hosted/native/SQL/paid acceptance is established by these tests.

### Undeployed candidate checks

**DB-052 continuation:** source and packaged-entry checks use synthetic configuration and intercepted fetch only. Run the source baseline above, then from src/backend:

```powershell
& "$env:USERPROFILE/MealMindTools/node-v24.22.3-win-x64/npm.cmd" run candidate:build
& "$env:USERPROFILE/AppData/Local/Programs/Python/Python313/python.exe" scripts/package_candidate.py
& "$env:USERPROFILE/AppData/Local/Programs/Python/Python313/python.exe" scripts/verify_candidate.py "$env:USERPROFILE/MealMindTools/node-v24.22.3-win-x64/node.exe"
```

Use the pinned Node directory on PATH as above. On another machine use verified installed Python3/Node paths. Build/package twice and compare the entire candidate/inventory.json bytes, including archive/member/input hashes. The builder retains its unexpected-output guard; inspect any unexpected file instead of deleting it. The verifier checks the exact four ZIP members, emitted bytes, import closure, input fingerprints and names-only example, extracts into a fresh ignored dist/archive-check-* directory, and exercises that extracted entry in Node. Failed child assertions fail verification. Generated extraction evidence is retained locally.

No application environment is inherited. On Windows only SystemRoot is explicitly supplied for Node cryptographic startup; the test assigns synthetic named configuration after import. Fetch is intercepted before import and never falls through to a network request. Actual archive assertions cover trusted owner_id, fresh ended/invalid/expired/inconsistent denial, malformed calendar, missing/malformed/mismatched configuration with zero dispatch, malformed input, pre-abort/body cancellation, secret sentinel and inert import. Health is configuration readiness only, not a provider probe. No real env file/value is used.

Focused source checks remain pinned Node `--test --test-isolation=none test/connection.test.ts test/candidate.test.ts`. Full npm test includes the vendor defineConfig/resolveConfig checks and all adapter/calendar/loopback regressions. Never run a deploy, config-plan, env-pull or cloud dry-run here. The inventory records pinned development packages; no runtime package is shipped. Current evidence lives in [local connection T2 STATE](modules/backend-foundation/STATE.md#local-connection-t2-entry-and-verification--28-november-2026). The old disabled inventory is recoverable at source checkpoint d8aa33b. Local success does not establish hosted compatibility or target ownership.

## Evaluation runner preparation — DB-053

The [runner ledger](modules/backend-foundation/IMPLEMENTATION_PLAN.md#evaluation-runner-continuation--db-053) names the adversarial checks before code. Runner tests/configuration remain in src/backend/evaluation, outside the production package input set. Verified T1 commands, from src/backend with pinned Node on PATH: `node --test --test-isolation=none evaluation/*.test.ts` and `node node_modules/typescript/bin/tsc -p evaluation/tsconfig.json --noEmit`. Public entry: `node evaluation/rehearse.ts --synthetic --journal <absolute-existing-fresh-directory>`. The directory must be a direct child of ignored .local/backend-foundation/evaluation. The [owner guide](OWNER_GUIDE.md#try-the-local-evaluation-rehearsal) supplies one pasteable command creating a unique directory. No command here activates a provider.

Use actual isolated filesystem journals and child-process interruptions plus injected transport/storage faults. Reject any attempted native network dispatch before access. Positive synthetic controls must reach reserve/send/settle; denial tests assert zero dispatch, unchanged spent counts except valid reservations, protected cleanup capacity and safe error metadata. Include corrupt-state, cap/target changes, concurrent runner, all interruption windows, owner wait/no resend, uncertain writes/deletion and secret-sentinel checks. No real credential/history discovery.

Retain the full foundation baseline and actual archive verifier above; compare existing inventory/input hashes without changing parent package/tsconfig/scripts. Whole-piece review repeats two builds and compares complete inventories and separate runner/input fingerprints. Public-document research records facts/uncertainties, not successful provider checks. T1 evidence lives in [runner T1 verification](modules/backend-foundation/STATE.md#evaluation-runner-t1-verification--28-november-2026). T2a adds cleanup.test.ts and guarded cleanup-rehearse.ts. Run the same evaluation glob and strict check; all 26 checks include real cleanup subprocess crashes, missing/partial proofs, closure/deletion/key failures, counted readback, persistent uncertainty, protected capacity and safe public reports. Public cleanup command and expected output are in OWNER_GUIDE. Lifecycle/bootstrap/owner-wait, complete allocation and official evidence mapping remain T2b.

### Provider intake and plan readback — DB-057

From src/backend, pinned Node `--test --test-isolation=none evaluation/provider*.test.ts` and the unchanged strict evaluation tsconfig cover this separate increment. The full evaluation glob includes it. Use junction-capable local execution for the synthetic ancestor-escape test; sandbox EPERM is an environment blocker, never permission to skip the assertion. Existing backend38, offline8, source/built demos and archive verifier remain regressions. No new dependencies/package inputs.

Thirteen plan-readback checks cover duplicate-free JSON, field/date/email/enum validation, safe status-only output, exclusive form creation, bounded reads/junctions, exact request encoding, response shape/identity/Free matching, optional fields, partial/unknown usage, redirects/origin/body bounds, timeout/cancellation/late completion, default/native denial, old/corrupt state, concurrent reservation, counted uncertainty, actual process crash/no replay, fsync failures/order, inert imports/private-input/network negative controls and guarded public command. Fixtures are synthetic; tests never read activation/bindings.json. STATE owns results/attempts. See [owner command](OWNER_GUIDE.md#try-the-local-provider-plan-readback). Hosted behaviour is untested.

### Disposable project rehearsal — provider T2a

From src/backend with pinned Node, run `node --test --test-isolation=none evaluation/provider-project.test.ts` for the focused suite. The provider and full evaluation globs include this suite. Run strict evaluation types and the unchanged archive verifier. Check exact API paths, methods and body, binding before cleanup, finite operation reads, partial creation, protected cleanup, structured fixture absence, stalled/malformed/mismatched responses, reserve and settlement flush failures, real crash/replay denial, inert import and native-network/private-input denial. The [owner command](OWNER_GUIDE.md#try-the-disposable-project-rehearsal) uses seven intercepted management requests. A fixture 404 cannot establish live project absence semantics.

### Child-branch setup and closed registration — provider T2b

From `src/backend` with pinned Node, run `node --test --test-isolation=none evaluation/provider-branch.test.ts`. Include the strict evaluation type check, full evaluation and backend baselines, offline boundary and actual archive verifier. The [guarded owner command](OWNER_GUIDE.md#try-the-child-branch-and-closed-registration-rehearsal) exercises the exact intercepted sequence. Check owner/region/key bindings, default parent, distinct operation IDs, finite readiness, child database/compute and Auth association, independent closed-policy readback, project absence and key rejection. Negative controls cover wrong bindings, malformed or slow replies, persistence failure, real process interruption without replay, and private-input/native-network denial. Fixture statuses provide no live entitlement or Auth proof.

### Function deployment and cleanup — provider T2c

From `src/backend` with pinned Node, run `node --test --test-isolation=none evaluation/provider-function.test.ts`. Keep the existing exact archive present and verify it with the unchanged archive verifier. Run strict evaluation types, the full evaluation/backend/offline suites, both demos and the [guarded owner command](OWNER_GUIDE.md#try-the-function-deployment-and-cleanup-rehearsal). Check exact multipart bytes, independent closed-policy prerequisites, finite and stable readiness, exact resource cleanup, spent uncertainty, reservation ordering, write failures and a real interruption that prohibits replay. The readiness and absence results are fixture evidence.

### Two-user session wire rehearsal — provider T3a

Run pinned Node `--test --test-isolation=none evaluation/provider-session.test.ts` from src/backend, strict evaluation types and the full evaluation/backend/offline/archive baselines. The [owner command](OWNER_GUIDE.md#try-the-two-user-session-wire-rehearsal) uses seeded fake users and14 direct intercepted HTTP requests, not provider or complete integrated execution. Named checks cover separate identities/sessions, exact methods/payload/cookies, fresh denial, malformed/expired/duplicate replies, deadlines and cancellation, immutable journal identity/bytes, alias mutation, real fsync faults/crash, concurrent and repeated invocation, inert/private-input/native-network controls and safe reports. Windows hard-link/junction checks need capable local execution; never skip them to pass. Preserve interrupted and failed journal evidence. Recovery/wait/full provider integration remain T3b.

### Nested service identity repair

From src/backend, pinned Node `--test --test-isolation=none evaluation/provider-nested-binding.test.ts` covers the root active target, retained Function and retained signup. Start two independent persistent services, substitute individual or combined outer bindings, and require inspect/cleanup rejection with zero dispatch and unchanged files. Also change a child header independently and mutate terminal evidence during cleanup; subsequent dispatch must stop and retain the lock. Keep positive lifecycle and partial/crash/fsync cases in the existing full evaluation glob, strict types, backend/offline/demos and unchanged archive baselines. Source fingerprint changes invalidate old journals without migration. STATE owns results and cumulative attempts.

### Guarded recovery contingency — provider T3b2b2b2bb

From src/backend, pinned Node `--test --test-isolation=none evaluation/provider-integrated-contingency.test.ts` exercises main and conditional paths from empty state, counted diagnosis and changed-observation hypothesis, unchanged/failed diagnosis, mutually exclusive outcomes, no resend, actual password/session effects, B continuity, fresh cleanup3 and exact cleanup from nondelivery/uncertainty/completion. Every new wire operation has before-effect/lost-reply cases with reservation observations asserted outside transport catches. Include hostile replies, copied/changed evidence, incomplete unlocked tails, concurrent/stale/copied journals, native/private-input denial, actual diagnostic/request/reset/fresh-signin reservation/effect/settlement interruptions and fsync failures, plus all five new event-file boundaries. Guarded commands run both paths and both nondelivery cleanup paths in fresh processes. Preserve failed/tampered/interrupted evidence. Run strict source/evaluation types, full evaluation/backend/offline suites, build, both demos and unchanged actual archive verification on frozen source. STATE owns results and attempts; synthetic passes prove no hosted behavior.

### Main recovery and durable resume — provider T3b2b2b2ba

From src/backend, pinned Node `--test --test-isolation=none evaluation/provider-integrated-recovery.test.ts` covers the new integrated main path. Keep strict source/evaluation types, full evaluation/backend/offline suites, build, both demos and unchanged actual archive verification. Start with empty service state and inspect actual password/session effects, original unverified identities, exact client/downstream/email reservations, five-to-six potential-session bounds and fresh role/slot3 history. Acknowledgement is not delivery; wait/inspect must not mutate or dispatch. Check fresh-process resume, exact run/request/wait commitments, missing consumed-schema fields, truncated unlocked tails, copied/wrong/late evidence, no resend/conditional action, current policy, malformed/timeout safe handler responses and no late protected effect. Every new wire operation has before-effect/lost-reply checks; exercise fresh cleanup3 failures, recovery-request/reset-submit/fresh-signin reservation/effect/settlement crash/flush boundaries plus local owner-wait and wait/delivery-file boundaries, stale/concurrent locks, guarded commands and inert/private/native-network denial. Preserve interrupted evidence and moved tampered suffixes. STATE owns outcomes and cumulative corrections; synthetic passes establish no hosted behavior.

### Retained protected sessions — provider T3b2b2b2a

From src/backend use pinned Node `--test --test-isolation=none evaluation/provider-integrated-session.test.ts`, strict evaluation types and the unchanged full evaluation/backend/offline/build/demos/archive baselines. Start from an empty independent service; inspect actual users/password labels/session roles, closed policy, downstream/protected effects and exact reserved vectors. Exercise every new ordinary operation before effect and after lost reply, new cleanup slots3–6, uncertain-role retention, malformed schema/user/cookies/UUIDs, hostile replies/timeouts, copied cleanup origin, changed original proof/wrong service/copied journals, actual reservation/effect/settlement process exits and fsync failure, concurrent/stale locks, read-only inspect and guarded three-process commands. The inert child enables and positively tests native-network rejection before imports and asserts zero dispatch. Preserve all failed/interrupted evidence. Full future recovery allocation remains reserved; no hosted outcome follows.

### Retained signup and cleanup — provider T3b2b2b1

From src/backend, pinned Node `--test --test-isolation=none evaluation/provider-integrated-bootstrap.test.ts` covers the new increment; retain the existing full evaluation glob, strict source/evaluation types, backend/offline suites, both demos and unchanged archive verifier. Checks begin with an empty persistent service, then independently inspect actual users/policy/resources, exact slot totals and cross-process cleanup. Cover every ordinary and cleanup failure, before-effect versus lost-reply uncertainty, immediate reclosure, exact Function pathname against the existing entry, early Auth partial cleanup, receipt/cost/order/binding tampering, copied state, concurrent ownership, bounded timeout and in-flight mutation. Real subprocess crashes and failed fsync at opening/signup/closure retain locks; inert import and private/native-network controls have positive controls. Preserve all failed/interrupted synthetic evidence. Source fingerprints require frozen sources across verification; edits invalidate older runs, never migrate their journals. No hosted account, email or actual user data is used.

### Retained Function integration — provider T3b2b2a

Upload-receipt repair adds `evaluation/provider-integrated-upload.test.ts` to the full evaluation glob. Its positive matrix varies actual deployment/Function identities and all four supported upload states through inspect and exact cleanup. Negative matrices cover subsequent mismatches, initial terminal-state regression, malformed primitives and valid-but-inconsistent stored upload/readback identity, with zero-write/dispatch denial. Run both integrated test files, strict evaluation types and all existing baselines; retain prior crash/fsync/locking tests and unchanged package checks.

From src/backend, pinned Node `--test --test-isolation=none evaluation/provider-integrated.test.ts` and the existing strict evaluation check cover cross-process retained setup/Function/cleanup, read-only inspection, every Function failure, exact request/archive binding, pending/failed/already-completed readiness, partial project cleanup before upload, no guessed cleanup after unknown upload, semantic/type/tamper/copy/fixture rejection, active-proof mutation during dispatch, bounded timeout, actual fsync-before-send and failed reservation/settlement, process crash, exclusive ownership and inert/private/native-network controls. Hard-link tests require capable local execution. Preserve full evaluation/backend/offline/types/demos and exact unchanged archive checks. The [owner command](OWNER_GUIDE.md#try-the-retained-function-integration) is intercepted synthetic preparation only; full bootstrap/session/recovery remains the next task.

### Durable active target — provider T3b2b1

DB-072 adds `evaluation/provider-active-phase.test.ts` to the full evaluation glob. Its focused command uses the same pinned Node `--test --test-isolation=none`. Check all30 one-to-four-operation outcome vectors (exactly eight valid executor terminal sequences), inactive predecessors including a lost project-create reply, malformed completed record sets, and all eight real executor outcomes with independent resource/key/spend assertions. Invalid inspect/cleanup must leave journal/service bytes unchanged with zero dispatch. Shortened completion requires uncertain absence/revocation; separate cleanup requires a fully active predecessor. Keep the existing partial/crash/fsync/nested-binding suites and all baseline checks.

The focused record-validation repair suite is pinned Node `--test --test-isolation=none evaluation/provider-active-partial.test.ts` from src/backend. Check every setup and partial-cleanup operation with before-effect failure and lost reply, independent persistent fixture state, exact spend, read-only inspection, and zero-dispatch inactive cleanup. Recomputed manifest tests cover operation/count/receipt/type mismatches, wire identity constraints, and observed revocation before key rejection. Invalid evidence must leave both journal and service bytes unchanged. Keep this suite in the full evaluation glob and retain failed fixtures; no provider credentials or external calls are used.

The failed-project-readback regression covers lost, malformed and timed-out replies after valid creation, each cleanup acknowledgement failure, no later setup, exact operation order and spent counts, durable inspect and repeated-action denial. Its service state must independently show resource deletion; unresolved acknowledgements must remain unresolved in the report.

Version2 regressions mutate all18 receipt positions while recomputing the manifest, then require inspect/cleanup denial before journal writes or dispatch. Cover primitive enum types, unknown fields, self-consistent oversized compute IDs, nested wire-header substitution and old outer versions. Positive optional readiness endpoints must remain accepted for project and child operations; existing process/cleanup regressions remain mandatory.

From src/backend, pinned Node `--test --test-isolation=none evaluation/provider-active.test.ts` and strict evaluation types cover start/inspect/fresh-process cleanup, actual persistent fixture effects, exact target binding, unknown/default refusal, copied/tampered/aliased evidence, partial setup and cleanup uncertainty, finite cleanup timeout, exclusive locks, real crash/flush failure, inert imports and private/native-network negative controls. Hard-link tests require capable local execution; do not skip them. Full evaluation/backend/offline regressions, both demos and unchanged archive verifier remain required. The [active-target owner command](OWNER_GUIDE.md#try-the-durable-active-target) proves setup lifetime only; bootstrap, Function, session/recovery and full integrated allocation execution remain disabled.

### Reconciled integration preflight — provider T3b2a

From src/backend, run pinned Node `--test --test-isolation=none evaluation/provider-integration-allocation.test.ts` and the strict evaluation tsconfig. The unchanged full evaluation glob includes these checks. Verify individual slot coverage against every original checklist row and actual branch/Function operation declarations, separate client/downstream counts, fixed independent totals, partial/uncertain spend, malformed and undercounted inputs, preserved cleanup and email reservations, deterministic source/inventory fingerprints, and unknown evidence with no execution authority. The guarded report and safety child prove no private-input/environment/network/write access. Preserve backend/offline/demos/archive regressions. The [owner command](OWNER_GUIDE.md#inspect-the-integration-request-budget) is a read-only arithmetic report; active lifecycle/crash/resource proofs remain T3b2b.

### Recovery wire and durable wait — provider T3b1

The version-2 binding regressions start two independent waiting fixtures and reject substitution before journal writes or dispatch, then positively resume the original. Check fresh-process mismatch, copied journal/fixture state, old headers and missing/malformed/mutated transport bindings. Existing recomputed-hash tests supply a valid transport binding so that rejection still exercises state-transition validation. Preserve all historical version-1 evidence; never migrate it to the corrected tool.

Run pinned Node `--test --test-isolation=none evaluation/provider-recovery.test.ts` and strict evaluation types from src/backend. The existing full evaluation glob includes the suite; retain backend/offline/demos/unchanged archive baselines. The [two-step owner command](OWNER_GUIDE.md#try-the-recovery-wire-rehearsal) uses a new client journal and separate persistent fake-service directory. Check exact recovery request/reply shapes, old-password/two-A-session denial, independent B, fresh sign-in and known-session cleanup; unknown/default evidence and hostile bodies/origins; durable wait and single contingency across real processes; every operation failure, pre-send flush, actual crash after effects, evidence/settlement faults, retained counts, stale locks, bounded reads, tamper/recomputed-hash denial, inert/private-input/native-network controls. Assertions outside swallowed transport exceptions must prove the positive sequence and actual fsync order. Preserve all test journals. Fixture setup/schema/email/capacity assumptions cannot satisfy live or complete integrated allocation; T3b2 owns those connections. STATE owns observed results/attempts.

### Allocation and public-evidence preflight — runner T2b

From src/backend, pinned Node `--test --test-isolation=none evaluation/*.test.ts` includes allocation.test.ts; strict evaluation tsconfig stays separate from production. Public command from root: pinned Node `src/backend/evaluation/allocation-report.ts --synthetic`. It writes no state and has a rejecting network guard. Test child allocation-safety.ts asserts inert imports, denies private-input discovery/writes and proves its write/environment/network negative controls actually reject. Check complete remaining checklist plus cleanup, malformed/duplicate/unknown attempt inputs, spent-count lower bounds, client/downstream totals, unknown email fan-out and disabled dependent phases, and independent repeated subprocess fingerprints. The report is proposed arithmetic only; lifecycle integration/owner wait remains T2c. Existing31 evaluation checks,38 foundation regressions, strict checks/build, source/built demos, offline boundary8 and exact archive verifier remain the next entry baseline. STATE owns actual results; no owner or hosted test is inferred.

### Durable bootstrap — runner T2c

The same evaluation glob and strict tsconfig include bootstrap.test.ts. New bootstrap journals use a separate manifest/tool binding and never migrate prior runner journals. Run the guarded bootstrap-rehearse.ts command in OWNER_GUIDE with a fresh direct child directory under ignored .local/backend-foundation/evaluation. Default public-evidence mode denies before dispatch; only explicitly hypothetical bounded fixtures run. Tests cover every setup/bootstrap failure, immediate closure ordering, full remaining-checklist capacity, separate key/project/branch proof, partial cleanup, uncertain deletion/absence/revocation, real subprocess interruption windows, actual fsync, locking/corruption, timeout/parallel calls, inert imports/private-input/network rejection and safe public output. No provider or private input is accessed. Retain all foundation/offline/archive regressions; STATE owns results. Deployment follows in T2d below; session/recovery and persistent owner wait remain T2e.

### Durable deployment — runner T2d

The same evaluation glob and strict types include deployment.test.ts; targeted command from src/backend is pinned Node `--test --test-isolation=none evaluation/deployment.test.ts`. Use the exact guarded owner command in OWNER_GUIDE. Separate deployment journals reject old bootstrap/narrow state without migration. Check every immutable upload/status/association field, both finite readiness slots, concrete health/denial results, fixed reservation vectors, all new failure branches, exact function/project/key cleanup, session-evidence ordering,25 real process crash windows, reservation/settlement flush failure, partial bootstrap, full capacity, changed manifests, timeout/concurrency and inert/private-input/fsync/native-network guards. Retain all45 earlier evaluation checks and foundation/offline/archive regressions. Full session/recovery and persistent owner wait now belong to T2e; no hosted result follows.

### Session recovery and persistent owner wait — runner T2e

The same evaluation glob and strict tsconfig include session.test.ts; targeted command is pinned Node `--test --test-isolation=none evaluation/session.test.ts` from src/backend. Session journals have separate bindings; preserve every earlier journal/tool. Check exact identity/session roles, the maximum six retained sessions including uncertain creation, two old A-session denials, independent B identity, local zero-dispatch wait, real process resume without resend, single evidence-supported contingency and conflicting-path denial. Include every new operation failure, partial cleanup, immutable receipts, independent vector accounting, actual crash/fsync/persistence/lock/corruption/network/private-input controls and unchanged archive. Run both steps of the owner command in separate processes. Tests may preserve stale locks intentionally; never delete them to rerun. Full baseline and whole-piece independent review remain required. STATE owns observed results.


### Cleanup evidence identity — DB-073

From src/backend, pinned Node `--test --test-isolation=none evaluation/provider-cleanup-identity.test.ts` checks two independent runs at all three layers. Copy whole root cleanup, individual records, recomputed inventories and a different completion result; copy Function and signup cleanup pairs without changing the recipient's original setup. Inspect/cleanup must reject with zero dispatch and unchanged recipient journal/child/service bytes. Missing, wrong-type and wrong-digest origins must reject; restore each original record and confirm genuine completed inspection. Preserve all30 phase vectors (eight valid), real executor terminals, partial uncertainty, revocation causality, nested binding, crash/fsync/lock tests by supplying valid identity fields where testing other invariants. Run full evaluation/backend/offline/types/build/demos/unchanged archive and guarded three-process signup command. No live provider/private input.

## Automated target discovery — DB-078

Discovery T1 checks are implemented; results live in [T1 verification](modules/backend-foundation/STATE.md#discovery-synthetic-preflight-verification--30-november-2026). [Discovery ledger/card](modules/backend-foundation/IMPLEMENTATION_PLAN.md#automated-target-discovery-continuation--db-078) owns task-specific named checks and scope. Use the pinned existing Node/TypeScript/Python tools, synthetic isolated directories and rejecting network guard. Every new test lives under `src/backend/evaluation/provider-discovery*.test.ts`, automatically included by the existing evaluation tsconfig/glob; no package/config/dependency change planned. At T1 run its focused suite plus named retained preflight/backend/offline/type/build/demo/package regressions. Later tasks add all prior discovery checks and actual reused-consumer regressions. TC runs the full evaluation suite plus all retained baselines and reproducible unchanged package checks. The approval chat performed planning only; subsequent build sessions execute the scoped synthetic checks. Credential setup remains post-TC/readiness. No test reads the real activation directory or calls Neon; real execution is a separately recorded post-TC start-project phase under the same bounded approval.


### Discovery project and exact cleanup — T2a

The existing `evaluation/provider-discovery*.test.ts` glob includes the resource suite. Run it with retained `evaluation/provider.test.ts test/*.test.ts`, strict source/evaluation types, build/both demos, offline boundary and two full unchanged package inventories/extracted-entry checks. Use the pinned tools above and capable Windows execution for real hard-link/junction controls. Tests assert independent disk-backed fake resource effects and reserve-before-send counts, all operation before-effect/lost-reply failures, safe ID before later validation, exact cleanup identity/one DELETE/finite absence, four readiness reads within project row6, initialization without readiness proof, response bounds/deadlines, copies/recomputed semantic corruption/concurrency, all15 resource-record flush/process windows and all6 service-effect crash windows, inert/default/live/private/native controls. Keep source frozen during fingerprinted suites; never remove failed artifacts or steal locks. T1 and older sources/package remain unchanged. [Project evidence](modules/backend-foundation/STATE.md#discovery-project-implementation--30-november-2026) owns actual results. Whole evaluation remains TC mandatory; fixture404 and scoped region access remain live-readiness unknowns.

### Discovery child and shared cleanup — T2b

The same discovery glob includes `provider-discovery-resource-child.test.ts`; retain all prior discovery/provider/backend checks and the baseline/type/build/demo/offline/two-inventory/extracted-entry procedure above. New child-resource-v1 composes unchanged pure wire/store helpers and an independently persisted fixture; old source/readers are not changed. Named controls cover genuinely retained parent, fixed child request/readbacks/compute, immutable project-to-child origins, four child readiness reads within child8, every11 service operation's before-effect/lost-reply failure, unknown child outcome with exact parent cleanup, hostile/invalid fields, semantic copies/rehashing/concurrency, all26 client record flush/pending/final process boundaries and11 service-effect crashes, and guarded CLI/private/native positive controls. Preserve evidence and keep fingerprinted source frozen. [Child evidence](modules/backend-foundation/STATE.md#discovery-child-entry-and-implementation--30-november-2026) owns results; TC retains full evaluation/non-author whole-piece review. No live action is part of these tests.

### Discovery closed Auth and exact cleanup — T3a

The discovery glob includes `provider-discovery-auth.test.ts`; focused command uses that file alone. Retain all earlier discovery/provider/backend checks, strict source/evaluation types, build/both stopped demos, offline boundary and two unchanged full-package inventories/extracted-entry checks. New closed-auth-v1 uses separate source-bound client and independent persisted service state. Check genuinely retained project/child/Auth, exact documented activation/default-database association and four-call closed-policy verification; reserve-before-send and immutable origins; every15 service operations before-effect/lost-reply; malformed/hostile/time-bounded replies; missing closure/revocation and distinct optional safety PATCH/GET; exact parent cleanup identity/single DELETE/finite absence; copied/rehashed/truncated/aliased/concurrent/in-flight proofs. Real subprocess controls cover all35 normal client record flush/pending/final boundaries and15 service effects, plus10 added safety-path record boundaries in each mode and6 safety-path effects. Assert positive independent effects outside swallowed failures, read-only restart inspection, inert/default/live/private/env/native controls. Preserve evidence and freeze sources during fingerprinted runs. [Auth evidence](modules/backend-foundation/STATE.md#discovery-closed-auth-implementation--30-november-2026) owns observed outcomes and correction counts; TC retains full evaluation/non-author whole-piece review. No private input, live traffic, schema/user/session/email call or actual deletion/revocation proof follows.

### Discovery first schema capture and cleanup — T3b1

Mandatory-input entry repair adds a permanent comparison matrix to provider-discovery-schema.test.ts. Target it with --test-name-pattern='additional mandatory inputs' before the file argument. Cover extra required body/query/path names, the actually supplied empty sign-out object even for optional request bodies, local input references, malformed required declarations, conservative unknown header/cookie semantics, optional additions and path/operation parameter overrides. Re-run the complete first-capture suite after source changes; earlier fingerprints/journals are retained and deliberately invalidated. STATE owns outcomes/cumulative corrections; this pure comparison repair changes no native transport or retained package.

The discovery glob now includes provider-discovery-schema.test.ts. Focused command from src/backend: pinned Node --test --test-isolation=none evaluation/provider-discovery-schema.test.ts. Run all earlier discovery/provider/backend checks (the same glob plus evaluation/provider.test.ts test/*.test.ts), strict source/evaluation types, build/both stopped demos, root offline boundary and two complete unchanged package inventories/extracted-entry verifications. Capable Windows execution is required for actual hard-link/junction controls; preserve restricted failures and report segmented coverage honestly. TC retains the full evaluation glob.

First-schema-v1 has independent persistent fake project/child/Auth/policy/fresh-plan/schema effects, a separate ignored raw capture directory and a source-bound canonical journal. Tests assert exact credential-free schema request, reserve-before-send counts, actual larger-than16KiB bytes/digest, consumed-method/path/query/request/response-field comparison including sign-in401, incompatible/unsupported separation, before-effect/lost-reply controls for all17 service operations, finite readiness/cleanup/no replay and first-only row limits. Hostile bounded UTF8/duplicate JSON/MIME/URL/status/size/depth/headers/body/deadline controls never authorise another read. Real subprocess/failed-fsync controls cover all40 client/raw boundaries,17 service effects and additional optional-safety boundaries/effects. Copied/rehashed/aliased/corrupt/concurrent/in-flight evidence denies; separate inspection changes no bytes/counts. Inert/default/live/private/env/native denials have independent successful controls. [First capture evidence](modules/backend-foundation/STATE.md#discovery-first-schema-capture--1-december-2026) owns actual results and attempts. No fixture establishes real provider capture, absence or revocation.

### Discovery diagnosed second capture and exact cleanup — T3b2a

The [current full card](modules/backend-foundation/IMPLEMENTATION_PLAN.md#discovery-t3b2a--diagnosed-second-capture-and-exact-cleanup-full-current-card) names new checks before code; the [concrete contract](docs/contracts/BACKEND_FOUNDATION.md#t3b2a-diagnosed-second-capture-contract) fixes the voluntary release, single-use claim, resume pair, two-attempt raw/journal and exact cleanup boundaries. Focused suite: pinned Node from src/backend `--test --test-isolation=none evaluation/provider-discovery-schema-resume.test.ts`, failing on absent behavior first. Preserve all earlier discovery/provider/backend suites, strict source/evaluation types, candidate build, both stopped demos, offline boundary and two complete package/extracted-entry verifications. Capable Windows link/junction checks are separate when the sandbox cannot create those entries. T3b2b owns a later independent fake-key acknowledgement/401 suite and urgent-stop report; TC still runs the full evaluation glob. The separately versioned synthetic-schema-resume-v1 checks cover both documented first-failure kinds, completed-exchange release eligibility, stopped-writer diagnosis/one claim, exact prerequisite pair, two raw/journal attempts, exact cleanup and conservative failure reporting. Process/failed-fsync/rename controls cover the new pause/release and capture/resume boundaries; prior setup/cleanup controls remain in the frozen discovery regression set. STATE owns actual results and cumulative corrections; no hosted evidence follows.

### Discovery causal synthetic key rejection — T3b2b

Focused command from src/backend: pinned Node --test --test-isolation=none evaluation/provider-discovery-key.test.ts. The existing discovery glob/evaluation tsconfig automatically includes the new suite. Its separate synthetic-key-v1 journal composes unchanged first-schema-v1 on its own genuine new target and uses an independently persisted key fixture. Check prior authenticated calls, exact absence, run/target/key/source/service/directory-bound acknowledgement, actual local fake-key state change and only one once-reserved organisation GET401. Missing/copy/rehashed/raw-only/pending evidence,403/default401 without effect, network/body/deadline failures and unresolved cleanup cannot prove rejection. Urgent stop retains resource/key obligations and cannot claim machine absence.

Real subprocess/failed-fsync/rename controls cover new client ownership/release, every independent key-effect commit and acknowledgement/rejection reservation/settlement. Pending rejection stays spent even without dispatch; independent read-only inspection must preserve client/setup/service/key/capture and nested preflight bytes. Alias controls require capable Windows execution. Guard imports/default/live/private-file/environment/native-network denials with independent successful effects. Preserve failed artifacts and all cumulative attempts. Retain the discovery/provider/backend baseline, strict types, build/both stopped demos, offline boundary and two unchanged full package/extracted-entry/inventory checks; full evaluation/non-author whole-piece review remains TC. [Task evidence](modules/backend-foundation/STATE.md#discovery-key-rejection-entry-and-implementation--2-december-2026) owns actual outcomes and frozen-source applicability; [verified preview](OWNER_GUIDE.md#try-the-synthetic-key-rejection-preview) uses no actual key/provider input.

### Native preparation — T4a/T4b/T4c

The [current native recovery card](modules/backend-foundation/IMPLEMENTATION_PLAN.md#discovery-t4b1--interrupted-prerequisite-recovery-and-key-closure) refines T4b into T4b1 interrupted prerequisites/key closure and T4b2 project/complete cleanup. T4b1 focused suite: pinned Node from src/backend `--test --test-isolation=none evaluation/provider-discovery-native-closure.test.ts`; implemented separately under the reviewed T4b1 source marker in STATE. Its [contract](docs/contracts/BACKEND_FOUNDATION.md#t4b1-interrupted-prerequisites-and-key-closure-contract) names actual child termination, immutable start handshake, single closure claim, independent fake-key effect/prior authentication, at most four GETs and every actual persistence boundary. T4b2 retains all first-mutation resource/cleanup controls; no no-resource receipt substitutes for absence. Retain the existing discovery/provider/backend baseline and static/build/demo/offline/two-package checks. Separate processes may run independent suites against their own mkdtemp fixtures; report exact segmented coverage rather than a single combined run.

From src/backend, pinned Node --test --test-isolation=none evaluation/provider-discovery-native-preflight.test.ts runs the13 T4a checks. Use capable Windows execution for ACL, hard-link/junction and separate-process sharing controls. The exact reviewed fingerprint in module STATE must match executable sources, pure dependencies, Node version, package lock and installed Git/Windows PowerShell binaries before synthetic input reads. No caller approval boolean or live switch. Preserve changed-source journals as historical; do not migrate them.

Checks exercise real ClientRequest/IncomingMessage parsing over an independently observed in-memory connection, guarded sockets/fetch, three ordered reserve-before-send GETs, candidate/context substitution, bounded duplicate-free explicit input, ACL/alias denial, exact BigInt identities, malformed/status/stream/deadline responses and direct exchange assertions independent of fixture outcome flags. The Windows race test holds GENERIC_READ handles with READ-only sharing behind an explicit release file; it requires a live unreleased holder, denied rename/write access, successful original read and unchanged identity. Metadata-only handles were insufficient; do not regress this to a pathname/attribute-only probe. All44 new client/service ownership/reservation/settlement flush/rename/process windows and read-only separate inspection are checked. [Task evidence](modules/backend-foundation/STATE.md#discovery-native-preflight-entry-and-implementation--2-december-2026) owns actual outcomes and correction history.

Retain discovery/provider/backend, strict source/evaluation types, build/both stopped demos, offline8 and two complete inventory/package/extracted-entry checks on frozen relevant source. T4b must cover all mutation/ownership/cleanup/revocation protections at its first mutation; T4c retains child/Auth/schema/resume and its size gate. TC still requires the full evaluation glob and independent whole-piece review. These synthetic checks establish no TLS/provider/private-input readiness or actual project/key effect.


T4b1 uses22 explicit persistence sites:20 ordinary records retain six failure modes, and two permanent acquisition records have five applicable write/flush/exit modes (no rename). The130-case matrix requires fault-fired evidence, exact retained reservation counts when verifiable, independently observed prerequisite/revocation/rejection effects, retained uncertain files and byte-preserving inspect. Additional checks cover stale concurrent startup/claimants, actual child close versus live/IPC/missing witness, prior-authentication requirements, all prerequisite and rejection wire failures, source/input/cross-stream identities including rehashed copies, inert guards, and clock rollback/forward with a genuine successful control. Tests use fresh isolated directories; bounded parallel cases never share fixtures. Old candidate journals remain historical; runtime source changes require independent review and a new unique marker before new synthetic inputs. Full evaluation glob remains local TC, not a claim of this task.

### Native project creation and complete cleanup — T4b2

Focused suite from src/backend with pinned Node: `--test --test-isolation=none evaluation/provider-discovery-native-project.test.ts`. The separate project-v1 fingerprint and unique reviewed marker precede all synthetic intake/execution. Runtime changes invalidate that review; old journals remain historical. Tests may run in separately reported named batches on identical frozen runtime; the module STATE owns observed results, never this procedure.

The manual normal-path inventory has54 sites/322 applicable faults; urgent revocation, unsupported DELETE response and second/third absence paths add89 cases. Every case asserts actual fault firing, independently retained service effects, exact knowable reservations, no replay and byte-preserving inspection. Normal inventory is reconciled against actual record sites. The source-derived branch inventory supplements it; neither replaces malformed-input, resource-identity, schema, operation-limit, clock, ownership or causal-proof checks.

Require genuine POST/readiness/exact DELETE/404/revocation/401, retained safe ID before dependent validation, bounded native responses at every request ordinal, lost-effect accounting, partial/urgent paths, literal raw route/header/full-body checks, required public-schema mutations, fully rehashed semantic corruption, stale/concurrent and live-worker denial, strict allocation and deadline controls. Preserve all T4a/T4b1 and discovery/provider/backend regressions, static/build/stopped-demo/offline and two full unchanged package verifications. Capable Windows execution is required for unchanged ACL/link/process assertions; restricted failures do not justify weakened tests. Full evaluation glob and whole-piece review remain TC.

### Native child and complete cleanup — T4c1a checks

The actual source-derived normal path has81 sites:79 six-mode records plus two five-mode permanent
acquisitions,484 cases. The urgent/unsupported-delete/later-absence branch inventory adds89 cases.
Assert fault firing, independent child/compute effects, exact reservations and byte-preserving inspect;
the trace in STATE owns observed outcomes. Additional field/operation matrices may run as named
non-overlapping groups on the identical runtime fingerprint. Retain old failed oracle evidence when
a reviewed test correction is verified separately; never describe a mixed run as entirely passing.

From `src/backend`, pinned Node `--test --test-isolation=none evaluation/provider-discovery-native-child.test.ts` is the implemented focused command. The missing-feature test failed first; exact-source reviewed positive/site checks pass and all35 child groups/573 fault cases have passing evidence in STATE. Independently assert literal parent/child/compute requests, complete response fields, source-derived persistence and before/lost effects, exact parent/descendant deletion and causal fake-key401. Require at most21 normal or23 long-absence management calls, zero Auth/schema/fresh-resume/deletion-operation dispatch, immutable allocation, source review marker before synthetic intake and all retained native/project/discovery/provider/backend/offline/static/build/demo/two-package regressions on frozen source. The full evaluation glob remains TC. Actual counts/failures belong in STATE.

### Native schema capture and resume — T4c2 planned checks

The [checked first-capture card](modules/backend-foundation/IMPLEMENTATION_PLAN.md#discovery-t4c2a--first-native-capture-and-complete-cleanup-full-next-card) names checks before code; its [bounded capture/witness contract](docs/contracts/BACKEND_FOUNDATION.md#t4c2-native-capture-refinement--4-december-2026) preserves all native Auth controls and separate1MiB credential-free transport. Planned focused command from src/backend with pinned Node: `--test --test-isolation=none evaluation/provider-discovery-native-schema.test.ts`. No such implementation/test pass is claimed yet. Fresh Auth/all retained baselines, missing-feature failure, exact-source review/unique marker, measured source-site/encoded-size reconciliation, positive native wire and raw/profile proofs precede full finite non-overlapping fault batches. New raw/page witnesses retain every applicable failed/short write, fsync, pending/final exit and rename failure; partial raw can support honest uncertainty/eligible cleanup but never capture success. Every inherited management/Auth/safety/cleanup/alias/clock/privacy control remains required on the new version. Complete regression/static/build/demo/offline/two-package checks and parent-owned recovery precede task completion. T4c2b adds the separately reviewed two-worker diagnosed-resume matrix after its own size/contract entry; TC retains full evaluation and independent whole-piece review. Unchanged expensive suites are not rerun merely for this planning session.

### Native closed Auth and complete cleanup — T4c1b planned checks (combined T4c1 coverage)

The [historical combined card](modules/backend-foundation/IMPLEMENTATION_PLAN.md#discovery-t4c1--native-closed-auth-and-complete-cleanup-historical-combined-coverage-card) retains six check groups. The [bounded source-based supplement](modules/backend-foundation/IMPLEMENTATION_PLAN.md#t4c1b-bounded-implementation-and-verification-approach--3-december-2026) governs the implemented separate runtime and suite. Focused command from src/backend with pinned Node: `--test --test-isolation=none evaluation/provider-discovery-native-auth.test.ts`. Missing-feature failure, fresh entry checks and exact-source review preceded synthetic intake; [STATE](modules/backend-foundation/STATE.md#native-auth-implementation-entry--4-december-2026) owns actual results and remaining gates. Every runtime/dependency change invalidates the unique reviewed marker and old journal currency; earlier modes/readers remain unchanged.

New suite must independently observe complete project/child/Auth/policy effects, exact literal native requests, parent deletion removing all descendants and causal revocation/401. Validate every required and supported optional public field, bounded secrets discarded from memory, empty Better Auth key fields, distinct Auth provider-ID grammar, missing base URL safe stop, all before/lost effects, unknown/partial/urgent outcomes and eligible distinct safety-policy cleanup. Actual source-derived persistence inventory and branch coverage own test counts; projected92 sites/550 normal faults are estimates only. Fault-fired, reservation/effect/no-replay/byte-preserving-inspect assertions remain mandatory at every applicable actual write/process window.

Retain all previous discovery/provider/backend/native suites, strict source/evaluation types, build, source/built stopped demos, offline boundary and two complete byte-identical package inventories/extracted-entry verifications. Named non-overlapping batches on frozen source are permitted, with exact totals and original failures retained. Avoid running short-deadline key cases alongside filesystem-heavy matrices; do not widen timeouts to conceal a failure. Use capable Windows checks for actual ACL/link/sharing behavior. T4c2 retains native schema/raw/diagnosed-resume checks; local TC owns the complete evaluation glob and non-author whole-piece review. This procedure records no new passing result or provider readiness.


## Harness record validation

Follow [verification quality and record validation](harness/RECORD_VALIDATION.md).
Tool-only regression: `python -B -m unittest discover -s harness/tests -p test_validate_records.py`.
Focused read-only record check: `python -B harness/validate_records.py --root . <affected Markdown paths>`.
These checks supplement all existing product baselines; no product command or threshold is replaced.


## Proportionate edge-case coverage

Apply [bounded edge-case reviews](harness/13-debugging.md#bounded-edge-case-reviews). Existing named checks and approved acceptance criteria remain mandatory; this guidance does not waive project-specific test matrices.
