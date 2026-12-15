# awesome-copilot (github)

**What it does:** GitHub-hosted skills that triage a red CI check from evidence (bug, flaky, environment, or pipeline), audit GitHub Actions for wasted minutes and cost, write blameless Google-SRE-format postmortems, and run a SemVer plus Keep-a-Changelog release.

| | |
|---|---|
| Source | https://github.com/github/awesome-copilot |
| Commit | `ecb02268b515947916b88e818aa253de7cab48e0` (2026-12-15) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `diagnose-ci-gate`
- `github-actions-efficiency`
- `incident-postmortem`
- `github-release`

## Notes
Huge repo, so clone sparse (git sparse-checkout set skills). It is GitHub's own community-contributed collection: the original home of these skills, not a mirror. Needs gh CLI and git. github-release is non-core because it overlaps addyosmani git-workflow-and-versioning on SemVer and changelogs; use it when you want a step-by-step release PR procedure. Skipped: github-actions-hardening (SECURITY), multi-stage-dockerfile (docker wins), create-architectural-decision-record (addyosmani wins), refactor*, git-commit, and the language-specific testing skills. Security check: markdown references only, and incident-postmortem forbids inventing facts.
