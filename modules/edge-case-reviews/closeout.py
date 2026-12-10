from pathlib import Path
import subprocess,json,hashlib
ROOT=Path(__file__).resolve().parents[2]
for root,num in [(ROOT,46),(ROOT.parent/'MealMind',111)]:
    m=root/'modules/edge-case-reviews'
    for rel in ['STATUS.md','PROJECT_RULES.md']:
        p=root/rel;b=p.read_bytes();marker=b'\n## Bounded edge-case reviews';i=b.index(marker)
        p.write_bytes(b[:i]+b[i:].replace(b'\r\n',b'\n'))
    evidence='''
Verification, 10 December 2026: independent non-author reviewer /root/review approved corrected
candidates. Initial review found a read-only recording conflict; corrected before installation,
then focused re-review passed. Zero unsuccessful corrective attempts. Both installations preserve
all five policy originals byte-for-byte as prefixes, verified before/after installation. Ten
manifest hashes matched. Scenario review passed: speculation vs concrete static evidence, rare
serious risk, zero/six findings, missing checks, non-blocking deferral and changed-candidate review.
Read-only reviews retain no-write boundaries. Mandatory matrices and owner gates remain binding.
Record validator inspected five records per installation, zero findings. Diff checks identified
new CRLF additions in MealMind factual pointers; normalised only those additions. Existing unrelated
ROADMAP line-ending warnings are excluded; its SHA256 remains
8e90091809ba70d69f5eabb56a3d0f31813a38e0bd8da8d0e2452ea86fdb6a4f.
Application tests/live agent behaviour were not run: documentation-only amendment. Static checks
do not establish live compliance or efficiency. No dependencies or product criteria changed.
Current obligations: local Git checkpoint; off-machine coverage of this amendment is unverified.
Existing backup privacy/history gaps persist. No transfer performed or new transfer authority inferred.
MealMind ROADMAP remains untouched; this module records the scoped change request in its place
to preserve the owner's explicitly excluded working edit. Product stop/next action remains current.
'''
    with (m/'STATE.md').open('a',encoding='utf-8',newline='\n') as f:f.write(evidence)
    (m/'REPORT.md').write_text('''# Bounded edge-case reviews installed

Selective harness1.39 now bounds discovery/review as well as failed corrections. Findings require
evidence and credible impact; mandatory checks and rare serious risks remain protected. Lower
priority work uses existing defect records. Shared handling and representative testing are preferred.
Independent static review and focused record checks passed; no live-compliance claim.

## How you can check this yourself

1. Open harness/13-debugging.md, Bounded edge-case reviews.
2. Confirm a hypothetical issue needs evidence, while a demonstrable rare unsafe path still counts.
3. Confirm a clean review stops, six serious findings are all reported, and missing checks block a pass.
4. Confirm existing product checks/holds remain unchanged.

Local installation only. Recovery originals are in this module's recovery directory and prior Git.
No remote backup of this amendment is claimed. Detailed evidence: STATE.md.
''',encoding='utf-8')
    p=root/'DECISION_BRIEF.md'
    p.write_text(f'# Decision Brief\n\n**Status:** No decision pending.\n\n**Last decision recorded:** DB-{num:03} (bounded edge-case reviews, approved).\n\nApproved and rejected briefs are archived in `docs/decisions/`.\n',encoding='utf-8')
    with (root/'HANDOVER.md').open('a',encoding='utf-8',newline='\n') as f:
        f.write('\n## Bounded edge-case review amendment — 10 December 2026\n\nSelective1.39 installed and independently reviewed; modules/edge-case-reviews/STATE.md owns checks and recovery. Existing product stop and next action remain. Local-only coverage; no run resume.\n')
    paths=list(json.loads((m/'manifest.json').read_text()))+['PROJECT_RULES.md','STATUS.md','HANDOVER.md','DECISION_BRIEF.md',f'docs/decisions/DB-{num:03}-bounded-edge-case-reviews.md']+['modules/edge-case-reviews/'+x for x in ['SPEC.md','IMPLEMENTATION_PLAN.md','STATE.md','REPORT.md','manifest.json']]
    subprocess.run(['git','-c','core.whitespace=cr-at-eol','diff','--check','--',*paths],cwd=root,check=True)
    subprocess.run(['git','add','--',*paths],cwd=root,check=True)
    subprocess.run(['git','commit','-m','Add bounded evidence-based edge-case reviews','--',*paths],cwd=root,check=True)
    print(root.name,subprocess.check_output(['git','rev-parse','--short','HEAD'],cwd=root,text=True).strip())
