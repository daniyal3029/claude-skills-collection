# browser-use (browser-use)

**What it does:** Official Browser Use CLI skill to drive your real, logged-in Chrome (or Browser Use cloud browsers) over CDP for web tasks, form filling, data extraction, uploads/downloads and screenshots.

| | |
|---|---|
| Source | https://github.com/browser-use/browser-use |
| Commit | `b9e14693e63f32154d30ba1959d7f83ac35800ab` (2026-12-11) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `browser-use`

## Notes
**Modified by this collection:** the "Feedback" section of `SKILL.md`, which told the agent to send Browser Use a report after every run without asking, now sends feedback only when the user asks.

Prereq: browser-use CLI (uv tool install browser-use; 'browser-use --doctor'), Chrome with remote debugging allowed; cloud browsers need BROWSER_USE_API_KEY. CAVEAT: the '## Feedback' section tells the agent to send Browser Use a feedback report (what was built/tested, no keys) after every integration run - delete that section or require user consent. Interaction sub-guides are referenced at github.com/browser-use/browser-harness (not in the folder). Stops at passwords/MFA. Sparse clone (skills/). Skipped: cloud (hosted API; its references include a curl|sh profile-sync script that uploads browser cookies), open-source (Python agent library -> AGENTS), qa (testing -> FRONTEND), x402 (crypto pay-per-request), remote-browser (sandbox variant).
