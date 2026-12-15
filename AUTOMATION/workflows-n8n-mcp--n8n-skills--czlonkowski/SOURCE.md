# n8n-skills (czlonkowski)

**What it does:** Popular community n8n pack (by the n8n-mcp author) for building, validating and fixing n8n workflows through the czlonkowski n8n-mcp MCP server, plus self-hosting and multi-instance guides.

| | |
|---|---|
| Source | https://github.com/czlonkowski/n8n-skills |
| Commit | `f370a6c7085e52ed9749c53820ff495584ecfbf2` (2026-12-09) |
| License | MIT (plus NOTICES-APACHE-2.0.txt for portions adapted from n8n-io/skills) |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `n8n-agents`
- `n8n-binary-and-data`
- `n8n-code-javascript`
- `n8n-code-python`
- `n8n-code-tool`
- `n8n-error-handling`
- `n8n-expression-syntax`
- `n8n-mcp-tools-expert`
- `n8n-multi-instance`
- `n8n-node-configuration`
- `n8n-self-hosting`
- `n8n-subworkflows`
- `n8n-validation-expert`
- `n8n-workflow-patterns`
- `using-n8n-mcp-skills`

## Notes
ALTERNATIVE to the official n8n-io pack (same job; install only one). Prereq: n8n-mcp MCP server + n8n API URL/key; bundled mcp.json points to the hosted third-party endpoint https://api.n8n-mcp.com/mcp (self-host via npx n8n-mcp to keep credentials local). n8n-self-hosting ships Docker Compose/Caddy/.env examples and init-data.sh (reviewed; local). Optional hooks/ outside skill folders. Router: using-n8n-mcp-skills.
