# Keep project records manageable as projects grow

**Change request DB-082 · Choice · 15 December 2026 · Approved A · Document maintenance**

## 1. What changes for you?

**Impact on your experience** — New projects get a short current record and a way to keep older evidence accessible. For example, after a year of builds, the agent can start with today’s unresolved issue and still follow an old test link. Existing projects choose when to migrate.

## 2. Why now?

The largest local maintenance record is only about 75 KB. The problem is future growth in projects using the starter. The current milestone checker expects all events in one active file per module. Changing that rule and its readers needs approval under section 10 item 11.

## 3. Recommendation — A. Manage growth automatically

Build the readers and prove migration on fictional projects. New projects start with the updated layout. Existing projects stay unchanged until their owner approves a preview of what would move. This repository’s maintenance records stay where they are.

At an ordinary save point, the agent checks the size of the current record. At 1 MiB it moves eligible older evidence towards a 512 KiB working file. If too much is still active, it explains what must stay. It never deletes history to hit a target.

## 4. Your options

| Choice | When the record grows again |
|---|---|
| **A. Automatic management (recommended)** | The agent checks and files eligible evidence during normal work. Requires maintaining the new reader. |
| **B. Preview only** | Build a read-only report showing what could move and why. Files stay unchanged. Each migration needs a later decision. |
| **Decline** | Keep today’s compact indexes and manual reviews. The full file continues growing. |

Request changes to revise the proposal before deciding.

## 5. Cost and effort

No new service, dependency or expected charge. Implementation time and future savings are unknown. No scheduled job or routine owner filing. Total storage still grows.

## 6. Risks and reversal

A broken link could hide a past failure. Compare every event, link and open duty before switching. **If this recommendation turns out to be wrong**, stop rotation and restore the previous verified layout while preserving later work. Reversal gets harder as history accumulates.

## 7. How you’ll know it worked

A fictional legacy project works before and after migration. A second automatic rotation preserves its old links and counts. Missing or altered history stops the check.

## 8. What approval authorises

**A** — Local maintenance branch only. Implement reusable tooling, guidance, templates and tests. No real project conversion, public upload, release or change to the current public download.

**B** — Local preview and its tests only. No movement or automatic filing. Existing safety and backup rules apply to either option.

## 9. Technical annex

[Migration, automatic filing, safeguards and rollback](../../modules/document-maintenance/DB-082-record-growth.md) · SHA-256 of UTF-8 with LF endings `515bf1248a399522ac90154ca5440c3993894f46337ddfc5e92469ac510171b4`. The migration and rotation provisions apply only to A. B uses the inventory and preview criteria only.

## 10. Your response

15 December 2026. Application name redacted for distribution privacy.

> I approve Option A for both [application name withheld] and noob-harness. Please go ahead and implement the changes in both, including the migration of existing [application name withheld] records.

Approved local implementation of A within this annex only, including fictional migration tests only in this repository. No publication or new transfer authority.
