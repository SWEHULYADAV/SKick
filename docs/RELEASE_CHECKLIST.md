# SKick Release Checklist

A release is a proof boundary, not a platform-count or README-size milestone.

## 1. Freeze identity and source

- [ ] Confirm the intended `VERSION`; do not bump solely for marketing.
- [ ] Run the package release-identity checks against `AI_HANDOFF.md`, `README.md`, host metadata, bootstrap/fallback entrypoints, and current registry/eval release fields. Preserve historical v1.1 audit documents as history.
- [ ] Compare distributed ZIP SHA-256 and current Skill-reader metadata separately; a ZIP passing validation does not prove the live installed Skill matches it.
- [ ] Record the exact release commit/tag.
- [ ] Confirm `SKILL.md` remains the compact declarative control plane and all progressive-loading links resolve.
- [ ] Confirm no secret, cache, local transcript, provider credential, generated ZIP or unrelated worktree artifact entered canonical source.

## 2. Regenerate canonical derived data

After all source edits are complete:

```bash
python3 scripts/generate_module_catalog.py
python3 scripts/generate_platform_catalog.py
python3 scripts/sync_adapter_install_blocks.py
```

Then verify regeneration is side-effect free:

```bash
python3 scripts/generate_module_catalog.py --check
python3 scripts/generate_platform_catalog.py --check
python3 scripts/sync_adapter_install_blocks.py --check
```

Update the package file manifest and provenance only after the source tree is final. Re-run the corresponding checks after generation so a generated file cannot invalidate an earlier audit.

## 3. STATIC proof layer

```bash
python3 -m compileall -q scripts runtime tests
python3 scripts/scan_skill_package.py . --strict
python3 scripts/validate_mcp_catalog.py mcp/catalog.json
python3 scripts/normalize_platform_registry.py --check
python3 scripts/generate_platform_catalog.py --check
python3 scripts/generate_module_catalog.py --check
python3 scripts/audit_freshness.py . --max-age-days 120 --fail-stale
python3 scripts/validate_package.py .
python3 scripts/audit_release.py
python3 scripts/verify_provenance.py .
```

STATIC success proves repository/package/config consistency. It does **not** prove AI behavior or external-platform execution.

## 4. UNIT proof layer

```bash
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 scripts/run_local_evals.py evals/runtime-routing-evals.json --output /tmp/skick-runtime-routing-evals.json
python3 scripts/run_local_evals.py evals/claim-honesty-evals.json --output /tmp/skick-claim-honesty-evals.json
python3 scripts/run_local_evals.py evals/security-injection-evals.json --output /tmp/skick-security-injection-evals.json
python3 scripts/run_local_evals.py evals/ablation-evals.json --output /tmp/skick-ablation-evals.json
python3 scripts/run_local_evals.py evals/multilingual-routing-evals.json --output /tmp/skick-multilingual-routing-evals.json
python3 scripts/run_local_evals.py evals/prompt-intelligence-evals.json --output /tmp/skick-prompt-intelligence-evals.json
python3 scripts/run_local_evals.py evals/research-intelligence-evals.json --output /tmp/skick-research-intelligence-evals.json
python3 scripts/run_local_evals.py evals/teaming-evals.json --output /tmp/skick-teaming-evals.json
python3 scripts/run_local_evals.py evals/research-ablation-evals.json --output /tmp/skick-research-ablation-evals.json
```

`--output` is required by `scripts/run_local_evals.py`. The paths above are disposable local outputs outside the canonical source tree; on non-Unix hosts substitute an appropriate temporary directory. All nine suites are deterministic runtime checks, not live model or host evaluations.

Record routing/depth, claim-honesty and ablation regressions explicitly.

## 5. INTEGRATION proof layer

Build outside canonical source:

```bash
python3 scripts/build_distributions.py . /tmp/skick-dist
python3 scripts/validate_distributions.py /tmp/skick-dist
```

Run installer dry-runs and isolated fixture installs for representative project/user scopes. A file-copy pass is not discovery or invocation proof.

## 6. BEHAVIORAL proof layer

Where model/provider access exists, compare controlled no-SKick baseline, released SKick and candidate SKick using held-out tasks and repeated trials where stochastic variance matters. Preserve raw executor results, deterministic checks, optional judge metadata and task-level regressions.

