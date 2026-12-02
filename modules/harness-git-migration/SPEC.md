# Harness Git migration specification
Authority: [DB-026](../../docs/decisions/DB-026-noob-harness-git-migration.md).
Changed 2026-12-02 under DB-026; previous behavior required external maintenance archives and separate cleanup approval.

## Acceptance criteria
- A1: N.O.O.B Harness name, noob-harness distribution folder and revision 1.21 consistently documented.
- A2: Current policies/skills have no external-archive dependency; old summaries remain honest.
- A3: Completed harness-only records can be cleaned after verified Git preservation under approved maintenance scope; active work, secrets, product records and retry history remain protected.
- A4: Recovery exercise restores a removed maintenance record; interrupted cleanup and missing Git stop safely.
- A5: Default branch returns to neutral reusable starter after completion; version summaries remain.
- A6: Public repository under confirmed owner receives only reviewed safe history; remote commit verified.
- A7: Links, nine entry skills, guide independence and unaffected files preserved; independent review complete.

## Owner check
Read distribution name/version, inspect clean modules and starter records, retrieve history with Git and inspect public repository once uploaded.
