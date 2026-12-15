# AGENTS: overlap groups and exclusions

> **Note:** this file records the research decisions. The installable preset lists are in [`presets/`](presets/); if a count or name here differs, `presets/core.txt` is current. Skills renamed to avoid clashes are listed in each pack's SOURCE.md.

Scope: building agents and LLM apps (provider SDKs, agent frameworks, MCP servers, tool design, multi-agent architecture, memory, RAG, agent evals, agent observability, voice agents, agent/chat UIs).
All repos cloned and checked on 2026-12-16. Each pack's pinned commit and license are in its SOURCE.md.

## CORE preset (no overlaps)

| Job | Core skill(s) | Pack |
|---|---|---|
| Claude API / Anthropic SDK / Managed Agents | claude-api | claude-api--skills--anthropic |
| Build MCP servers, MCP Apps UIs, MCPB bundles | build-mcp-server, build-mcp-app, build-mcpb | mcp-servers--claude-plugins-official--anthropic |
| LangChain / LangGraph / Deep Agents | langchain-build-agent | langchain-agents--langchain-skills--langchain-ai |
| TypeScript LLM features + chat UI (AI SDK / useChat) | ai-sdk | ai-sdk--ai--vercel |
| OpenAI Agents SDK | agents-sdk (install as openai-agents-sdk) | openai-agents-sdk--plugins--openai |
| Google ADK | google-agents-cli-adk-code | google-adk--agents-cli--google |
| Gemini Developer API | gemini-api-dev | gemini-api--gemini-skills--google-gemini |
| Pydantic AI | building-pydantic-ai-agents | pydantic-ai--skills--pydantic |
| Mastra | mastra | mastra--skills--mastra-ai |
| CrewAI | getting-started, design-agent, design-task (install with crewai- prefix) | crewai--skills--crewaiinc |
| Microsoft Agent Framework | agent-framework-builder-python, agent-framework-builder-dotnet | microsoft-agent-framework--agent-framework--microsoft |
| Voice agents | building-livekit-agents, testing-livekit-agents | voice-agents--agent-skills--livekit |
| Agent observability (framework-neutral) | langfuse | agent-observability--skills--langfuse |
| Multi-agent architecture, memory, tool design, agent evals / LLM-as-judge | multi-agent-patterns, memory-systems, tool-design, evaluation (install as agent-evaluation), advanced-evaluation | agent-architecture--agent-skills-for-context-engineering--muratcankoylan |
| RAG / retrieval | rag-implementation, hybrid-search-implementation, embedding-strategies | rag-retrieval--agents--wshobson |

Framework skills sit side by side in CORE because each one triggers only on its own framework. Three of them have broad triggers and can compete: claude-api (any provider-unstated LLM task), ai-sdk (any TypeScript AI feature) and google-agents-cli-workflow (any "build a new agent", so it is kept out of CORE). If a lean CORE is wanted, keep claude-api + ai-sdk + the MCP trio + the framework-neutral skills and add framework packs on demand.

## Overlap groups

### 1. Building MCP servers
- **Winner: build-mcp-server (+ build-mcp-app, build-mcpb)**, from anthropics/claude-plugins-official `plugins/mcp-server-dev`.
- Why: the official MCP docs ("Build with Agent Skills") point to this set. It starts with discovery (remote HTTP vs MCPB vs stdio, auth, elicitation, how many tools), covers tool-design patterns for large APIs (search+execute), and hands off to two skills that don't overlap with it: MCP Apps widgets and MCPB packaging. It is also the newer of the two (2026-12-15).
- Alternative, kept but not CORE: **mcp-builder** (anthropics/skills). Keep it for its Python FastMCP / TypeScript SDK implementation guides and its `scripts/evaluation.py` MCP eval harness.
- Also overlapping: OpenAI **build-chatgpt-app** (MCP server + widget UI, aimed at ChatGPT). It is kept as a non-core alternative to build-mcp-app for ChatGPT targets. cloudflare/skills `agents-sdk` (MCP servers on Workers) was left out.
- Third-party mcp-builder copies (LeanMCP/skills, skills.sh entries) were rejected as mirrors or derivatives.

