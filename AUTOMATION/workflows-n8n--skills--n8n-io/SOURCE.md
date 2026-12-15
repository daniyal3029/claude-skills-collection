# skills (n8n-io)

**What it does:** Official n8n-team skills that teach the agent to design, build, debug and publish n8n workflows (expressions, Code nodes, loops/pagination, error handling, credentials, Data Tables, sub-workflows, AI nodes and n8n Agents) through n8n's built-in instance-level MCP server.

| | |
|---|---|
| Source | https://github.com/n8n-io/skills |
| Commit | `626f50fdf2934116eea2c5469339e03d2d524e83` (2026-11-11) |
| License | Apache-2.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `n8n-agents-official`
- `n8n-ai-nodes-official`
- `n8n-binary-and-data-official`
- `n8n-code-nodes-official`
- `n8n-credentials-and-security-official`
- `n8n-data-tables-official`
- `n8n-debugging-official`
- `n8n-error-handling-official`
- `n8n-expressions-official`
- `n8n-extending-mcp-official`
- `n8n-loops-official`
- `n8n-node-configuration-official`
- `n8n-subworkflows-official`
- `n8n-workflow-lifecycle-official`
- `using-n8n-skills-official`

## Notes
Prereq: n8n >= 2.2.0 (Cloud or self-hosted) with Settings > Instance-level MCP enabled and connected to the agent (the Claude plugin bundles the n8n-mcp HTTP connection + OAuth). using-n8n-skills-official is the router. Optional plugin hooks/ (SessionStart + PreToolUse/PostToolUse reminder shell scripts; local-only, reviewed) live outside the skill folders. Some descriptions use broad trigger words (API key, webhook, multi-step) but bodies are n8n-scoped. Folder names == frontmatter names. WINNER over czlonkowski/n8n-skills.
