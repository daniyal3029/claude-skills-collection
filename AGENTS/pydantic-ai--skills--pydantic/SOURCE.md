# skills (pydantic)

**What it does:** Official Pydantic skills to build type-safe Python agents with Pydantic AI (tools, capabilities, structured output, streaming, testing), extend them with pydantic-ai-harness (coder agent, sandboxed workspaces, code mode), and instrument/evaluate them with Logfire and pydantic_evals.

| | |
|---|---|
| Source | https://github.com/pydantic/skills |
| Commit | `06d0f39341721a983bd6ac931e3629d2006ed70d` (2026-11-24) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `building-pydantic-ai-agents`
- `pydantic-ai-harness`
- `logfire-instrumentation`
- `logfire-evals`

## Notes
Use the top-level skills/ copies (identical copies live under plugins/*/skills/). Not taken: the 8 migrating-*-to-pydantic-ai skills (useful only for one-off migrations; add if needed), logfire-coding-agents / logfire-codex-connection / logfire-ui (instrument the coding agent itself - AI-OPTIMIZER territory), logfire-frontend/infrastructure/gateway/query/setup (general observability), pydantic (validation library - BACKEND). Logfire skills need a Logfire project/token. Instruction-only; references explicitly warn never to pass os.environ wholesale into agent workspaces.
