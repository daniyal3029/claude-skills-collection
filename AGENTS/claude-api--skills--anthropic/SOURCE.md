# skills (anthropic)

**What it does:** Official Anthropic reference for building LLM apps and agents on the Claude API / Anthropic SDKs (11 languages): models, tool use, streaming, caching, MCP connector, Managed Agents, agent design, evals, cost/latency tuning and model migration.

| | |
|---|---|
| Source | https://github.com/anthropics/skills |
| Commit | `c82f95bc9d46711013adb11f692bcd915f559ce0` (2026-12-04) |
| License | Apache-2.0 (per-skill LICENSE.txt) |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `claude-api`
- `mcp-builder`

## Notes
Repo has no root LICENSE; both kept skills ship an Apache-2.0 LICENSE.txt (other skills in this repo such as docx/pdf/pptx/xlsx are source-available and NOT taken here). claude-api has a deliberately broad trigger (fires on any provider-unstated LLM task, skips when OpenAI/Gemini etc. are detected). mcp-builder is the ALTERNATIVE to build-mcp-server (claude-plugins-official): kept for its Python/TypeScript implementation guides and the scripts/evaluation.py MCP eval harness (needs anthropic + mcp pip packages and ANTHROPIC_API_KEY). Security: claude-api helper scripts (latency_probe.py, drop_block_probe.py, evals/*.mjs) only call the Anthropic API/base URL from env and redact credentials; one documented curl downloads the official ant CLI from github.com/anthropics releases (not piped to a shell).