### 2. Agent evaluation / LLM-as-judge
- **Winner (framework-neutral): evaluation + advanced-evaluation** (muratcankoylan). evaluation covers system-level eval design (deterministic checks, regression suites, rubrics). advanced-evaluation covers judge mechanics (direct scoring, pairwise, calibration, bias mitigation). The two complement each other.
- Kept as framework-specific options (non-core): langchain-agent-experiments + langchain-eval-engineering (LangSmith/Harbor), google-agents-cli-eval (ADK), logfire-evals (pydantic_evals), writing-livekit-evals / running-livekit-simulations (voice), crewAI evaluate-agent-app, and the eval guides inside claude-api (`shared/evals/`).
- Alternative: **llm-evaluation** (wshobson). Kept as non-core. It is more metrics-oriented (BLEU/ROUGE/BERTScore, human eval) and less agent-specific.

### 3. Agent observability / tracing
- **Winner (framework-neutral): langfuse** (langfuse/skills). It is open source, works with any framework through OTel, and covers traces, prompts, datasets, judges, dashboards and cost.
- Kept as vendor/framework-specific options (non-core): langchain-agent-tracing + langchain-agent-monitoring (LangSmith), logfire-instrumentation (Pydantic Logfire), google-agents-cli-observability (Cloud Trace / OTel).
- langchain-ai/langsmith-skills is superseded: every skill there is now a deprecated stub that redirects to langchain-skills.

### 4. LangChain / LangGraph
- **Winner: langchain-build-agent** (official, Deep Agents → LangGraph → LangChain, current APIs).
- Rejected: wshobson **langchain-architecture** (unofficial, overlaps). Also rejected: the 20 `.legacy/*` stubs in langchain-skills, and community LangGraph skills on aggregators.

### 5. RAG / retrieval
- **Winner: rag-implementation + hybrid-search-implementation + embedding-strategies** (wshobson). No official framework-neutral RAG skill exists. These are vendor-agnostic, current (2026) and split cleanly: pipeline, fusion/rerank, embeddings/chunking.
- Non-core in the same pack: vector-index-tuning (HNSW/quantization deep-dive).
- Rejected: wshobson similarity-search-patterns (overlaps rag-implementation + vector-index-tuning). Also rejected: run-llama skills (LlamaCloud-specific, see table).
- Related: memory-systems (muratcankoylan) covers agent long-term memory, not document retrieval, so it is not a duplicate.

### 6. Tool design for agents
- **Winner: tool-design** (muratcankoylan). It is framework-neutral: tool descriptions agents can route on, consolidating tool surfaces, actionable errors.
- Complementary, not duplicate: build-mcp-server `references/tool-design.md` (MCP-specific) and crewAI connect-tools-and-mcp (framework-specific).

### 7. Multi-agent architecture
- **Winner: multi-agent-patterns** (muratcankoylan). It covers supervisor/swarm/hierarchical design and when multiple agents are justified at all.
- Framework implementations stay in their packs: Deep Agents subagents (langchain-build-agent), ADK sub-agents (google-agents-cli-adk-code), Agent Framework orchestrations, CrewAI crews/flows.
- Out of scope: Claude Code subagent dispatching (superpowers dispatching-parallel-agents, wshobson agent-teams). AI-OPTIMIZER owns those.

