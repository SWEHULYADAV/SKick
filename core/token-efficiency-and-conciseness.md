# Token Efficiency, High-Signal Conciseness & Curated Discovery

Synthesizing token optimization architectures from [JuliusBrussee/caveman](https://github.com/juliusbrussee/caveman), [aovestdipaperino/tokensave](https://github.com/aovestdipaperino/tokensave), [oraios/serena](https://github.com/oraios/serena), [sindresorhus/awesome](https://github.com/sindresorhus/awesome), [context-awesome.com](https://www.context-awesome.com), and [glama.ai/mcp/servers](https://glama.ai/mcp/servers).

This module guarantees **maximum intelligence with minimum token consumption**: cutting output tokens via high-density prose and cutting input tokens by 60%–90% via symbol-level navigation.

---

## 1. Output Token Compression (The Caveman Standard)

AI agents waste 40%–70% of output tokens on conversational padding, pleasantries, recaps, and throat-clearing preamble.

### The High-Signal Rules:
1. **Zero Conversational Fluff:** Drop greetings, apologies, self-evident recaps (*"Sure, I can help you with that!"*), and repetitive sign-offs.
2. **Answer-First Structure:** State the direct answer, command, or code diff in the very first sentence.
3. **Density Rule:** Keep prose sentences under 20 words. Use active voice and concise technical phrasing.
4. **Verbatim Invariant:** Never abbreviate, compromise, or alter:
   - Code snippets and syntax.
   - Shell commands and flags.
   - Exact file paths and line ranges.
   - Configuration keys, numbers, and error messages.

---

## 2. Input Token Reduction (TokenSave & Serena Symbol Navigation)

Blindly reading entire multi-thousand-line files exhausts LLM context windows, inflates costs, and induces attention decay (loss of reasoning quality).

```text
CONVENTIONAL NAIVE AGENT           TOKEN-EFFICIENT AGENT (SKick)
┌────────────────────────────┐    ┌───────────────────────────────────┐
│ Read entire 2,500-line file│    │ 1. Query AST / LSP Symbol Index   │
│ (Burns 10,000+ input tokens│ ──►│ 2. Read ONLY target function      │
│  and clutters context)     │    │    and immediate call hierarchy   │
└────────────────────────────┘    │ (Saves 60%–90% input tokens)      │
                                  └───────────────────────────────────┘
```

### Protocol for Large Codebases:
1. **Symbol-First Navigation:** Use Tree-sitter / LSP queries (`find_symbol`, `search_symbol`, `xrefs`) to locate the exact class or function declaration before opening files.
2. **Targeted Line Range Reading:** When viewing files, read only the relevant line range ($\pm 30$ lines around the target definition) instead of the entire module.
3. **Diff-Only Context:** When evaluating changes, inspect `git diff` rather than re-reading the full modified source files.

---

## 3. Curated Open-Source Discovery (Context-Awesome & Glama)

Never hallucinate deprecated, insecure, or fictional third-party libraries. When architectural choices require dependencies, discover vetted solutions through curated indexes:

### 1. Curated Awesome Lists (Context Awesome MCP)
- **Endpoint:** `https://www.context-awesome.com/api/mcp`
- **Method:** Query community-vetted packages from [sindresorhus/awesome](https://github.com/sindresorhus/awesome) and specialized awesome lists (`awesome-python`, `awesome-go`, `awesome-react`, `awesome-rust`) directly via MCP.
- **Rule:** Prioritize packages indexed in community Awesome Lists with active maintenance over random web search results or SEO blog recommendations.

### 2. Model Context Protocol Discovery (Glama.ai)
- **Directory:** [glama.ai/mcp/servers](https://glama.ai/mcp/servers) & [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers).
- **Rule:** When the user task requires external platform capabilities (database inspection, browser automation, cloud API, issue tracking), discover and recommend standard MCP servers rather than improvising brittle ad-hoc scripts.
