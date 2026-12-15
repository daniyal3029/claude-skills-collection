# skills (crewaiinc)

**What it does:** Official CrewAI skills (crewai 1.15.x): architecture choice and scaffolding, agent/task design, Flows, conversational agents, AG-UI chat frontends, tools and MCP, current-vs-legacy API table, docs lookup, evals, guardrails, offline testing with a stub LLM, and AMP deployment/publishing.

| | |
|---|---|
| Source | https://github.com/crewAIInc/skills |
| Commit | `bd887f342be7743b59f1f2dc955dc035c180b5b2` (2026-12-15) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `getting-started`
- `design-agent`
- `design-task`
- `build-flow`
- `build-conversational-agent`
- `build-chat-frontend`
- `connect-tools-and-mcp`
- `check-crewai-api`
- `ask-docs`
- `evaluate-agent-app`
- `govern-agent-actions`
- `test-crewai-project`
- `deploy-to-amp`
- `call-deployed-crew`
- `publish-to-amp-org`

## Notes
Folder names are generic (getting-started, ask-docs, design-agent, design-task, build-flow...) - install with a crewai- prefix (e.g. crewai-getting-started) to keep names unique; frontmatter names stay unchanged. Skipped .agents/skills/ask-docs (repo-internal duplicate). deploy-to-amp/call-deployed-crew/publish-to-amp-org target the CrewAI AMP platform. Python reference files (agui_bridge.py, guardrails.py, scenario_loop.py, stub_llm.py, tests) reviewed: local code only; tests just disable CrewAI telemetry via env.
