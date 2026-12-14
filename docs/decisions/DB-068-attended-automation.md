# DB-068 - Proportionate test automation

Approved change request, 14 December 2026, section 10(11).

1. Apply the reviewed amendment to the rules for planning and reviewing tests.
2. Existing guidance allows manual recovery but can leave automation unquestioned when a helper fails.
3. Prefer safe, authorised manual steps for occasional attended administration. Compare automation costs and benefits before building or repairing helpers.
4. Keeping the general guidance alone leaves that comparison implicit.
5. One local documentation and verification pass. No spending, extra forms or routine owner tasks.
6. Manual error could compromise safety. Preserve required evidence and safeguards. If this recommendation turns out to be wrong, reverse the policy edits from Git while retaining this decision and results.
7. How you'll know it worked — an attended cleanup failure prompts a manual comparison, while a test of automated recovery still requires evidence of that behaviour.
8. Sections 8 and 13 and milestone review only, with supporting records. No new permission to delete, change a trial, interrupt Auto Build, transfer data or release.

## Owner response

> Make the harness amendments to noob harness and mealmind

No redactions. The explicit direction applies the reviewed rule in both repositories within these limits.