If a clean no-SKick baseline cannot be produced, mark the comparison `BASELINE_BLOCKED`; do not estimate the missing result.

## 7. PLATFORM proof layer

Every canonical compatibility route must have a current evidence status. `LIVE_TESTED` requires a reproducible live-test record with SKick version, host version/environment, activation method, test task/date and result. `DOC_VERIFIED` must never be rendered as live proof.

Route additions/removals/status downgrades are acceptable when evidence changes. Do not enforce a minimum route count.

## 8. Security and migration

Before release, run `python3 -m unittest discover -s tests -p 'test_release_path_safety.py' -v` and `python3 -m unittest discover -s tests -p 'test_additional_output_safety.py' -v`. Confirm that attacker-controlled paths cannot escape the project and that source/output overlap cannot destroy canonical files. These negative tests are required even when static scanning and provenance checks pass. In this candidate, release distributions are published to new or builder-owned output locations only; do not point builders at arbitrary pre-existing directories or source paths.

- [ ] Run injection/claim-honesty suites. Test self-authored `live_platform_test` evidence fails closed unless independently host-attested. A test-stub verifier is a deterministic contract test, never a live-host certification.
- [ ] Review changed external Skills/MCP/tool dependencies and permissions.
- [ ] Verify installer path/overwrite/backup behavior on fixtures.
- [ ] Confirm `docs/SECURITY_THREAT_MODEL.md` still matches implementation.
- [ ] Test representative v1 -> candidate project-local migration and rollback without destroying user customization.

## 9. Release decision

Do not call a candidate production-ready unless static, unit and integration gates pass, compatibility claims are evidence-backed, generated data is synchronized, critical deterministic/behavioral metrics do not materially regress, migration/limitations are documented, and the security review is complete.

Cross-platform live testing may remain incomplete only if statuses say so explicitly.

## Owner engineering-profile validation (only for new owner Python+web projects)

The owner profile is enabled by default in `runtime/project_policy.json`, but the module compiler loads it only for a relevant new web-tool task. Explicit user preferences and an existing repository architecture always override it. Run `python3 scripts/verify_owner_project.py --root /path/to/new-tool --json` on owner-profile greenfield builds. This checks folder placement and visible conventions only; never substitute it for actual MCP protocol handshakes, browser render/interaction, `APP_NAME` rename propagation, unit/security tests, or authorization validation. Do not apply it to the SKick repository or silently migrate unrelated existing project stacks.

The candidate contains `evals/owner-engineering-behavioral-fixture.json` with `NOT_RUN` model scenarios. An account-level executor must supply genuine traces before this becomes performance/security proof.

## RC7 conversation-aware intake and research/proof regressions

For packages with the optional conversation runtime, run after normal unit/release checks:

```bash
python3 -m unittest tests.test_conversation_upgrade tests.test_conversation_integration_rc7 tests.test_rc7_interactive_regressions tests.test_rc7_adversarial_boundaries tests.test_quality_proof_upgrade tests.test_rc7_ab_comparison
python3 scripts/evaluate_conversation.py --suite evals/conversation-rc7-cases.json --output /tmp/skick-conversation-rc7.json
```

Do not promote scripted, caller-declared user turns to authenticated ChatGPT transcript proof; also verify no unnecessary clarification on clear tasks and no cross-project context inheritance. The current 18 cases are developer-authored development data, not a blind behavioral holdout. For real candidate-versus-no-SKick benchmarking, run isolated matched host tasks with immutable tool/model settings and an independent grader. `scripts/compare_conversation_runs.py` only compares *imported* JSON; it does not run or attest model sessions.

## RC8 targeted 3D portfolio-routing regression

- [ ] Run `python3 -m unittest discover -s tests -p 'test_rc8_portfolio_routing.py' -v` and the existing full suite.
- [ ] Confirm passive mentions and financial portfolio tasks do not auto-activate the design workflow.
- [ ] Compare live model behavior for original English/Hinglish inputs using real host traces; the included test prompts are representative, not verbatim reproductions of unavailable logs.
- [ ] Confirm quoted benchmark portfolio tasks never become build authorization.
