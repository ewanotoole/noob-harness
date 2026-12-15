# Module Report — [Module / milestone]

> Apply [descriptive identifier guidance](../harness/17-communication.md#descriptive-names-and-identifiers-in-summaries): names and types on first use in each standalone summary. Adjust this link for the saved record location.

> Save as `modules/<module>/REPORT.md` and present it in chat. Plain English, about one page. Detailed
> evidence stays in the module `STATE.md`; link to it rather than copying it. Written when a whole piece of work
> completes (single-session work, or the completion session of a task ledger), not after each build task; task
> results are a short chat summary and live in `STATE.md`.

- **Date:**
- **Build result:** Complete / Complete with limitations / Not complete
- **Availability:** [Use the states in `AGENTS.md` section 9; local completion does not mean live]
- **Where you can try this version:** [Plain-English opening steps or owner-guide link]
- **Existing live version, if different:** [Pointer to `MAINTENANCE.md` or No release yet]
- **Use boundary:** [Preview with safe data / Approved operational installation; local adoption needs go-live handover]

## 1. What now works

[What was tested, what the parent outcome now enables or rules out and which milestone conditions remain. If nothing new is usable, explain why.]

## 2. How you can check this yourself

1. [What to open or run.]
2. [What to do.]
3. [What you should see.]
4. [Something that should fail gracefully, for example invalid input, and what you should see.]

If anything differs from what is described here, tell the agent exactly what you saw.

## 3. What was tested

- **Passed / Failed / Not run / Blocked / Not applicable:** [counts, and every item that is not "Passed"]
- **Independent review:** [Separate review agent / fresh session / structured self-review. Key findings and outcome.]
- **Full evidence:** `modules/<module>/STATE.md`

## 4. What is not done, or has limits

[Known limitations and remaining risks, in plain English.]

## 5. Changes you should know about

- **Routine dependencies added** (name, purpose, licence):
- **Files or behaviour outside this module that changed:**
- **Costs incurred or expected** (within your limits?):

## 6. What happens next

[State any decision needed from the owner. For an update to a released or operationally used application,
say it still needs `go-live` with regression checks and a new Release approval. If returning internally,
identify the calling skill's remaining verification.]

Next action: see `STATUS.md`.

Apply fresh-chat guidance under `AGENTS.md` section 4.
For release work, link the optional whole-release review choice/evidence in the lead module STATE.

## Assurance and remaining verification

- **Verified intended use and evidence limits:** [Actual exposure; no operational claim from a preview]
- **Deferred checks and promotion conditions:** [STATE links with consequence, owner and required-use trigger]
- **Material effort change:** [Estimated versus actual construction/execution, disposition or None]

Apply [assurance before broader use](../harness/09-completion.md#assurance-before-broader-use);
adjust links for the saved report. Mandatory criteria and release gates remain binding.
