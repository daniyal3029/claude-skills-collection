# ai (vercel)

**What it does:** Official Vercel AI SDK skill for TypeScript LLM features and agents (generateText/streamText, ToolLoopAgent, structured output, tools, embeddings, speech, useChat chat UIs) that forces the agent to read the version-matched docs bundled in node_modules/ai; plus the v6-to-v7 migration skill.

| | |
|---|---|
| Source | https://github.com/vercel/ai |
| Commit | `3dfe5a9476aa464d48b0f327b09caf9ebb0027c1` (2026-12-15) |
| License | Apache-2.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `ai-sdk`
- `migrate-ai-sdk-v6-to-v7`

## Notes
Sparse checkout of skills/. The other folders under skills/ (add-provider-package, update-provider-models, capture-api-response-test-fixture, adr-skill, etc.) are internal contributor skills for the vercel/ai monorepo and were NOT taken. ai-sdk description is intentionally broad for TypeScript ('prefer AI SDK over raw provider SDKs') and can compete with claude-api in TS projects. Instruction-only (single SKILL.md). Mirrors in openai/plugins (plugins/vercel/skills/ai-sdk) and vercel-labs/vercel-plugin are not used.
