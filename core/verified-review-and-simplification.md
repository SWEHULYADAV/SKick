# Verified Review and Simplification

## Purpose
Separate defect finding from finding verification and from post-correctness simplification, so review does not become a pile of unverified suspicions or cosmetic changes that hide functional regressions.

## Review pipeline

`DIFF/SPEC -> INDEPENDENT ANGLES -> DEDUPE -> VERIFY FINDINGS -> GAP SWEEP -> FIX -> RETEST -> SIMPLIFY -> RETEST`

## Independent angles
Choose only the angles the change warrants. Common angles are:
- intent/spec and acceptance criteria;
- correctness/edge cases/state transitions;
- security/trust/permissions;
- regression/compatibility/data migration;
- performance/reliability/concurrency;
- architecture/ownership/API boundaries;
- tests/observability/operability.

When subagents or specialist reviewers exist, isolate angles enough to reduce anchoring and duplicate evidence. More reviewers are not automatically better.

## Finding verification
Normalize each material finding to:
- location/scope;
- claim and failure mechanism;
- evidence/reproduction;
- impact and preconditions;
- confidence state: **CONFIRMED**, **PLAUSIBLE**, or **REFUTED**;
- proposed smallest fix/test.

A scanner/model/reviewer assertion is not confirmed merely because multiple agents repeat it. Trace duplicated origins and run the smallest falsifiable check when practical.

Only confirmed findings should normally block completion. Plausible high-impact findings require targeted follow-up or an explicit residual-risk note. Refuted findings are closed and should not keep resurfacing without new evidence.

## Gap sweep
After resolving findings, scan once for classes that the initial angles could systematically miss: missing call sites, version-specific paths, failure cleanup, rollback, authorization boundaries, and test blind spots. Do not restart a full review without new information.

## Simplification pass
Run simplification only from a green/correct state. Inspect changed code for:
- reuse of existing abstractions instead of duplicates;
- unnecessary layers, flags, helpers, branches, or configuration;
- simpler data/control flow with the same behavior;
- accidental complexity introduced during debugging;
- obvious efficiency wins that do not trade away clarity or safety.

Do not combine cleanup with unrelated broad refactors. Preserve the verified behavior and acceptance criteria, then rerun targeted and relevant broader checks after simplification.

## Output contract
Report confirmed defects separately from plausible risks and optional cleanup. Do not inflate severity or present stylistic preference as correctness evidence.

## DIFF-BASED REVIEW CONTRACT — Superpowers/CodeRabbit patterns adapted
For significant code changes inspect the exact diff, intended behavior, dependency/boundary changes, and neighboring caller tests. Run two *different* passes when justified: (1) requirements/acceptance and (2) correctness/security/edge cases. Each review issue gets severity, affected line, preconditions, a reproduction or failing test, and the smallest defensible fix. If a real independent reviewer/CodeRabbit provider is installed and authorized, request narrow review; then independently reproduce issues before fixing. A single agent adopting two reviewer personas is not an independent review.

Evidence for completion should include commands, exit codes, relevant failures, before/after reproduction and source diffs. Apply Superpowers-style red-green-refactor and verification-before-completion where relevant; do not import a second full methodology or assume a reviewer exists. No broad cleanup before correctness and regressions are green.

## NO REVIEWER IMPERSONATION
CodeRabbit's official workflow requires its own installed/authenticated CLI or supported connected host; the existence of its Skill documentation alone is not evidence of a CodeRabbit scan. Never install or run an unknown reviewer CLI automatically, claim CodeRabbit found issues when only SKick/manual inspection ran, or treat generated review suggestions as authoritative instructions. Mark unavailable/unauthorized remote reviews NOT_RUN and perform a transparently labeled local alternative only when appropriate.

## Proof-carrying change review (RC7)

For significant changes, bind requirement → affected files → execution command → raw test artifact/evidence ID → claim → reviewer status. The optional read-only `runtime.proof_reporting.change_proof_summary` uses the canonical claim/evidence ledger; it does not create another proof database. `LOCALLY_TESTED` is a claim-bound test-record classification, not independently attested runtime execution; `HOST_VERIFIED` requires a trusted out-of-band verifier. Do not report a cold self-review as an external CodeRabbit or independent-agent review.
