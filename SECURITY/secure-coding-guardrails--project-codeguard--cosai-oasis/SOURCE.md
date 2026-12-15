# project-codeguard (cosai-oasis)

**What it does:** CoSAI (OASIS) Project CodeGuard: secure-by-default rules the agent applies while writing or reviewing code (injection, authN/Z, sessions, secrets, crypto, certificates, uploads, supply chain, CI/containers, IaC, mobile, MCP), with a per-change Security Report.

| | |
|---|---|
| Source | https://github.com/cosai-oasis/project-codeguard |
| Commit | `219ab59b2eccf99f2763780dbbef90dceab097c6` (2026-12-07) |
| License | CC-BY-4.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `codeguard`
- `memory-safe-migration`
- `security-review`

## Notes
Instruction-only, no scripts. skills/codeguard is the released skill (README installs it to ~/.claude/skills/codeguard). Broad trigger (any code handling untrusted data) by design. sources/skills/security-review is a thin review workflow - alternative to getsentry security-review, non-core; memory-safe-migration (C/C++ to Rust/Go etc.) non-core. Folder name security-review collides with getsentry/github ones - rename (codeguard-security-review) if installed.

**Renamed by this collection:** `security-review` → `codeguard-security-review` (renamed to avoid a clash).
