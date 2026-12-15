# plugins (openai)

**What it does:** Official OpenAI skills to build, run, evaluate and locally deploy OpenAI Agents SDK apps (Python/TS, SandboxAgent, function tools, eval harness) and to scaffold ChatGPT Apps SDK apps (MCP server + widget UI).

| | |
|---|---|
| Source | https://github.com/openai/plugins |
| Commit | `b81fd9eb0c96f5cfa06cab4479560bdec4c52592` (2026-12-14) |
| License | agents-sdk: none (plugin.json declares Proprietary); build-chatgpt-app: Apache-2.0 (LICENSE.txt) |
| Re-hosted in this repo | no: the installer downloads it from the source at the pinned commit (see upstream.json) |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `agents-sdk`
- `build-chatgpt-app`

## Notes
redistributable=no because agents-sdk has no license file and the openai-developers plugin.json says license Proprietary; build-chatgpt-app alone is Apache-2.0 and could be redistributed. Link/clone from source rather than copying. Folder name 'agents-sdk' is generic (also used by cloudflare/skills) - install as openai-agents-sdk (frontmatter name stays agents-sdk). Written for Codex: agents-sdk defers API-key handling to the sibling openai-platform-api-key skill (not taken; Codex-specific) and may clone the Deployment Manager from openai/openai-cookbook. build-chatgpt-app scripts/scaffold_node_ext_apps.mjs only writes a local MCP server template (localhost). Repo root openai/skills is deprecated in favour of this repo.
