# claude-plugins-official (anthropic)

**What it does:** Anthropic's mcp-server-dev skills (the set the official MCP docs point to): choose deployment model (remote HTTP / MCPB / stdio), tool-design pattern, auth and elicitation, then build interactive MCP Apps widgets and package local servers as MCPB bundles.

| | |
|---|---|
| Source | https://github.com/anthropics/claude-plugins-official |
| Commit | `2495147df4e7bba2ecf3365c8ddd2a5e0e3bf7c5` (2026-12-15) |
| License | Apache-2.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `build-mcp-server`
- `build-mcp-app`
- `build-mcpb`

## Notes
Sparse checkout of plugins/mcp-server-dev. build-mcp-server is the entry point and hands off to build-mcp-app and build-mcpb (complementary, not overlapping). build-mcp-server tells the agent to fetch https://claude.com/docs/llms-full.txt first (official Anthropic docs). Instruction-only skills (SKILL.md + references, no scripts); the local-security reference actively warns against exec()/shell=True. Winner over anthropics/skills mcp-builder for the 'build an MCP server' job.
