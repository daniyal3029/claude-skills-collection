# claude-plugins-official (anthropics)

**What it does:** Anthropic's Claude Security plugin: multi-agent codebase/diff scans with challenged findings, triage of other scanners' SARIF, patch generation, threat model, attack-surface audit, GitHub Action review and hosted findings.

| | |
|---|---|
| Source | https://github.com/anthropics/claude-plugins-official |
| Commit | `2495147df4e7bba2ecf3365c8ddd2a5e0e3bf7c5` (2026-12-15) |
| License | Proprietary (Anthropic Claude Security plugin license) |
| Re-hosted in this repo | no: the installer downloads it from the source at the pinned commit (see upstream.json) |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `claude-security`
- `threat-model`
- `attack-surface-analysis`
- `ci-review`
- `hosted`
- `install-cli`

## Notes
LINK ONLY: license allows internal use with Anthropic products only, forbids redistribution. Install: /plugin install claude-security@claude-plugins-official. Skills depend on plugin agents, workflows (scan.js, triage.js), hooks and scripts - not usable as copied folders. Live-view hook reads agent prompts and Claude Code settings (userConfig live_view, default on). Endpoints seen in scripts: Anthropic API, Bedrock, Azure AI. Repo marketplace LICENSE is Apache-2.0 but the plugin's own LICENSE overrides. Companion plugin security-guidance (Apache-2.0, hooks only, no SKILL.md) not listed.
