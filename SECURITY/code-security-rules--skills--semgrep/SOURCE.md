# skills (semgrep)

**What it does:** Official Semgrep skills (beta): secure-coding rules generated from Semgrep's open rules (OWASP, IaC, 15+ languages), OWASP LLM Top 10 guidance, and running Semgrep scans/writing rules.

| | |
|---|---|
| Source | https://github.com/semgrep/skills |
| Commit | `68177b8830f96cd9d10dacbb14dde2566360503d` (2026-07-27) |
| License | Semgrep Rules License v1.0 |
| Re-hosted in this repo | no: the installer downloads it from the source at the pinned commit (see upstream.json) |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `code-security`
- `llm-security`
- `semgrep`

## Notes
LINK ONLY: Semgrep Rules License forbids distributing the rules or offering them to others; internal use only. Semgrep README calls it beta, auto-generated from rules. code-security overlaps codeguard; semgrep overlaps ToB semgrep (name collision); llm-security is the most distinct piece (see agamm owasp-security for a redistributable LLM/agentic option). No scripts.

**Renamed by this collection:** `semgrep` → `semgrep-official` (renamed to avoid a clash).
