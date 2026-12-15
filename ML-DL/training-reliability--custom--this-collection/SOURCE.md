# Training reliability (custom)

**What it does:** Fills two gaps the research found no legitimate skill for: robust checkpointing with exact auto-resume, and disciplined hyperparameter tuning with Optuna.

| | |
|---|---|
| Source | Written for this collection (no upstream repo) |
| License | MIT (this repository) |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `training-checkpointing`
- `hyperparameter-tuning`

## Notes
Based on the official PyTorch, Lightning, Hugging Face Trainer, Keras, Orbax and Optuna APIs. `training-checkpointing` loads with `weights_only=True`. Note that `ml-training-recipes` (Orchestra) shows an unsafe `weights_only=False` example.
