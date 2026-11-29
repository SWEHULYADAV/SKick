# SKick Universal Adapters Guide

SKick is designed to be host-agnostic. Whether your AI agent supports native Skills, system prompts, or IDE configuration files, you can use SKick easily.

The core prompt is located at [`generic/PROMPT.md`](generic/PROMPT.md).

---

## Quick Setup by Environment

| Environment | Setup Method | Instructions |
| :--- | :--- | :--- |
| **ChatGPT / Custom GPTs** | Instructions / Skill Upload | Copy contents of `generic/PROMPT.md` into your Custom GPT's **Instructions** box. |
| **Claude (Web / Projects)** | Project Instructions | Paste `generic/PROMPT.md` into **Project Knowledge / Custom Instructions**. |
| **Claude Code** | Global/Local Instructions | Add the contents of `generic/PROMPT.md` to `~/.claude/config.json` or `.clauderc`. |
| **Cursor IDE** | `.cursorrules` / System Rules | Copy `generic/PROMPT.md` into `.cursorrules` in your repository root. |
| **GitHub Copilot** | `.github/copilot-instructions.md` | Save `generic/PROMPT.md` as `.github/copilot-instructions.md` in your repository. |
| **Antigravity / Gemini CLI** | Skill / Rules | Add `SKILL.md` to your skill path or import the prompt into your configuration. |
| **Windsurf / Codeium** | `.windsurfrules` | Paste the prompt into `.windsurfrules` in your workspace root. |
| **Pi Harness (`pi-mono`)** | `.pi/skills/skick` / prompt | Save `generic/PROMPT.md` under `.pi/skills/skick/SKILL.md` or `.pi/prompts/skick.md`. |
| **DeepSeek Harness (`dsh`)** | Plugin / System Prompt | Install via `dsh plugin add` or load `generic/PROMPT.md` in `~/.dsh/plugins/` or `dsh web`. |
| **OpenHands / SWE-bench** | Microagent / Config | Save as `.openhands/microagents/skick.md` or pass via `--system-prompt`. |
| **Aider / OpenCode / CLI Tools** | `--system-prompt` / config | Pass `generic/PROMPT.md` via system prompt parameter or config file. |


---

## Core Rule

Always configure the **active runtime surface**, not just the underlying LLM provider:
- If running DeepSeek inside Cursor $\to$ use Cursor `.cursorrules`.
- If running Claude inside ChatGPT $\to$ use ChatGPT Custom Instructions.
- For all other tools $\to$ use the universal [`generic/PROMPT.md`](generic/PROMPT.md).
