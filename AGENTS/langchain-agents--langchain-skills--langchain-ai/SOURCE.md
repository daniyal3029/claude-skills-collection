# langchain-skills (langchain-ai)

**What it does:** Official LangChain skills: build agents with Deep Agents / LangGraph / LangChain, add LangSmith tracing, offline experiments and evaluators, production monitoring/online evals, Harbor-based eval engineering, and LangSmith Managed Agents.

| | |
|---|---|
| Source | https://github.com/langchain-ai/langchain-skills |
| Commit | `104ef73e27066c3eaaa1a8f5bc5fe44aed4c9aca` (2026-12-15) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `langchain-build-agent`
- `langchain-agent-tracing`
- `langchain-agent-experiments`
- `langchain-agent-monitoring`
- `langchain-eval-engineering`
- `langchain-managed-deep-agents`

## Notes
Skipped skills/.legacy/* (20 retired stub skills that just redirect) and config/skills/*. Supersedes langchain-ai/langsmith-skills (whose skills are now all deprecated stubs pointing here). tracing/experiments/monitoring/managed-deep-agents need a LangSmith API key. langchain-eval-engineering ships small local Python helpers (compare_tool_schemas.py, snapshot_sqlite_state.py, multi-turn simulation examples) - reviewed, no network/exfil code. README marks the project early-stage (APIs may change).