### 8. Provider SDKs (Claude / OpenAI / Gemini / TypeScript multi-provider)
- No overlap by job: claude-api (Anthropic), agents-sdk (OpenAI Agents SDK), gemini-api-dev (Gemini Developer API) and ai-sdk (TypeScript, multi-provider) each target a different stack.
- Trigger conflict: claude-api and ai-sdk both claim provider-unstated LLM work in TypeScript. claude-api has an explicit SKIP rule for other providers. ai-sdk prefers itself over raw provider SDKs. Users who standardise on one should keep only that one in CORE.
- Gemini: the **gemini-api-dev winner** (google-gemini/gemini-skills, Developer API) beat google/skills `skills/cloud/gemini-api`, which is Vertex/Google Cloud-only and needs GCP billing. The google/skills version is the documented alternative for GCP users.

### 9. Voice agents
- **Winner: LiveKit** (livekit/agent-skills, 10 skills, MIT, active 2026-12). It covers the full lifecycle: build → test → simulate → eval → operate → improve.
- Alternatives: gemini-live-api-dev (Gemini Live API, raw realtime streaming) is kept non-core. pipecat-ai/skills was left out (see table).

### 10. Chat / agent UIs
- **Winner: ai-sdk** (useChat / AI SDK UI is part of the same skill).
- Framework-specific (non-core): crewAI build-chat-frontend (AG-UI), build-mcp-app (MCP Apps widgets), build-chatgpt-app (ChatGPT Apps SDK).

## Considered and left out

| Source | Reason |
|---|---|
| langchain-ai/langsmith-skills | Deprecated: all 7 skills are stubs that redirect to langchain-ai/langchain-skills (taken instead). |
| langchain-ai/langchain-skills `skills/.legacy/*`, `config/skills/*` | Retired redirect stubs and config copies. |
| openai/skills | Repo deprecated in favour of openai/plugins. |
| openai/plugins `openai-platform-api-key`, `openai-api-troubleshooting`, `chatgpt-app-submission` | Codex-specific credential flow / troubleshooting router / store submission. Not agent-building. |
| openai/plugins `plugins/vercel/skills/ai-sdk`, `plugins/cloudflare/*`, vercel-labs/vercel-plugin `ai-sdk` | Mirrors/redistributions. The original vercel/ai skill was taken instead. |
| vercel/ai other `skills/*` (add-provider-package, update-provider-models, adr-skill, ...) | Internal contributor skills for the vercel/ai monorepo. |
| google/skills `skills/cloud/gemini-api`, `gemini-live-api`, `gemini-interactions-api`, `gemini-agents-api` | Official but Vertex/Google Cloud-oriented (needs GCP billing). Alternative to gemini-api-dev; not taken to avoid redundancy. |
| google-gemini/gemini-skills `gemini-api-cli`, `gemini-omni-flash-api`, `genie-4-live-world` | Media generation / world simulation, not agent building. |
| google/adk-docs `.agents/skills/*` | Maintainer-internal doc review skills. The official ADK user skills live in google/agents-cli (taken). |
| cloudflare/skills `agents-sdk` | Official but platform-specific (Workers/Durable Objects). Folder name collides with OpenAI agents-sdk. Better placed in BACKEND/serverless. The building-ai-agent-on-cloudflare / building-mcp-server-on-cloudflare skills listed by aggregators no longer exist in the repo. |
| pipecat-ai/skills (init, deploy, talk) | Thin (35–187 lines), last commit 2026-07-13, generic folder names (init/deploy/talk). LiveKit covers voice agents more completely. |
| run-llama/llamaparse-agent-skills (llamaparse, llamacloud-index, liteparse) | Official MIT, but tied to the paid LlamaCloud / LlamaParse service. Document parsing overlaps doc/PDF skills in other categories. No official LlamaIndex framework-building skill exists. Optional add-on for LlamaCloud users. |
| run-llama/vibe-llama `documentation/skills/*` | Stale (2025-11). Frontmatter `name` values are free-text sentences, not valid skill names. Superseded by llamaparse-agent-skills. |
| mastra-ai/skills `mastra-factory` | Operates the hosted Mastra Factory product, not agent building. |
| pydantic/skills `migrating-*-to-pydantic-ai` (8) | One-off migration helpers. Can be added on demand. |
| pydantic/skills `logfire-coding-agents`, `logfire-codex-connection`, `logfire-ui` | Instrument the coding agent itself (AI-OPTIMIZER) or open Codex browser views. |
| pydantic/skills `pydantic`, `logfire-frontend`, `logfire-infrastructure`, `logfire-gateway`, `logfire-query`, `logfire-setup` | General validation library / general observability (BACKEND / PRODUCTION-LEVEL). |
| muratcankoylan context-* skills (context-fundamentals, -degradation, -compression, -optimization, filesystem-context, self-managed-context, compaction-control-profiling, long-horizon-prompting, latent-briefing, self-improvement-loops) | Context engineering / harness self-optimization. AI-OPTIMIZER owns this. |
| muratcankoylan `instruction-surface-security` | SECURITY category. |
| muratcankoylan `bdi-mental-states`, `examples/*`, `template/`, root `SKILL.md` collection | Niche research topic / examples / template / meta-collection. |
| wshobson/agents `langchain-architecture` | Superseded by official langchain-build-agent. |
| wshobson/agents `similarity-search-patterns` | Overlaps rag-implementation + vector-index-tuning. |
| wshobson/agents `llm-finetuning/*` | ML-DL category. |
| wshobson/agents `agent-teams/*` | Claude Code agent-team orchestration (AI-OPTIMIZER). |
| anthropics/claude-plugins-official `plugin-dev` (agent-development, mcp-integration, ...) | Claude Code plugin/subagent authoring (AI-OPTIMIZER). |
| anthropics/claude-plugins-official `agent-sdk-dev` | Contains only commands/ and agents/, no SKILL.md. |
| microsoft/skills | Azure SDK / Foundry skills. Cloud backend rather than agent framework (Agent Framework skills live in microsoft/agent-framework, taken). |
| huggingface/skills | Hub/CLI/training/jobs. ML-DL category. |
| miticojo/adk-skill, jbrache/skills, vamsiramakrishnan/adk-fluent | Unofficial ADK skills. Google's own google/agents-cli was taken. |
| dougtrajano/pydantic-ai-skills, jezweb/claude-skills openai-agents, LeanMCP/skills, majiayu000 pipecat, community langgraph/langfuse/langsmith skills on skills.sh / tessl / mcpservers.org | Unofficial or aggregator copies. Official originals taken instead. |

