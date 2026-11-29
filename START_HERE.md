# SKick v1.2.0-rc8 — Quick Start & Setup Guide

> **AI / Agent Instruction:** If a user hands you this SKick repository or URL and says **"install this"**, **"set this up"**, or **"use this"**, read this file to determine the correct configuration sequence.

SKick is a portable AI engineering and research control plane. It enforces disciplined problem solving: research before code, minimal reversible changes, and verification before declaring success.

---

## 1. Quick Setup by Environment

Consult [`adapters/README.md`](adapters/README.md) for quick copy-paste setups:

- **ChatGPT / Custom GPTs:** Paste [`adapters/generic/PROMPT.md`](adapters/generic/PROMPT.md) into the GPT Instructions box.
- **Claude / Claude Code:** Paste `adapters/generic/PROMPT.md` into Project Instructions or config.
- **Cursor IDE:** Save `adapters/generic/PROMPT.md` as `.cursorrules` in your project root.
- **GitHub Copilot:** Save `adapters/generic/PROMPT.md` as `.github/copilot-instructions.md`.
- **Antigravity / Gemini CLI:** Load `SKILL.md` directly.

---

## 2. Core Method & Guidelines

When SKick is active, work through the core engineering lifecycle:
1. **Clarification & Intent:** Understand the goal; do not guess on critical architecture or irreversible operations.
2. **Research First:** Check existing repository patterns, dependencies, and docs before coding.
3. **Focused Implementation:** Keep changes minimal, testable, and well-isolated.
4. **Verified Completion:** Run tests and verify real output before reporting success.

See [`docs/USAGE_PLAYBOOK.md`](docs/USAGE_PLAYBOOK.md) for detailed workflows.

---

## 3. Contributing and Local Development

- Core methodology is contained in `SKILL.md` and the `core/` folder.
- Local tests can be run via:
  ```bash
  python -m unittest discover tests
  ```
- Review [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`SECURITY.md`](SECURITY.md) before submitting pull requests.
