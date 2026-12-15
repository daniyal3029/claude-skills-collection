# plugin-claude (getsentry)

**What it does:** Sentry's official skills: instrument any platform (errors, tracing, logs, metrics, profiling, crons), debug and fix production issues end to end, wire up releases and deploy tracking in CI, and make stack traces readable (source maps, dSYM, ProGuard).

| | |
|---|---|
| Source | https://github.com/getsentry/plugin-claude |
| Commit | `d2388177a1d6b2726d55befcb829908bda149ed8` (2026-12-01) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `sentry-instrument`
- `sentry-debug-issue`
- `sentry-setup-releases`
- `sentry-fix-stack-traces`
- `sentry-get-started`
- `sentry-create-alert`
- `sentry-otel-exporter-setup`

## Notes
Source of truth is getsentry/sentry-for-ai (src/skills), but those folders need a build step that pulls in references.yml. getsentry/plugin-claude is Sentry's generated, self-contained Claude Code distribution of the same skills, so take the folders from here (or install with 'claude plugin install sentry@claude-plugins-official'). Needs a Sentry account and auth token, the Sentry MCP server (mcp.sentry.dev) for debug-issue, and sentry-cli/npx @sentry/wizard for setup. sentry-create-alert calls the Sentry REST API with curl using the user's token. Skipped: sentry-snapshots-cocoa (niche) and the old sentry-for-ai/skills-legacy tree. Security check: only official sentry.io endpoints and npm packages.
