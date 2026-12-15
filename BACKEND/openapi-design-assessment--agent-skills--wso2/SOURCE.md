# agent-skills (wso2)

**What it does:** Design OpenAPI 3.x specs from scratch through a guided flow, then assess and auto-fix them for REST design quality, OWASP API Top 10 security and AI-agent readiness, with Spectral lint rules and an HTML report.

| | |
|---|---|
| Source | https://github.com/wso2/agent-skills |
| Commit | `50e9834c66d629b35b821ffc361fc73470428a3a` (2026-12-02) |
| License | Apache-2.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `api-design`

## Notes
Folder name 'api-design' is generic; frontmatter name is api-design, so keep it (no clash with wshobson's api-design-principles) or copy as openapi-design. Assessment needs Node.js plus Spectral CLI (npm i -g @stoplight/spectral-cli); design mode needs nothing. scripts/assess.js reviewed: runs only 'spectral --version' and 'spectral lint' via spawnSync, writes a local self-contained HTML report, can open it in the browser; no network calls, no env access. Custom Spectral functions are pure JS rule checks. Grounded in WSO2 REST guidelines but vendor-neutral; skipped api-publish (WSO2 platform).
