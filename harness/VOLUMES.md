# Sustainable module evidence

New projects use this workflow at setup. Record the default in project settings before first use. This maintenance repository stays legacy. Existing installations need their own approved preview, named modules, recovery and opt-in before adoption.

## Normal closeout

The accountable writer performs this step during authorised manual and Auto Build closeout.
No background process or owner filing. Readers never rotate. Keep [record preservation](05-records.md#preserving-records-during-updates)
and all earlier review, stop, safety and recovery requirements. A threshold grants no permission.

1. Check the current module's adoption, the latest Git baseline, clean checkpoint or preserved
   working edits, actual installation, original deadlines and exclusive ownership. Preserve the
   original tree. Verify applicable recovery before switching. Check the [milestone guard](MILESTONE_REVIEW.md)
   and established evidence, including earlier attempts, before selecting sections.
2. For an adopted module, measure current bytes plus the pending append before writing. At or
   above 1 MiB run the preview below. Also reassess at a newly closed eligible section if prior
   growth left a capacity issue. Skip unchanged repeated assessments. If no earlier volume
   exists, use `--adopt` only within recorded authority. New projects create their first volume
   on demand. Legacy projects can preview without switching.
3. Work in an isolated single-link copy with verified tracked bytes and reviewed edits.
   A fresh reviewer must verify complete closed sections for initial migration. On later
   rotations reuse the reviewed method and current closure evidence. Keep the current result,
   previous result, latest review, original deadlines, active trials, attempts, approvals,
   mixed or ambiguous sections and any unresolved dependency in place. Never select by age alone.
   Verify every inbound citation, heading suffix, reference, fingerprint and consumer.
4. The writer supplies the independently established closed anchors and exact hashes from the
   preview. Automatically stage the eligible set without another owner prompt. Review the diff,
   every exclusion and old-to-new target. The helper packs towards 512 KiB active, starts a
   new numbered part before crossing 1 MiB and rejects unsafe input. If no eligible work remains,
   report why and remaining headroom once. At 1.5 MiB require a capacity plan. Hold dependent
   progression before losing mandatory coverage at 2 MiB. Preserve urgent evidence and safety.
5. Require exact reconstruction, reader parity, valid links, original outstanding obligations
   and shorter active reading. Recheck current path safety, source hashes, Git revision and holds.
   Install all verified files as a single reviewed change set under one writer, new volumes and
   manifests first, active STATE last. Keep affected files byte-stable in Git including on Windows
   (add `modules/NAME/STATE.md -text` before adoption and verify line endings). Confirm the
   recovered checkout agrees. No dispatch from a partial update. Keep the normal backup schedule.

## Commands

From the root, substitute a public module name, full source commit, filing month and forecast
append size. The preview lists byte offsets, safe anchors, exact hashes and exclusion reasons.
Only in a separate candidate without Git metadata, repeat with one `--closed ANCHOR=SHA256`
per verified leaf section and `--stage-isolated`. Without the staging flag this is read-only.

```text
python -B harness/rotate_state.py NAME FULL_COMMIT YYYY-MM --incoming BYTES
python -B harness/rotate_state.py NAME FULL_COMMIT YYYY-MM --incoming BYTES --closed ANCHOR=SHA256 --stage-isolated
python -B harness/validate_records.py --root . modules/NAME/STATE.md
python -B harness/milestone_review_guard.py M0
```

For future newly written, uncited non-event results on an already adopted module, include
`--direct ANCHOR` after a repository-wide reference check. This leaves only a reconstruction
slot. Cite the returned permanent destination on sealing. Never use it for a historical anchor,
an event or an existing reference. Keep the compatibility heading whenever uncertain.

Use the actual milestone and all applicable known IDs. The writer verifies semantic eligibility.
Use unique simple ASCII headings for future evidence. Exclude unsupported Markdown, cross-section
reference definitions, code resembling links or headings, ambiguous duplicates and nested sections
unless compatibility is independently established. The helper handles inline fragments only.
Review any text changes outside genuine links and reject the candidate if found.

## Reading and recovery

Keep one compact marker at the start of adopted STATE. Each `STATE-sealed-NNNNNN-YYYY-MM.md`
has a versioned JSON inventory binding module, source commit, original hashes, section lengths,
link edit offsets and previous inventory digest. Never edit sealed records. Append corrections
in STATE and cite the original result. Use direct volume links for new citations. Keep older
anchors and their Original evidence links intact. Plans, approvals and legacy histories remain
in their original homes. The active index continues to identify duties by subject.

The guard reconstructs the canonical logical STATE for event identity, including historical
cutoffs, exceptions, counts and reviews. Use this same stream for backup counting. Git checkouts
also compare against committed sealed blobs. A standalone export needs independent verification
against its original inventory. Hashes cannot authenticate malicious replacement of all history.
Do not import permissions from another installation.

On any failure stop the affected operation. Preserve all changes. Compare the last verified
baseline, inventory and later edits. In a separate copy `state_volumes.load(module_folder)[0]`
returns the reconstructed bytes for a valid layout. For damaged history recover the exact prior
volumes first. Compare all later evidence and run the same checks before a corrective commit.
Use the last verified multi-volume reader if a single file would be unsafe. No reset, deletion,
blind retry, new upload authority or release.
