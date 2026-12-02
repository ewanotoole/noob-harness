# Decision Brief — Public Git email privacy
DB-027 | Change request | Permission request | 2026-12-02 | Approved

## 1. Decision required
Use GitHub no-reply email for author/committer metadata on unpublished migration commits. AGENTS section 10 item 5 applies to rewriting local history.
## 2. Why now
Public upload review found configured email metadata. DB-026 excluded history rewriting, so this narrowly reviewed amendment is required. No code has been uploaded.
## 3. Recommendation
Replace only author and committer email metadata with the authenticated ewanotoole account's GitHub no-reply address. Preserve names, timestamps, messages, file trees and graph structure. Keep original history intact in the locked original folder. Apply only to the new noob-harness repository, and configure its future commits with that no-reply email.
## 4. Alternative
Publish existing name/email, which exposes the configured email in public Git history. Owner selected the recommended privacy option.
## 5. Costs and responsibilities
No cost, service or additional credential. Existing approved public destination ewanotoole/noob-harness. Author names remain; email uses GitHub's no-reply format.
## 6. Risks and reversibility
Commit hashes change. Original commits remain recoverable in the original local repository. No remote commits exist, so no force push is needed. If wrong, recover original local history before publication; public copies cannot reliably be recalled.
## 7. How you'll know it worked
All outgoing commit author/committer emails use the authenticated GitHub no-reply address; tree hashes and parent graph are preserved. No raw configured email appears in outgoing commit metadata.
## 8. Scope
Only email metadata rewrite on unpublished migration commits in noob-harness and local future author-email configuration. No content rewriting, unrelated repositories, deletion of original history or force push.
## 9. Request and approval
Presented question: The unpublished migration commits contain your configured Git author name and email. May I replace only their author/committer email metadata with your GitHub no-reply address before public upload, retaining the originals in the locked coding-harness folder? This needs explicit permission because DB-026 excludes history rewriting.
Owner reply, verbatim: Use GitHub no-reply email (recommended)
Understanding: approves exactly the recommendation and boundaries above. No secret or raw configured email recorded.
