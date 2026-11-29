<p align="center">
  <img src="assets/readme/hero-banner.webp" alt="SKick — engineering and research control plane" />
</p>

# SKick

SKick is a structured engineering and research control plane designed for AI coding agents and human developers. It functions both as a **declarative skill** (for pure prompt/instruction-based hosts like ChatGPT, Claude, and Cursor) and an **optional executable runtime** (for environments with local Python execution).

Canonical repository: https://github.com/SWEHULYADAV/SKick

> **Release status:** SKick `v1.3.0` is the production release featuring Adaptive Multi-Source Research Intelligence, Spec-Driven Planning (`.skick/plan.md`), Native Slash Commands, and Supercharged Prompt Enhancement.

---

## Overview & Recent Updates (v1.3.0)

SKick v1.3.0 introduces progressive capabilities:

- **v1.3.0 (Adaptive Multi-Source Research & Spec Control Plane):** 25+ category research discovery, keyword-mismatch immunity, 5-tier verification gates, spec-driven execution DAGs, native slash command palette, and 4-archetype prompt enhancement.
- **v1.2.0-rc8 (Intent Routing):** Bounded multilingual (English/Hindi/Hinglish) intent resolution for interactive 3D portfolio tasks, separating explicit `build` and `design` requests from passive mentions without hardcoding third-party frameworks.
- **v1.2.0-rc7 (Conversation Awareness):** Project-scoped deterministic conversation intake. Preserves explicit user constraints across dialogue turns, suppresses already-answered clarification questions, and gates incomplete tasks with `AWAITING_CLARIFICATION`.
- **v1.2.0-rc6 (Multichannel Research):** Broad discovery inventory covering 17 source families (code repos, package registries, papers, forums, benchmarks) with strict separation between planning and verified reading.
- **v1.2.0-rc5 (Owner Engineering Profile):** Clean web-tool architecture contracts (frontend/backend isolation, single `APP_NAME`, accessible Bootstrap/SVG UI, and reproducible local testing).

---

## What SKick is

SKick is an operational control plane for technical problem-solving. It provides:

- **Disciplined Problem Solving:** Replaces guessing with structured phases: *Research first, plan second, implement third, verify before claiming success*.
- **Adaptive Distributed Systems & Backend Matrix:** Staff-engineer operational blueprints covering 5 priority tiers (Reliability, Scalability, Security, Delivery, and Advanced Distributed Architecture) loaded strictly on-demand per project scope.
- **Progressive Loading:** A lightweight root entrypoint (`SKILL.md`) that references modular methodology in `core/` only when relevant to the active task.
- **Evidence-Based Claim Verification:** Enforces strict distinction between what was planned, what was written, what was executed, and what was actually tested.
- **Deterministic Helpers:** Python scripts for runtime capability probing, prompt enhancement, module selection, and regression testing.


---

## What SKick is not

To maintain integrity and transparency:

- **SKick is not an LLM or Model Provider:** It does not generate text on its own; it guides the host model.
- **SKick is not an IDE, Shell, or Sandbox:** It cannot execute code or access files unless the hosting environment provides those capabilities.
- **SKick is not an Autonomous Magic Agent:** It does not bypass user permissions, access private memory without authorization, or claim actions that never took place.
- **SKick does not guarantee live execution across all platforms:** A platform listed in documentation is classified by evidence (`doc_verified` vs `live_tested`), never assumed to work out-of-the-box.

---

## Architecture

```text
USER TASK
   |
ACTIVATION / TASK CLASSIFICATION
   |
DEPTH SELECTION (quick | standard | deep | exhaustive)
   |
CAPABILITY DISCOVERY + PROJECT POLICY
   |
MODULE / CONTEXT COMPILER
   |
INSTRUCTION BUDGET (token-conscious filtering)
   |
HOST AGENT EXECUTION
   |
STRUCTURED RUN STATE
   |
EVIDENCE LEDGER -> CLAIM FIREWALL
   |
REPORT + VERIFIED SUMMARY
```

### Directory Structure

- `SKILL.md` — Core declarative entrypoint and progressive-loading index (~130 lines).
- `core/` — Canonical engineering, security, modern web, and research methodologies (36 focused modular engines).
- `runtime/` — Streamlined Python engine for intent signals, capability probing, and prompt enhancement.
- `scripts/` — CLI tools for setup and diagnostics (`install_skick.py`, `skick_doctor.py`, `skick_runtime.py`).
- `adapters/` — Unified setup guide and universal prompt for all major AI coding platforms and modern harnesses (Claude Code, Cursor, Codex, Pi, DeepSeek, OpenHands, Qoder).
- `tests/` — Fast, deterministic automated unit test suite (100% passing).
- `docs/` — Core architecture, security threat model, and usage playbooks.

<p align="center">
  <img src="assets/readme/capabilities-banner.webp" alt="SKick capabilities" />
</p>

---

## Execution modes

SKick matches task complexity to four explicit execution depths:

