# Structured scenario review — 2026-12-02
Read against clean-harness and records/recovery policies; instruction-level review, not live enforcement tests.
- Established project: refuse in-place cleanup; separate export protects its records/data.
- Missing Git or failed content recovery: removal stops.
- Active work/unresolved obligations: retain records on maintenance branch; default stays at clean checkpoint.
- Interrupted cleanup: reconcile Git and actual paths; apply only remaining manifest entries.
- Source drift: hash comparison stops installation before overwrite.
- Unknown ownership/private ignored files: retain; never force-add to public history.
- Exhausted retry allowance: preserve cumulative record; cleanup does not reset permission.
- Public upload: inspect full outgoing history, not only tip; verify remote before backup claim.
All eight cases have explicit safeguards. Live agent enforcement and novice owner trial not tested.
