# awesome-copilot (github)

**What it does:** GitHub platform security setup: secret scanning and push protection (custom patterns, alert triage, blocked pushes), Dependabot configuration, CodeQL code-scanning workflows, plus STRIDE-A threat model and security-review alternatives.

| | |
|---|---|
| Source | https://github.com/github/awesome-copilot |
| Commit | `ecb02268b515947916b88e818aa253de7cab48e0` (2026-12-15) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `secret-scanning`
- `dependabot`
- `codeql`
- `threat-model-analyst`
- `security-review`

## Notes
Instruction-only, no scripts. awesome-copilot is GitHub's community-contributed collection (these files originate there). secret-scanning needs GitHub (free for public repos, Secret Protection for private). codeql (CI code-scanning config) folder collides with ToB codeql - rename github-codeql if added; non-core. threat-model-analyst (heavy STRIDE-A, ~5.4k lines refs) and security-review are alternatives to openai security-threat-model / getsentry security-review - non-core. Repo cloned sparse (skills/).

**Renamed by this collection:** `codeql` → `github-codeql` (renamed to avoid a clash); `security-review` → `github-security-review` (renamed to avoid a clash).
