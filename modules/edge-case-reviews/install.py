from pathlib import Path
import hashlib,json,subprocess
ROOT=Path(__file__).resolve().parents[2]
for root,number in [(ROOT,46),(ROOT.parent/'MealMind',111)]:
    stage=ROOT/'modules/edge-case-reviews/candidates'/root.name
    manifest=json.loads((stage/'manifest.json').read_text())
    for rel,meta in manifest.items():
        assert hashlib.sha256((root/rel).read_bytes()).hexdigest()==meta['before'],rel
    module=root/'modules/edge-case-reviews';module.mkdir(parents=True,exist_ok=True)
    decision=f'DB-{number:03}-bounded-edge-case-reviews.md'
    brief=f'''# Change request — bounded edge-case reviews

Status: Approved, 10 December 2026. Decision: DB-{number:03}.

1. Decision: apply the previously reviewed recommendations to this harness (section 10(11)).
2. Need: correction limits do not bound repeated discovery of speculative failures.
3. Outcome: evidence-based triage, explicit review completion/reopening, non-blocking deferral
   in existing records and proportionate shared handling/testing. No numerical finding cap.
4. Alternative: retain existing guidance; rejected by the explicit implementation request.
5. Cost: local documentation work, no dependencies, services or new expenditure.
6. Risk/reversibility: premature stopping is mitigated by preserving mandatory checks and
   serious-risk obligations. If this recommendation turns out to be wrong, restore the exact
   prior files from the module recovery copy through an approved corrective amendment.
7. Success: both copies contain the same added policy; existing content is byte-preserved;
   scenario review covers speculation, rare catastrophic failures, zero/six findings, missing
   checks, deferral and changed candidates; independent review precedes installation.
8. Authority: harness documentation only; no product work, run resume, release, provider action
   or new backup authority. Existing project settings and holds remain binding.

Owner response (unnecessary personal path redacted):
“Can you implement your recommendations in noob-harness and where its used in [local MealMind path]?”

Interpretation: explicit approval of the reviewed bounded amendment in both named installations.
No duplicate approval requested. Engineering scope: [SPEC](../../modules/edge-case-reviews/SPEC.md).
'''
    dp=root/'docs/decisions'/decision
    assert not dp.exists()
    dp.write_text(brief,encoding='utf-8')
    (module/'SPEC.md').write_text('''# Bounded edge-case reviews

Approved outcome: evidence-based findings, severity plus exposure/impact, review stop/reopen rules,
existing-record deferral and proportionate shared handling/testing. Scope is the five manifested
harness documents, approval/evidence and factual installation pointers; no application changes.
Acceptance: preserve existing bytes; link one authoritative policy from core, completion and testing;
retain mandatory checks/gates and rare serious risks; allow zero findings and report all material
findings; hypotheses do not automatically become defects; no new dependencies or test framework.
Owner check: read the new section in harness/13-debugging.md and follow its links from core/testing.
''',encoding='utf-8')
    (module/'IMPLEMENTATION_PLAN.md').write_text('''# Single-session amendment plan

Origin/return: change-feature; implementation: build-next single-session.
Authority: local archived bounded-edge-case review decision. Criteria: SPEC.md.
Prepare append-only candidates from actual originals, preserve hashes/recovery, obtain non-author
review, then install only manifested paths after rechecking hashes. Verify links and record checker,
scenario semantics and protected bytes. No product runtime or data is affected. Existing preview
and product holds persist. Recovery copies preserve exact original files; no remote coverage claimed.
''',encoding='utf-8')
    recovery=module/'recovery';recovery.mkdir(exist_ok=True)
    for rel in manifest:
        old=(root/rel).read_bytes();p=recovery/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(old)
        assert p.read_bytes()==old
        (root/rel).write_bytes((stage/rel).read_bytes())
        assert (root/rel).read_bytes().startswith(old)
    (module/'manifest.json').write_text(json.dumps(manifest,indent=2))
    for rel in ['PROJECT_RULES.md','STATUS.md']:
        with (root/rel).open('a',encoding='utf-8') as f:
            f.write(f'\n## Bounded edge-case reviews — 10 December 2026\n\n[DB-{number:03}](docs/decisions/{decision}) installs selective harness1.39. [Evidence](modules/edge-case-reviews/STATE.md). Product next action, holds, checks and backup restrictions remain unchanged.\n')
    (module/'STATE.md').write_text('''# Edge-case review amendment evidence

Current obligations: complete independent-review disposition, focused checks and local checkpoint.
Entry: documentation-only work; no operational runtime/data affected. Existing MealMind ROADMAP
edit excluded; no product/run resume. Candidates preserve every original byte as a prefix.
Recovery originals and manifest are local. No old criteria, tests, approvals or history removed.
Compatibility: merge only appended guidance; preserve each installation's core/adaptations and
testing strategy. No template reset. No dependencies, new services or spending.
''',encoding='utf-8')
    print(root.name,'installed selective 1.39; originals verified')
