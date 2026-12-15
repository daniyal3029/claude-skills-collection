# skills (trailofbits)

**What it does:** Trail of Bits audit toolkit: Semgrep/CodeQL scans with SARIF processing, security diff review, footgun/secure-defaults analysis, dependency supply-chain audit, variant hunting, false-positive verification, AI-agent GitHub Actions audit and property-based testing.

| | |
|---|---|
| Source | https://github.com/trailofbits/skills |
| Commit | `c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5` (2026-12-10) |
| License | CC-BY-SA-4.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `semgrep`
- `codeql`
- `sarif-parsing`
- `differential-review`
- `sharp-edges`
- `supply-chain-risk-auditor`
- `variant-analysis`
- `fp-check`
- `agentic-actions-auditor`
- `property-based-testing`
- `semgrep-rule-creator`
- `constant-time-analysis`
- `cvss-scoring`
- `vulnerability-triage-brocards`

## Notes
Prereqs: semgrep CLI (run-scans.sh forces --metrics=off), codeql CLI, python3+uv, git; optional gh (token only sent to api.github.com), pip-audit (run with --no-deps --disable-pip). Supply-chain auditor calls OSV, npm, PyPI, proxy.golang.org, deps.dev, api.github.com, scorecard.dev. CC-BY-SA: keep attribution + share-alike. Plugin coupling: fp-check deep mode uses plugin agents (plugins/fp-check/agents) and Stop/SubagentStop prompt hooks; differential-review/sharp-edges/variant-analysis have optional plugin agents/commands (/variant-analysis:variants workflow) but work standalone; constant-time-analysis runs {baseDir}/ct_analyzer which lives at plugins/constant-time-analysis/ct_analyzer (outside the skill folder; copy it in). Folder names semgrep/codeql are generic: rename (e.g. tob-semgrep, tob-codeql) if Semgrep/GitHub alternatives are also installed. Non-core: semgrep-rule-creator, constant-time-analysis, cvss-scoring, vulnerability-triage-brocards. Skipped: audit-context-building (only routes to plugin command/agents), insecure-defaults (now a command+workflow, no SKILL.md), c-review/rust-review/zeroize-audit/semgrep-rule-variant-creator (depend on plugin-root workflows/agents), trailmark (needs trailmark tool), spec-to-code-compliance, burpsuite-project-parser, firebase-apk-scanner, dwarf-expert, yara-authoring (malware detection), open-sourcing/patching-bugs/post-patch-validation/regression-hunt/mutation-testing (PRODUCTION-LEVEL), dev/productivity plugins. Full function: /plugin marketplace add trailofbits/skills.
