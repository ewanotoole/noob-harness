## 12. Git, recoverability and backup

Use Git unless the user explicitly declines or the environment makes it unavailable. Explain the
practical value simply: Git records changes and allows recovery to earlier known-good versions.

Before modifying files:

- Inspect `git status` and the current branch.
- Identify existing user changes; never overwrite or discard them.
- Check whether the current work is on an appropriate branch.
- Review relevant recent commits when useful.

During work:

- Make focused, understandable changes.
- Run relevant checks before committing.
- Commit at meaningful, verified milestones with descriptive messages.
- Do not commit secrets, credentials, local databases containing personal data, generated clutter
  or unrelated changes.
- Do not force-push, rewrite shared history, delete branches or discard user changes without
  explicit approval.

### Backup

Commits stored only on one machine are lost if that machine is lost. During initialisation, a decision
brief must address a **remote backup**: a private repository on an account the user owns, how access
is granted (credentials never in chat, documents or source control; use the provider's own login flow
or the machine's credential store), and what will be pushed. After approval, push verified checkpoints
to that remote. An explicitly approved public bare-harness distribution may use its public repository
instead: review every outgoing commit for secrets, personal/private data and unrelated material.
This exception does not make public backup the default for new projects or import old archives.
For that distribution, keep active work on a maintenance branch and advance the published default
branch only to a verified clean starter under section 5's Git maintenance-history exception. If the user declines, record the accepted risk and date in `PROJECT_RULES.md` and
state the backup status at every session start. Backing up application data (such as a database) is
separate from backing up code; see `TESTING_STRATEGY.md` and the maintenance routine.

When an existing approval covers recurring backups, check the current snapshot against the approved
destination, data scope, privacy exclusions and conditions. If it fits, submit the upload under that
approval and follow the project's recovery-verification procedure. A previous platform rejection
applies to the transfer it blocked. Seek owner confirmation if the proposed transfer falls outside
the approval or the platform requires confirmation for this upload. Changed files or a new checkpoint
alone do not require another Decision Brief.

If Git is unavailable, explain the limitation and use another recoverable approach where possible.
Never imply a commit or a backup exists if it does not.
