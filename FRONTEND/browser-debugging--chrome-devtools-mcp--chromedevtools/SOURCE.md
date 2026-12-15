# Chrome DevTools official skills

**What it does:** Real browser measurement through Chrome DevTools: accessibility debugging, LCP debugging, memory-leak hunting, opening an element in DevTools, and CLI automation.

| | |
|---|---|
| Source | https://github.com/ChromeDevTools/chrome-devtools-mcp (folder `skills/`) |
| Commit | `57eb74e3c917bbd9965a556230a962f35d92e49a` (2026-12-15) |
| License | BSD-3-Clause (Chromium Authors) |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `a11y-debugging`
- `chrome-devtools`
- `chrome-devtools-cli`
- `debug-optimize-lcp`
- `inspect-in-devtools`
- `memory-leak-debugging`
- `troubleshooting`

## Notes
**Requires the Chrome DevTools MCP server.** In Claude Code: `/plugin marketplace add ChromeDevTools/chrome-devtools-mcp`, then `/plugin install chrome-devtools-mcp@chrome-devtools-plugins`. The plugin bundles these same skills, so use either the plugin or this folder, not both. Overlaps `playwright-cli` for browser automation: Playwright is better for screenshots and flows, DevTools for performance and memory profiling. `cookie-debugging` was skipped.
