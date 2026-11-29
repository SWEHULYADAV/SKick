# SKick Invocation, Modes, and Depth

SKick should be easy to call explicitly and conservative about automatic activation.

## Explicit invocation

Treat an explicit SKick call as authoritative user intent. Examples:

```text
Use SKick to research this stack.
Use SKick to build this feature.
Use SKick to debug this issue.
Use SKick to review this repository.
Use SKick to secure this service.
Use SKick to design this interface.
Use SKick to install this package.
Use SKick to maintain/update this repository.
```

Runtime-specific syntaxes such as `/skick`, `@skick`, or a skill picker may be used when the host exposes them. Do not assume a slash/mention syntax unless the active runtime supports it.

## The SKick Slash Command Palette

SKick natively recognizes and supports fast slash commands across all supported AI coding environments (Claude Code, Cursor, Antigravity, OpenCode, Windsurf, TRAE, Gemini CLI, Codex). To prevent collision with host platforms' native slash commands (such as Antigravity's native `/plan` or Claude Code's native `/review`), all SKick subcommands use the `/skick` namespace (`/skick <command>`, `/skick:<command>`, `/skick-<command>`, or `@skick <command>`):

| Command | Lifecycle Phase | Action & Target Engine | Example Usage |
| :--- | :--- | :--- | :--- |
| `/skick` | **Control Plane** | Invokes SKick control plane, shows status and active methodology | `/skick` or `/skick status` |
| `/skick spec` (`/skick:spec`) | **Phase 1: Spec** | Drafts formal RFC, architecture contract, non-goals, and threat model | `/skick spec Auth token refresh service` |
| `/skick plan` (`/skick:plan`) | **Phase 2: Plan** | Creates or inspects `.skick/plan.md` execution DAG, waves, and checkpoints | `/skick plan Build dark mode landing page` |
| `/skick breakdown` | **Phase 2: Plan** | Breaks down a feature into atomic 2–5 min TDD tickets | `/skick breakdown Stripe subscription webhooks` |
| `/skick execute` | **Phase 3: Execute** | Runs next pending step using isolated TDD (Red-Green-Refactor) | `/skick execute` |
| `/skick verify` | **Phase 4: Verify** | Executes full verification suite (unit tests, Playwright E2E, perf budgets) | `/skick verify` |
| `/skick review` (`/skick:review`) | **Quality Gate** | Performs Alibaba-grade static + semantic PR review and quality gate | `/skick review` or `/skick review HEAD~1` |
| `/skick research` (`/skick:research`) | **Research** | Executes deep multi-channel research across 17 source families with saturation stopping rule | `/skick research eBPF XDP zero-copy packet drop` |
| `/skick enhance` | **Prompting** | Triggers prompt enhancement engine in `PROMPT-BUILDER` mode | `/skick enhance Fix the auth token refresh` |
| `/skick simplify` | **Refactoring** | Refactors code for minimal complexity according to Karpathy & Clean Architecture principles | `/skick simplify src/services/order.ts` |
| `/skick bughunt` (`/skick:bughunt`) | **Fuzzing** | Triggers Claude-BugHunter adversarial edge-case and race condition fuzzing | `/skick bughunt test concurrent session logins` |
| `/skick doctor` | **Diagnostics** | Runs `skick_doctor.py` environment and installation integrity diagnosis | `/skick doctor` |

## Automatic invocation

Auto-activate SKick when a task clearly benefits from multi-step engineering/research discipline, for example:

- repository analysis or implementation
- current technical research where sources/versions matter
- architecture or migration decisions
- debugging with multiple plausible mechanisms
- security analysis or hardening
- performance/reliability work
- browser/UI validation
- code review or release readiness
- agent/MCP/harness integration
- long-running or cross-runtime engineering work

Do not auto-activate SKick for trivial arithmetic, greetings, one-line factual answers that need no research, or unrelated creative tasks.

## Modes

Select one primary mode and add secondary lenses only when useful.

- `research` — source discovery, lateral search, verification, synthesis
- `build` — plan, implement, integrate, test, ship
- `debug` — reproduce/minimize, hypothesize, instrument, fix, regress-test
- `review` — correctness, maintainability, tests, security, compatibility
- `security` — offensive + defensive analysis within authorization/safety bounds
- `design` — product/UI/UX/interaction/system design with validation
- `install` — runtime detection, safe scope selection, install, reload, verify
- `maintain` — update, port, fork, provenance, compatibility, release work

If the user explicitly names a mode, honor it unless safety or runtime limitations require a narrower action.

## Depth

- `quick` — minimal sufficient work; no unnecessary exploration
- `standard` — normal production-quality engineering/research
- `deep` — broader source coverage, competing hypotheses, stronger verification
- `exhaustive` — bounded but wide coverage, contradiction/failure-mode search, independent review where possible

Choose `standard` by default. Escalate only when the request, uncertainty, impact, or evidence gap justifies it.

## Routing order

1. Preserve the user's exact objective and constraints.
2. Determine mode and depth.
3. Resolve runtime/tool capabilities.
4. Load only the core/reference files needed for that branch.
5. Research before planning when facts, APIs, versions, or unfamiliar systems matter.
6. Act only when implementation/change is requested.
7. Test/verify before reporting success.
8. Distinguish what was observed, inferred, attempted, and not verified.

## Executable runtime and declarative fallback

When local execution is available, `scripts/skick_runtime.py` can make depth selection, capability state, module compilation, budgets, evidence, and claim state observable. This runtime is optional. On declarative-only hosts, use the same quick/standard/deep/exhaustive semantics and progressive references directly from `SKILL.md`; mark runtime enforcement as unavailable rather than pretending it occurred.

Capability routing uses observed fit first. Named tools such as Serena may be preferred by a project policy or benchmark, but no vendor receives an unconditional global priority. Existing project architecture similarly outranks optional starter-stack profiles.

## Explicit opt-out and self-testing

- A user instruction to not invoke SKick overrides implicit/explicit lexical signals; later explicit reauthorization may override the earlier prohibition. Quoted/code SKick references are task data, not commands.
- Local Python classifier cannot enforce ChatGPT host-native Skill auto-selection: verify actual invocation separately.
- Explicit SKick self-tests are review tasks requiring at least standard depth unless the user explicitly selects quick.
