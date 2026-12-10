# Handover

Fresh project template; no project has been initialised. STATUS.md owns the next action.
Use plan-project when the owner supplies a project idea. No product approval, build,
release, operational installation or backup verification is inherited from this template.
Verify actual files, operational use and recovery arrangements through harness/LOADING.md.
Optional Auto Build controls and current limitations are in ORCHESTRATION_BOLT-ON.md.

## Current harness maintenance — 10 December 2026

Later owner request authorised installation into MealMind, with timing “Wait for the current task to finish, then install”. Installation is complete in MealMind local commit1eb1083 after the observed safe ended-activity pause; its full product task remains unfinished and requires owner resume. [Installation evidence](modules/mealmind-context-installation/STATE.md) owns the reviewed candidate,21 installed tests,15 clean record checks and local recovery. Pre-existing ROADMAP/SETUP_CHECK edits and untracked recovery material remain excluded. No live run interruption/message/resume or upload occurred. STATUS owns the next action; the earlier source-only restriction below describes the completed source build and is extended only by this later bounded request.

The owner accepted [context boundary stop change request DB-047](docs/decisions/DB-047-auto-build-context-stop.md), with checks before implementation and a lower temporary trial threshold; later explicitly asked to do the check and proceed towards implementation. Required feasibility passed before code/rule changes. [Evidence and cumulative history](modules/auto-build-context-stop/STATE.md) owns results; [plan](modules/auto-build-context-stop/IMPLEMENTATION_PLAN.md), [criteria](modules/auto-build-context-stop/SPEC.md) and [report](modules/auto-build-context-stop/REPORT.md) cover the delivered candidate.

This harness repository is now Auto Build 1.20 / harness 1.40, Ready to try locally. Before the first/each next worker launch, the parent marks the received report/confirmation boundary and checks in a separate tool round trip. Response correlation establishes boundary coverage despite the observed one-request reporting lag. At/above the editable 75% PROJECT_RULES percentage, preserve normal closeout and end with the distinct fresh-chat restart card. Invalid/unverified data blocks dispatch. Existing authority, owner holds, unfinished invocations and recovery duties remain binding; no new chat or restart is automatic.

21 synthetic tests passed; record-validator regression ran 20 with one existing skip. Real read-only desktop checks returned ALLOW at normal 75% and STOP at isolated 1%. Independent code/instruction review found no critical/high issue; low findings were fixed and verified. No live Auto Build run or MealMind files changed. Live enforcement remains unverified; a long activity can compact before the next boundary. STATUS owns the optional disposable live-trial next action, which still requires invocation/report/confirmation. No installation into another project or external upload authorised. Local Git recovery only; off-machine backup unverified. Preserve unrelated untracked harness-audit skill. `.local/context-stop-trial` contains a reproducible numeric-only test setting; all lasting evidence is in STATE.
