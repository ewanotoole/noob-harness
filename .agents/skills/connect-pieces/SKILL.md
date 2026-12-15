---
name: connect-pieces
description: Connect completed application parts and verify their interfaces and joint behaviour. Pass implementation to build-next; use go-live for release and maintenance-check for maintenance.
---

# Connect Pieces

The rules in `AGENTS.md` apply. This skill owns connection readiness and verification; `build-next`
owns the shared implementation, testing, review and checkpoint procedure.

## When to use

Use when finished parts need connecting or their compatibility needs checking. Integrate ready
boundaries progressively; unrelated unfinished work need not be complete. This skill does not deploy.

## Procedure

1. Load session context under `AGENTS.md` section 16. Inspect Git and preserve existing changes.
   Read the relevant module specifications, states, architecture and contracts. Identify ready
   dependencies, the intended end-to-end outcome and any missing boundary agreement.
   Apply section 9's operational-use/data protection before direct checks as well as implementation;
   local use counts even if the application was never formally released.
2. Check input/output names and types, validation, errors, authentication, data ownership,
   configuration, compatibility and relevant retry/timeout behaviour. In Lite, require a short
   contract only where modules exchange data. Log mismatches rather than silently changing contracts.
3. Prepare a connection plan with affected modules, shared files, acceptance criteria, boundary and
   regression tests, risks and recovery. Apply [who decides](../../../harness/10-autonomy.md#who-decides).
   Obtain missing approval for breaking contracts, changes to data meaning or ownership,
   destructive migrations or any other trigger. A connection within
   the approved plan is not automatically a new feature; a changed requirement uses the appropriate
   change entry skill.
4. If code or configuration changes are needed, prepare the internal handoff in
   `templates/IMPLEMENTATION_PLAN.md`: request type **Connection**, return to **connect-pieces**.
   Invoke `build-next` from its request check, then resume this skill with the recorded result.
   For a distinct defect, use `fix-bug` with this skill as the return destination. Do not maintain a
   second build procedure here.
5. Inspect the returned evidence for every connected boundary and relevant end-to-end path. If
   checking existing connections needs no implementation, run the applicable safe checks directly
   and record actual results in the relevant module `STATE.md`. Follow section 13 if blocked.
6. Update records and the owner guide where affected; checkpoint any changes under section 12.
   Report what is connected, what remains isolated, failures and limitations, and how the owner can
   try it. State availability separately from connection success.
7. Put the single next action in `STATUS.md`. When the agreed release scope is ready, recommend
   `go-live`. Returning here from `build-next` never authorises deployment or marks the release done.
   At a substantial work boundary, include section 4's fresh-chat guidance with the
   next skill. For repeated debugging failures, follow section 13; handoffs never reset attempts.

## Completion

The intended boundaries have evidence of compatible behaviour, relevant tests pass, changes meet
the shared Definition of Done, and the owner has a plain-English report. Connection success is not
a claim that unrelated milestones are complete or that the application is live.
