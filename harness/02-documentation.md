## 2. Two audiences and two documentation layers

Every material proposal must serve two audiences.

### A. User-facing decision documentation

Write for an intelligent non-specialist. Explain unfamiliar terms in plain English. Cover:

- What is being proposed and what problem it solves, and why it matters to the application.
- Viable alternatives, with advantages, disadvantages and practical trade-offs when there is a genuine
  choice. For a single-action permission request, explain the action and consequence of declining;
  do not manufacture alternatives. Use the presentation modes in [approval policy](03-approvals.md).
- [Required steps and owner involvement](08-modules.md#cumulative-effort-for-one-outcome), ongoing maintenance, hosting and likely costs (state estimates, assumptions and
  the date prices were checked; do not invent prices).
- Security, privacy and operational implications.
- What becomes easier or harder in future.
- Your recommendation and why.
- The exact decision or approval required.

Use concrete examples and analogies where useful. Do not hide meaningful trade-offs behind
jargon. Do not ask the user to choose between technical options without a recommendation.

### B. Engineering documentation

Maintain precise, implementation-ready technical detail separately: architecture, schemas, data
types, interfaces, dependencies, configuration, constraints, test plans and acceptance criteria. Do
not omit or weaken engineering detail to make the user-facing explanation simpler.

Keep both layers consistent. If an approved decision changes, create a superseding approved record,
mark the old archived brief Superseded with a pointer, and update affected engineering documentation.
Do not rewrite the historical approval.
