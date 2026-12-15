# skills (socketdev)

**What it does:** Socket.dev supply-chain skills: vet a package before adding it (malware, alerts, CVEs, scores), dependency scans, and fix workflows (upgrade, replace, patch, remove), plus CLI/CI/MCP setup.

| | |
|---|---|
| Source | https://github.com/socketdev/skills |
| Commit | `0c7960aa893bb586373f9df9a19faf14b4deb24c` (2026-12-15) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `socket-inspect`
- `socket-scan`
- `socket-fix`
- `socket-setup`
- `socket-connect`

## Notes
Vendor opt-in (no core): needs Socket account; runs Socket CLI via 'pnpm dlx socket' (unpinned latest) and @socketsecurity/socket-patch; socket-connect uses hosted MCP at mcp.socket.dev (OAuth). Skills tell agent never to print tokens. Nested sub-skills ship inside parent folders: socket-scan/socket-scan-setup, socket-fix/socket-dep-{cleanup,patch,replace,upgrade} - copy whole folders. Skipped: socket-release (Socket-internal publishing kit, disable-model-invocation), .codex-plugin metadata.
