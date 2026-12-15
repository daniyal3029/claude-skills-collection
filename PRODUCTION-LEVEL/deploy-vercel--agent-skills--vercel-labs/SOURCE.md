# agent-skills (vercel-labs)

**What it does:** Vercel's official skills to deploy apps to Vercel (preview by default, production only on request) and to run a data-backed cost and performance optimization of deployed projects.

| | |
|---|---|
| Source | https://github.com/vercel-labs/agent-skills |
| Commit | `18e8440f8e9eebe072fe1617bf19af957e942a97` (2026-12-11) |
| License | MIT (README License section; no LICENSE file) |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `deploy-to-vercel`
- `vercel-optimize`

## Notes
Same repo FRONTEND uses for react-best-practices: different skills, no duplication. Needs the Vercel CLI and a logged-in account (vercel-optimize also needs project access, and Observability Plus helps). vercel-optimize is non-core and heavy: Node .mjs scripts that shell out only to the vercel CLI via execFile, checked, no other network or eval. Excluded: vercel-cli-with-tokens, which tells the agent to printenv VERCEL_TOKEN and grep .env, putting secrets into the transcript. The repo has no LICENSE file, only 'MIT' in the README. That is fine to redistribute, but credit Vercel.
