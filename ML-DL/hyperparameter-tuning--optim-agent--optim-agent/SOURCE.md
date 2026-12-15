# optim-agent (optim-agent)

**What it does:** Agent-as-sampler hyperparameter/config tuning: the agent reads the code, defines objective/budget, runs a baseline, then proposes and records sequential trials via an Optuna-style ask/tell API with resumable JSON storage, failed/pruned states and a reproducible final report.

| | |
|---|---|
| Source | https://github.com/Optim-Agent/optim-agent |
| Commit | `39e5f94b5e19d041a9175407ac0ea41c101d100e` (2026-08-15) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `optim-agent`

## Notes
The skill is the repo-root SKILL.md (name optim-agent); install by copying only SKILL.md (+LICENSE) into a folder named optim-agent - plugins/optim-agent/** are 9-line pointer stubs back to the root file. Requires pip install optim-agent (PyPI) and Python. Community project (~790 stars), not an official Optuna/Ray product. Package code reviewed: only subprocess use is invoking the local claude/codex/opencode CLI for its optional AgentSampler mode; no network/exfiltration code.
