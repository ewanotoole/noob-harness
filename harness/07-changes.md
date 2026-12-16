## 7. Change requests

When the user asks for something new or different after the plan is approved (the `add-feature` and
`change-feature` skills run this procedure):

1. **Restate** the request in plain English and confirm it if ambiguous. Log it in the `ROADMAP.md`
   scope-change table, quoting the user's words.
2. **Assess impact**: requirements, modules, contracts, data model, tests, effort, cost, and risk to
   existing behaviour.
3. **Classify**:
   - *Already in scope*: use `build-next` for approved requirements or `fix-bug` to restore agreed
     behaviour. Still check for uncovered triggers in the proposed method.
   - *Contained change*: within the agreed scope, with no approval trigger, other unmet checkpoint
     or material roadmap reorder. Explain effort and cost briefly. Apply [who decides](10-autonomy.md#who-decides).
   - *Material change*: a section 10 trigger (including material experience changes) or material
     roadmap reorder. Use a *Change request* brief for uncovered authority and await approval.
     Honour any other required checkpoint.
   - Module count, internal model edits and compatible contract updates guide impact assessment and
     testing. They alone do not require approval. Check affected readers, shared behaviour and
     migration risks, including any explicit restrictions, before classifying a change as contained.
4. **Record before building**: update `REQUIREMENTS.md` (new or changed IDs), `ROADMAP.md`, the
   affected `SPEC.md` files and test plans. Then implement.
For a routine harness-only update in an application project, apply the
[installation-record exception](05-records.md#harness-installation-records-in-application-projects)
to steps1 and4: record required approval/verification and update the current installation snapshot,
without a product ROADMAP history entry or invented product requirement/module. Actual product
changes and source-harness development keep the ordinary procedure above.

5. Never implement first and document afterwards.
