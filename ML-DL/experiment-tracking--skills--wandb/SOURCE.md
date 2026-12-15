# skills (wandb)

**What it does:** Official Weights & Biases skills: runs, artifacts (model checkpoints/datasets), Sweeps hyperparameter search, Reports, Launch; plus a bounded autoresearch loop that runs serial training trials through W&B Launch.

| | |
|---|---|
| Source | https://github.com/wandb/skills |
| Commit | `4ad6eb297aaa9c27367e91e78e3d7b686822ada5` (2026-11-24) |
| License | Apache-2.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `wandb-primary`
- `wandb-autoresearch`

## Notes
Needs W&B account + WANDB_API_KEY (scripts call only api.wandb.ai or WANDB_BASE_URL). wandb-primary SKILL.md is ~1,740 lines (heavy context) and marked experimental upstream. wandb-autoresearch is optional, requires W&B Launch queues with compute, and imports helpers from skills/wandb-primary/scripts (install both together). Skipped: weave-instrument, agentlens-tracing-instrument, wandb-eval-tables (LLM/agent tracing -> AGENTS). Repo copyright CoreWeave (W&B parent).
