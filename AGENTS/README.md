# AGENTS: Agents skills

Building AI agents and LLM apps: the Claude API, MCP servers and apps, agent frameworks (LangChain/LangGraph, Vercel AI SDK, OpenAI Agents SDK, Google ADK, Pydantic AI, Mastra, CrewAI, Microsoft Agent Framework), multi-agent architecture, memory, tool design, RAG, voice agents, evaluation and tracing.

**16 packs, 73 skills.** Every pack comes from the original author or official organization, pinned to an exact commit. Folder name = `<what-it-does>--<project>--<owner>`; each folder has `SOURCE.md` (repo, commit, license, notes), the upstream `LICENSE`, and `skills/<name>/SKILL.md`.

## Install

Run from the root of this repo. `--project` installs into the current project's `.claude/skills/`; leave it out to install for your user (`~/.claude/skills/`).

```bash
python3 install.py --category AGENTS --preset core --project   # recommended: one best skill per job, no overlaps (27 skills)
python3 install.py --category AGENTS --preset core --project --lean   # same skills, but only 3 load automatically; the rest run with /name
python3 install.py --category AGENTS --pack <pack-folder> --project   # one whole pack
python3 install.py --category AGENTS --skill <skill-name> --project   # one skill
```

Don't install the whole category. Every installed skill's description is loaded into every session, so extra skills cost tokens and can trigger on the wrong task. [OVERLAPS.md](OVERLAPS.md) explains which skill wins each job and why. Skills in **bold** below are in the core preset.

## Presets

| Preset | Skills |
|---|---|
| `auto (always-on in --lean)` | `explain-agents`, `multi-agent-patterns`, `build-mcp-server` |
| `core` | `explain-agents`, `build-mcp-server`, `build-mcp-app`, `build-mcpb`, `langchain-build-agent`, `ai-sdk`, `agents-sdk`, `google-agents-cli-adk-code`, `gemini-api-dev`, `building-pydantic-ai-agents`, `mastra`, `getting-started`, `design-agent`, `design-task`, `agent-framework-builder-python`, `agent-framework-builder-dotnet`, `building-livekit-agents`, `testing-livekit-agents`, `langfuse`, `multi-agent-patterns`, `memory-systems`, `tool-design`, `evaluation`, `advanced-evaluation`, `rag-implementation`, `hybrid-search-implementation`, `embedding-strategies` |

## Packs