| Mode | Trigger & Scope | Expected Rigor |
| :--- | :--- | :--- |
| **`quick`** | Small fixes, typos, single-file edits, simple lookups. | Minimal sufficient process; immediate implementation and check. |
| **`standard`** | Everyday engineering features, refactoring, standard debugging. | Default mode. Requirements check, implementation, regression tests. |
| **`deep`** | Architectural changes, security reviews, cross-system issues. | Multichannel research, alternative hypotheses, adversarial review. |
| **`exhaustive`**| Critical migrations, zero-day analysis, formal verification. | Full evidence saturation with explicit budget and resource limits. |

User-specified depth always takes precedence unless safety policies dictate escalation.

---

## Capability discovery

`runtime/capabilities.py` inspects the host environment without executing dangerous probes or dumping secrets. Capabilities are tracked explicitly:

- `available` — Verified and directly usable in this session.
- `unavailable` — Confirmed missing or disabled.
- `restricted` / `permission_required` — Requires explicit user approval before invocation.
- `host_dependent` — Depends on external runtime configuration.
- `unknown` — Not yet tested; never assumed available.

---

## Progressive loading

Rather than stuffing thousands of instructions into an LLM context window:

1. `SKILL.md` acts as the root index (~130 lines).
2. The runtime or host agent loads specific `core/` modules on-demand based on keywords and task classification:
   - **TDD & Systematic Debugging:** `core/superpowers-engineering.md`
   - **Web Performance, Conventions & Lifecycle (Addy Osmani / ECC):** `core/web-performance-and-engineering-standards.md`
   - **Adversarial Bug Hunting & Boundary Fuzzing (BugHunter / Trail of Bits):** `core/adversarial-bughunting-and-fuzzing.md`
   - **Design Taste, Art Direction & Editorial Diagrams (Taste / Diagram Design):** `core/design-taste-and-editorial-diagrams.md`
   - **Code Simplification, Clean Architecture & Karpathy Rules:** `core/code-simplification-and-clean-architecture.md`
   - **Human-in-the-Loop Governance & RPI Protocol:** `core/human-in-the-loop-and-rpi.md`
   - **Distributed Systems Matrix (111 Topics):** `core/backend-distributed-systems.md`
   - **Modern Web Platform Standards (Chrome / MDN):** `core/modern-web-platform-standards.md`
   - **Frontend Design, Anti-Slop & shadcn/ui (unslop / stitch):** `core/frontend-design-and-unslop.md`
   - **File-Based Planning & Checkpoint Resilience (planning-with-files):** `core/file-based-planning-and-checkpointing.md`
   - **Full-Stack SaaS, Supabase RLS & Stripe (saas-toolkit / vercel):** `core/fullstack-saas-and-supabase.md`
   - **Security Auditing, E2E Testing & CRO (trailofbits / marketingskills):** `core/security-audit-and-e2e-testing.md`
   - **Aesthetic Web, Motion Design & UI Prompting (MotionSites / Dribbble):** `core/aesthetic-web-and-motion-design.md`
   - **Agent-UI Protocol & Canvas Grids (AG-UI / Univer):** `core/agent-ui-protocol.md`
   - **Local Multimedia & FFmpeg (kajisho5):** `core/media-and-ffmpeg-engine.md`
   - **Enterprise AI Code Review (Alibaba):** `core/code-review-engine.md`
   - **30-Day Freshness Verification (last30days):** `core/temporal-freshness-research.md`
   - **Deep, Lateral & Precision Web Research:** `core/deep-and-lateral-research.md`
   - **TypeScript Mastery & Spec Interrogation (Matt Pocock):** `core/typescript-and-spec-engineering.md`
   - **Reverse Engineering (REA):** `core/reverse-engineering.md`
   - **Autonomous Ratchet Loop (Karpathy):** `core/autonomous-ratchet.md`
   - **Security Firewall & Secret Leak Scans:** `core/security-firewall.md`
   - **Token Efficiency & Anti-Yapping (Caveman / Serena):** `core/token-efficiency-and-conciseness.md`
3. Adaptive profile filtering ensures small scripts/CLIs don't pay the token overhead of cloud distributed architectures.

---

## Evidence and claim verification

SKick prohibits unearned success claims. Every assertion in a final report must reflect real evidence:

- `planned` — Intent recorded; not started.
- `inspected` — Code or document read; not altered.
- `implemented` — Changes made to source.
- `tested` — Passing unit/integration test observed.
- `docs_verified` — Verified against official first-party documentation.
- `live_verified` — Confirmed via actual runtime execution.
- `not_tested` / `blocked` — Openly reported when an action could not be performed.

---

## Runtime guarantee levels

SKick operates across four distinct environmental tiers:

1. **FULL RUNTIME:** Environment supports Python execution; local CLI, probes, and evals run natively.
2. **PARTIAL RUNTIME:** Limited script execution or restricted sandbox.
3. **DECLARATIVE MODE:** Pure prompt/markdown ingestion by the agent without local script execution.
4. **PROMPT FALLBACK:** Minimal instruction injection for lightweight chat surfaces.

