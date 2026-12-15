# DB-079 — Backup frequency

Approved change request · 15 December 2026 · Section 10 item 11

1. **Decision.** Apply the reviewed backup schedule to this harness at 1.63, Auto Build 1.30.
2. **Reason.** Backing up every substantial session can interrupt a single piece of work repeatedly.
3. **Recommendation.** Keep local checkpoints. Verify a remote backup at whole-piece or milestone completion, substantial standalone delivery or ten closed delivery activities, whichever comes first. Keep earlier safeguards and explicit requests.
4. **Alternatives.** Session backups reduce exposure but interrupt more often. Milestone-only backups can leave long stretches unprotected.
5. **Cost.** No new service or spending. Review all outgoing commits together and verify recovery when due.
6. **Risk.** A lost machine could lose every change since the last verified backup. If this recommendation turns out to be wrong, approve a shorter interval or restore the previous rules from Git.
7. **How you'll know it worked.** Ordinary intermediate tasks stay local below the limit. The tenth activity or earlier completion triggers one verified backup for the same checkpoint.
8. **Authority.** The owner approved the reviewed rule change and associated settings only. Existing transfer permissions, exclusions, required recovery, open obligations and platform review continue. No publication, new destination or independent data recovery claim.

Owner reply

> Please implement these changes to MealMind and noob harness
