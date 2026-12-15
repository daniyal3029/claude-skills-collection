# agents-cli (google)

**What it does:** Google's official ADK (Agent Development Kit) skill suite: write ADK agent code in Python/Go/Java/Kotlin/TS (tools, callbacks, sub-agents, graph workflows, MCP, Live voice), plan and scaffold agents, LLM-judge evals, OpenTelemetry tracing, deploy to Agent Runtime/Cloud Run/GKE and publish via A2A/Agent Registry.

| | |
|---|---|
| Source | https://github.com/google/agents-cli |
| Commit | `0a7dacd87a6785c8b842f3edf3110af2bccf256c` (2026-12-09) |
| License | Apache-2.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `google-agents-cli-adk-code`
- `google-agents-cli-workflow`
- `google-agents-cli-scaffold`
- `google-agents-cli-eval`
- `google-agents-cli-observability`
- `google-agents-cli-deploy`
- `google-agents-cli-publish`

## Notes
Sparse checkout of skills/ (identical copies also live in src/google/agents/cli/skills/data/). Most skills expect the CLI: 'uv tool install google-agents-cli' (~=1.18). google-agents-cli-workflow triggers on 'build a new agent, even with no framework named' - greedy, so kept out of CORE; deploy/publish are Google-Cloud specific. Instruction-only (no scripts). google/adk-docs only contains maintainer-internal .agents/skills, not user skills.