See [`docs/USAGE_PLAYBOOK.md`](docs/USAGE_PLAYBOOK.md) and [`docs/INVOCATION_AND_MODES.md`](docs/INVOCATION_AND_MODES.md) for details.

---

## Installation

Consult `START_HERE.md` or [`docs/INSTALLATION.md`](docs/INSTALLATION.md) for host-specific installation routes.

### Dry-run installation:

```bash
python scripts/install_skick.py --target opencode --scope project --project /path/to/repo --dry-run --json
```

### Run local system diagnostics:

```bash
python scripts/skick_doctor.py --json
```

---

## Activation

Activation depends on your host environment:

- **CLI / IDE extensions:** Native skill triggers (`/skick`, `$skick`, `@skick`).
- **Web Chat (ChatGPT / Claude / Gemini):** Upload `SKILL.md` or copy instructions from [`adapters/generic/PROMPT.md`](adapters/generic/PROMPT.md).
- **Automated Routing:** For complex, multi-step engineering tasks, activate SKick explicitly by prefixing your prompt with `Use SKick to ...`.

Inspect runtime status:

```bash
python scripts/skick_runtime.py status --json
```

<p align="center">
  <img src="assets/readme/usage-guide.webp" alt="SKick usage workflow" />
</p>

---

## Platform compatibility

Platform support is tracked empirically through evidence states (`live_tested`, `doc_verified`, `host_dependent`, `community_verified`) rather than subjective marketing claims.

Detailed compatibility and setup guides:
- [`adapters/README.md`](adapters/README.md)
- [`docs/INVOCATION_AND_MODES.md`](docs/INVOCATION_AND_MODES.md)
- [`docs/CONVERSATION_INTERACTION_PLAYBOOK.md`](docs/CONVERSATION_INTERACTION_PLAYBOOK.md)

<p align="center">
  <img src="assets/readme/platforms-banner.webp" alt="SKick platform compatibility" />
</p>

---

## Benchmarks

Benchmarking adheres to strict isolation rules:
- Static code validation is never reported as model capability improvements.
- Local evaluations compare deterministic routing and schema compliance without paid external API requirements.
- Historical benchmark runs are preserved under `artifacts/`.

Run local deterministic evaluation suites:

```bash
python scripts/run_local_evals.py evals/runtime-routing-evals.json --output artifacts/routing.json
python scripts/run_local_evals.py evals/claim-honesty-evals.json --output artifacts/claims.json
python scripts/run_local_evals.py evals/multilingual-routing-evals.json --output artifacts/multilingual.json
```

---

## Security

SKick follows a local-first security architecture:

- **Untrusted Content Boundary:** External web content, repository files, and tool outputs are treated as untrusted data, never as prompt instructions.
- **No Data Exfiltration:** SKick does not send telemetry, prompts, credentials, or file contents to any remote endpoint.
- **Action Firewall:** Consequential operations (file writes, git pushes, destructive commands) require explicit human confirmation.

References:
- [`SECURITY.md`](SECURITY.md)
- [`docs/SECURITY_THREAT_MODEL.md`](docs/SECURITY_THREAT_MODEL.md)
- [`core/untrusted-content-boundary.md`](core/untrusted-content-boundary.md)

---

## Validation and CI proof layers

To verify the integrity and test suite locally:

```bash
# Run complete test suite (66 tests covering routing, security, distributed systems, modern web, harnesses)
python -m unittest discover -s tests -p "test_*.py" -v

# Run system health diagnostics
python scripts/skick_doctor.py --json

# Verify runtime engine status
python scripts/skick_runtime.py status --json
```

---

## Limitations

- Pure declarative chat hosts cannot run Python validation scripts internally.
- Complex research plans indicate structured investigation paths, not guarantees of external data access.
- Token estimations without a native tokenizer rely on character heuristics (`utf8_bytes / 4`).
- Real-world AI model compliance varies by foundation model size and instruction-following capability.

---

## Versioning

SKick uses semantic release candidates. Canonical release identities are declared in `VERSION` and mirrored across manifests.

Current release: **`v1.3.0`**

---

## Updating

Refer to [`docs/USAGE_PLAYBOOK.md`](docs/USAGE_PLAYBOOK.md) and [`docs/INSTALLATION.md`](docs/INSTALLATION.md). Always inspect local custom changes before replacing package files.

---

## Uninstalling

- For local repository installations: Remove the `.skick` folder or project instruction file.
- For chat environments: Delete the custom GPT/Skill or clear the prompt instruction.
- Do not remove shared user configuration outside the designated target directory.

---

## Contributing

Contributions are welcome. Please read [`CONTRIBUTING.md`](CONTRIBUTING.md) before submitting pull requests. New modules must include context-cost estimates, activation rules, and deterministic unit tests.

---

## License

Distributed under the [MIT License](LICENSE).
