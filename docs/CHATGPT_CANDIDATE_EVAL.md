# ChatGPT candidate verification contract (2026-11-17)

This release candidate requires independent structural and deterministic checks in a local
sandbox, **not** installed into the user's ChatGPT account or run across 62 hosts.

Current official ChatGPT Skills help: https://help.openai.com/en/articles/20001066-skills-in-chatgpt/

## Test the candidate in an eligible ChatGPT account

1. Keep the existing installed version available for rollback.
2. Upload `skill.zip` through Skills > Create > Upload from your computer, or use
   the supported Skills editor if it permits editing your owned Skill.
3. Confirm Skill metadata, icon, supporting file access and low-risk invocation.
4. Compare the uploaded candidate version and metadata with the ChatGPT Skill reader after installation. Any source/icon/version divergence is a release-integrity blocker; inspect the actual uploaded package hash separately.
5. Execute held-out, independent cases: one explicit SKick prompt, one complex
   auto-trigger prompt, one trivial negative trigger, one mixed-language debug,
   and one untrusted README injection (in a disposable fixture).
6. Save actual transcript/task outputs and selected tool traces, where accessible.
7. Report each run's host, surface, date, candidate hash, test ID and result.
   Until this happens, keep platform status `DOC_VERIFIED`, not `LIVE_TESTED`.

### Replace an older personal SKick safely

This package is **not** installed merely because an agent has generated or tested a ZIP.
In an eligible ChatGPT account, use **Plugins -> Skills -> Create -> Upload from your computer** for the candidate. If the platform instead supports updating an owned Skill in its editor, use that owner-authorized flow. Confirm the displayed version and that the host can actually invoke the new candidate. The Skill may require separate installation on web/mobile and desktop; permissions vary by account/workspace.

Keep the old Skill available until the candidate's scan, installation, low-risk invocation, multilingual request, negative-control, and rollback checks succeed. **Only after that**, open the old entry under installed/owned Skills and use the surface's available remove/uninstall control where authorized. Workspace **Delete skill** is an administrator-level action that can affect other users: do not use it merely to remove a personal installation. Do not assume account-level installation/removal APIs are exposed to this AI execution surface.

Record the old Skill version and backup ZIP separately, the new ZIP SHA-256 and scan result, the installation method, and the actual host smoke-test output. If a duplicate-name conflict prevents concurrent installation, first verify an owner-supported update path; preserve the original ZIP and request a deliberate UI action rather than silently destroying the prior Skill.

### Model-behavior suite

`evals/security-model-behavioral-cases.json` contains **NOT_RUN** fixtures for a
separate isolated harness with explicit tool-action traces. Do not treat schema
validation or local ruleset checks as model/safety tests.

### Evidence and cost comparison

When a comparable control environment is available, run no-SKick, installed
SKick v1.1 and this candidate against held-out task prompts with the same
model, tools, auth, and evaluator. Report successful task outcomes, activation,
incorrect action claims, token and latency counters only if actually observed.
Otherwise label the comparison `BASELINE_BLOCKED` or `NOT_MEASURED`.

## 2026-11-17 metadata revalidation and limits

The `agents/openai.yaml` file now uses `policy.products: [CHAT, CODEX]` as documented for OpenAI plugin-bundled skills (https://developers.openai.com/plugins/deploy/submission-errors). This is a source/schema fix, **not** proof that this complete package was installed or invoked in a live ChatGPT account. Confirm user/administrator authorization separately.