## Security review summary

Checked every kept skill folder (548 files). Grepped all of them for remote-script-to-shell pipes, base64/obfuscated decoding, eval/exec, env-var harvesting, outbound POSTs, and permission/safety bypass phrases (dangerously*, bypassPermissions, --no-verify, skip-permissions). Read all bundled scripts (.py/.mjs/.ts).

What turned up, all judged benign:
- **claude-api:** probe scripts read ANTHROPIC_API_KEY and talk only to the Anthropic base URL. Their base64 decode only redacts proxy credentials from error text. One curl downloads the official `ant` CLI binary from github.com/anthropics releases (not piped to a shell).
- **mcp-builder:** connections.py / evaluation.py are standard MCP client and eval code.
- **mastra:** provider-registry.mjs GETs the model list from the official Mastra gateway.
- **build-chatgpt-app:** the scaffold script writes a localhost MCP server template.
- **langfuse:** pre-approves curl to langfuse.com and read-only `npx @langfuse/cli` calls.
- **Python reference scripts** (crewAI, langchain-eval-engineering, muratcankoylan, wshobson) are local-only: no network, no subprocess, no credential access. The only env writes are crewAI tests disabling telemetry.
- **gemini-api-dev:** base64 is used only to decode returned images and audio.

Nothing was rejected on security grounds. Caveat: the observability skills (langfuse, LangSmith, Logfire) read user trace data, so treat trace content as untrusted input (indirect prompt-injection surface).
