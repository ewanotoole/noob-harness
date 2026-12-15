# Check harness compatibility

Use this at the existing closeout for changes to harness rules, skills, tools or templates.
Do not run it for ordinary product edits. The reusable source owns shared numbering.
For a coordinated amendment use one version and release title in both changelogs. Keep
Auto Build's own version unless orchestration changes. Preserve historical numbering.
A local adoption lag stays explicit in the installation record until verified.

## Before and after an amendment

1. Check the current version, local baseline, prior adaptations and original Git state.
   Use the normal approval and recovery rules. A comparison grants no authority to edit,
   upload or import settings. Use the installed trusted checker, never run a peer's code.
2. From each authorised root or separate candidate, use Python 3.12+ with bytecode disabled.
   Compare both ways for paired updates. Use only explicitly identified peer folders.

```text
python -B harness/compatibility.py
python -B harness/compatibility.py --peer "PATH-TO-OTHER-COPY"
```

3. Compare all additions, removals and changed behaviour. Check the three engineering
   methods at their build steps, all skill routes, activation, owner holds, data, recovery,
   review and release rules. Reconcile authority and classify each difference as shared,
   a justified local adaptation, a missing capability or unresolved. Preserve project settings.
   A missing peer permits a local check only. Report the outstanding comparison.
4. Only after reviewing the actual changes, use `--inventory` to print proposed hashes.
   This mode never checks compatibility or writes a file. Update only the reviewed entries
   in `harness/compatibility.json`, with the new version and Auto Build labels. Review that
   diff against Git too. Do not regenerate the baseline blindly to silence a failure.
   The starter's files are the reference. For each approved installed difference include
   the exact starter digest in `adaptations[path].upstream` and its reason. Use null only
   for a reviewed local addition. An omitted starter capability cannot be waived with a
   wildcard. Record the authority in the installation record and preserve earlier decisions.
5. Rerun comparisons, scoped link and regression tests and independent review on the final
   candidates. Include a clean starter export when one is prepared. Check installed bytes
   against the reviewed revisions. Report versions, exceptions and unverified coverage
   in existing maintenance evidence. Hold any alignment claim on drift or incomplete checks.
   Do not block unrelated product work or alter permissions to get matching labels.

## Committed snapshots

For synchronised checkouts run `python -B harness/compatibility.py --committed --peer "PATH-TO-OTHER-COPY"`
from the repository root. This reads the two local Git trees and returns the exact commits.
Review working changes separately. No checkout, fetch or peer code execution. Only use
identified, trusted repositories. A passing committed result does not cover uncommitted edits.

## Reading the result

Exit 0 means the local pins match and, if a peer was supplied, their shared baselines agree.
The listed adaptations are still different. Exit 1 reports drift, unmatched paths or version
differences. Exit 2 means incomplete verification. Verify a clean isolated copy against local
Git and separately preserved edits for synchronised files with multiple links. Never change
outside links or treat a snapshot as proving unchecked live inputs.

The checker hashes public harness files with SHA-256 after normalising CRLF. Coverage includes
the core, setup, orchestration, prompts, dashboard, policies, tests, templates and skill files.
In the three public trees it checks md, py, json, yaml, yml, toml, js, mjs, ts, txt,
ps1, cmd and sh files. Review additions in other formats manually. Hidden files,
private directories, caches, vendor, dist and build outputs are excluded.
It checks current guide and version labels separately. Keep private material outside those
public directories. Product records, private inputs, application code, Git settings and
external references are outside the content comparison. Review project configuration and
installation differences separately. Checksums cannot establish behaviour, automatic skill
discovery, publication, or the trustworthiness of changed pins. No network, application
execution, automatic syncing, background job or separate approval round.