| Pack | What it does | Skills | Source | License |
|---|---|---|---|---|
| [project-explainer--custom--this-collection](project-explainer--custom--this-collection/) | Reads the current project and explains its AI agent / LLM side with file references, a diagram, one end-to-end flow, risks, and which skills from this collection to… | **`explain-agents`** | Written for this collection (no upstream repo) | MIT |
| [agent-architecture--agent-skills-for-context-engineering--muratcankoylan](agent-architecture--agent-skills-for-context-engineering--muratcankoylan/) | Framework-neutral agent-architecture skills: supervisor/swarm/hierarchical multi-agent design, persistent agent memory (Mem0/Zep/Letta/LangMem comparison),… | **`advanced-evaluation`**, **`evaluation`**, `harness-engineering`, `hosted-agents`, **`memory-systems`**, **`multi-agent-patterns`**, `project-development`, **`tool-design`** | [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) | MIT |
| [agent-observability--skills--langfuse](agent-observability--skills--langfuse/) | Official Langfuse skill for framework-neutral, open-source LLM/agent observability: instrumentation, traces, prompt management, datasets, LLM-as-judge evals and… | **`langfuse`**, `migrate-to-langfuse` | [langfuse/skills](https://github.com/langfuse/skills) | MIT |
| [ai-sdk--ai--vercel](ai-sdk--ai--vercel/) | Official Vercel AI SDK skill for TypeScript LLM features and agents (generateText/streamText, ToolLoopAgent, structured output, tools, embeddings, speech, useChat… | **`ai-sdk`**, `migrate-ai-sdk-v6-to-v7` | [vercel/ai](https://github.com/vercel/ai) | Apache-2.0 |
| [claude-api--skills--anthropic](claude-api--skills--anthropic/) | Official Anthropic reference for building LLM apps and agents on the Claude API / Anthropic SDKs (11 languages): models, tool use, streaming, caching, MCP connector,… | `claude-api`, `mcp-builder` | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| [crewai--skills--crewaiinc](crewai--skills--crewaiinc/) | Official CrewAI skills (crewai 1.15.x): architecture choice and scaffolding, agent/task design, Flows, conversational agents, AG-UI chat frontends, tools and MCP,… | `ask-docs`, `build-chat-frontend`, `build-conversational-agent`, `build-flow`, `call-deployed-crew`, `check-crewai-api`, `connect-tools-and-mcp`, `deploy-to-amp`, **`design-agent`**, **`design-task`**, `evaluate-agent-app`, **`getting-started`**, `govern-agent-actions`, `publish-to-amp-org`, `test-crewai-project` | [crewAIInc/skills](https://github.com/crewAIInc/skills) | MIT |
| [gemini-api--gemini-skills--google-gemini](gemini-api--gemini-skills--google-gemini/) | Gemini team's skills for building apps on the Gemini Developer API (Interactions API: text, chat, streaming, function calling, structured output, managed agents, Deep… | **`gemini-api-dev`**, `gemini-live-api-dev` | [google-gemini/gemini-skills](https://github.com/google-gemini/gemini-skills) | Apache-2.0 |
| [google-adk--agents-cli--google](google-adk--agents-cli--google/) | Google's official ADK (Agent Development Kit) skill suite: write ADK agent code in Python/Go/Java/Kotlin/TS (tools, callbacks, sub-agents, graph workflows, MCP, Live… | **`google-agents-cli-adk-code`**, `google-agents-cli-deploy`, `google-agents-cli-eval`, `google-agents-cli-observability`, `google-agents-cli-publish`, `google-agents-cli-scaffold`, `google-agents-cli-workflow` | [google/agents-cli](https://github.com/google/agents-cli) | Apache-2.0 |
| [langchain-agents--langchain-skills--langchain-ai](langchain-agents--langchain-skills--langchain-ai/) | Official LangChain skills: build agents with Deep Agents / LangGraph / LangChain, add LangSmith tracing, offline experiments and evaluators, production… | `langchain-agent-experiments`, `langchain-agent-monitoring`, `langchain-agent-tracing`, **`langchain-build-agent`**, `langchain-eval-engineering`, `langchain-managed-deep-agents` | [langchain-ai/langchain-skills](https://github.com/langchain-ai/langchain-skills) | MIT |
| [mastra--skills--mastra-ai](mastra--skills--mastra-ai/) | Official Mastra (TypeScript agent framework) skill: agents, workflows, tools, memory, workspaces and storage with current APIs, routing to references for remote docs… | **`mastra`** | [mastra-ai/skills](https://github.com/mastra-ai/skills) | Apache-2.0 |
| [mcp-servers--claude-plugins-official--anthropic](mcp-servers--claude-plugins-official--anthropic/) | Anthropic's mcp-server-dev skills (the set the official MCP docs point to): choose deployment model (remote HTTP / MCPB / stdio), tool-design pattern, auth and… | **`build-mcp-app`**, **`build-mcp-server`**, **`build-mcpb`** | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Apache-2.0 |
| [microsoft-agent-framework--agent-framework--microsoft](microsoft-agent-framework--agent-framework--microsoft/) | Microsoft's official builder skills for Microsoft Agent Framework apps in Python and .NET: agents, harness agents, workflows/orchestrations, declarative definitions,… | **`agent-framework-builder-dotnet`**, **`agent-framework-builder-python`** | [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | MIT |
| [openai-agents-sdk--plugins--openai](openai-agents-sdk--plugins--openai/) | Official OpenAI skills to build, run, evaluate and locally deploy OpenAI Agents SDK apps (Python/TS, SandboxAgent, function tools, eval harness) and to scaffold… *(downloaded from the author at install time; license does not allow re-hosting)* | **`agents-sdk`**, `build-chatgpt-app` | [openai/plugins](https://github.com/openai/plugins) | agents-sdk: none |
| [pydantic-ai--skills--pydantic](pydantic-ai--skills--pydantic/) | Official Pydantic skills to build type-safe Python agents with Pydantic AI (tools, capabilities, structured output, streaming, testing), extend them with… | **`building-pydantic-ai-agents`**, `logfire-evals`, `logfire-instrumentation`, `pydantic-ai-harness` | [pydantic/skills](https://github.com/pydantic/skills) | MIT |
| [rag-retrieval--agents--wshobson](rag-retrieval--agents--wshobson/) | Framework-neutral RAG and retrieval skills from wshobson's llm-application-dev plugin: RAG pipelines and vector DB choice, hybrid vector+keyword search with… | **`embedding-strategies`**, **`hybrid-search-implementation`**, `llm-evaluation`, `prompt-engineering-patterns`, **`rag-implementation`**, `vector-index-tuning` | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| [voice-agents--agent-skills--livekit](voice-agents--agent-skills--livekit/) | Official LiveKit skills to build, test, debug, simulate, evaluate, deploy and continuously improve real-time voice/chat AI agents with LiveKit Agents (Python/Node)… | **`building-livekit-agents`**, `debugging-livekit-agents`, `improving-livekit-agents`, `operating-livekit-agents`, `reading-livekit-docs`, `reviewing-livekit-eval-results`, `running-livekit-simulations`, **`testing-livekit-agents`**, `writing-livekit-evals`, `writing-livekit-scenarios` | [livekit/agent-skills](https://github.com/livekit/agent-skills) | MIT |

## Start here

Install the core preset, then ask Claude to **explain this project**. The custom `explain-agents` skill reads the repo and writes an overview with diagrams, citing `path:line`, and suggests which other skills in this category fit the project.
