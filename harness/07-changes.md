## 7. Change requests

When the user asks for something new or different after the plan is approved (the `add-feature` and
`change-feature` skills run this procedure):

1. **Restate** the request in plain English and confirm it if ambiguous. Log it in the `ROADMAP.md`
   scope-change table, quoting the user's words.
2. **Assess impact**: requirements, modules, contracts, data model, tests, effort, cost, and risk to
   existing behaviour.
3. **Classify**:
   - *Already in scope*: covered by an approved requirement (proceed through `build-next`), or a
     defect (use `fix-bug`).
   - *Contained change*: a new or changed requirement that affects one module and triggers nothing
     in section 10. You may proceed. Tell the user the effect on effort and cost in a sentence or two.
   - *Material change*: it triggers anything in section 10, touches more than one module, changes
     the data model or a contract, or materially reorders the roadmap. Prepare a *Change request*
     brief and wait for approval.
4. **Record before building**: update `REQUIREMENTS.md` (new or changed IDs), `ROADMAP.md`, the
   affected `SPEC.md` files and test plans. Then implement.
For a routine harness-only update in an application project, apply the
[installation-record exception](05-records.md#harness-installation-records-in-application-projects)
to steps1 and4: record required approval/verification and update the current installation snapshot,
without a product ROADMAP history entry or invented product requirement/module. Actual product
changes and source-harness development keep the ordinary procedure above.

5. Never implement first and document afterwards.
