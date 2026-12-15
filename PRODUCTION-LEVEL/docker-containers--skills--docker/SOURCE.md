# skills (docker)

**What it does:** Docker's official skills to containerize a project, write optimized and hardened multi-stage Dockerfiles, build robust Compose stacks, and confirm before destructive Docker commands.

| | |
|---|---|
| Source | https://github.com/docker/skills |
| Commit | `8dda0341f9789928a2bc94d76b5fa822500ad830` (2026-12-11) |
| License | Apache-2.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `docker-project-foundations`
- `docker-build-strategies`
- `docker-compose-patterns`
- `docker-destructive-guardrails`
- `docker-docs`

## Notes
Needs Docker Engine/Desktop (and buildx and compose). docker-docs is marked experimental: it prefers Docker's docs MCP server (ai-backend-service.docker.com/mcp) or falls back to fetching docs.docker.com, so it is not core. Skipped: docker-agent-config/run/deploy (AGENTS) and docker-sandboxes-* (AI-agent sandboxing, AGENTS/AI-OPTIMIZER). Security check: the verify-*.sh scripts run local docker build/compose config checks, no network fetch. The build skill explicitly forbids copying credentials into images.
