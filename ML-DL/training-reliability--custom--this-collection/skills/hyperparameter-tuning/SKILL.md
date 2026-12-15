---
name: hyperparameter-tuning
description: "Tune a model's hyperparameters properly: choose what to tune and sensible search ranges for the model family (gradient boosting, neural nets, transformer or LoRA fine-tuning, classic scikit-learn), run an Optuna study with TPE, pruning and resumable SQLite storage, avoid validation overfitting and test leakage, analyse results, and write the best parameters back into the project config. Use when the user wants to tune, optimize or sweep hyperparameters, improve a model's score, pick a learning rate or batch size, or asks which settings to use for a model."
---

# Hyperparameter tuning

Goal: a better model on **held-out** data, reached with a sensible compute budget, with the winning settings saved in the project. Default tool: **Optuna**. If the project already uses W&B Sweeps, Ray Tune or Keras Tuner, use that instead and follow the same steps.

## 1. Before tuning
- **Baseline first.** Train with defaults, record the metric, and check the training pipeline is correct. Tuning can't fix a bug.
- **Fix the evaluation.** Pick one metric and direction (for example `val_f1`, maximize). Fix the split or CV folds and the seeds. The **test set is never used during tuning**: evaluate on it once, at the end.
- **Agree a budget** with the user: the number of trials or wall-clock time, and the GPU limits. Use cheap fidelity where possible: a data subset, fewer epochs, or early stopping.

## 2. What to tune (start small; 3–6 parameters matter most)
| Model family | Parameters (range, scale) |
|---|---|
| XGBoost / LightGBM / CatBoost | learning_rate 1e-3–0.3 log · num_leaves 16–256 or max_depth 3–12 · min_child_samples / min_child_weight · subsample 0.5–1 · colsample_bytree 0.5–1 · reg_alpha, reg_lambda 1e-8–10 log · n_estimators high, with **early stopping** |
| Neural nets (training from scratch) | learning rate 1e-5–1e-2 log · weight_decay 1e-6–1e-1 log · batch size {32, 64, 128, 256} · warmup ratio 0–0.1 · dropout 0–0.5 · model width or depth (only if the budget allows) |
| Transformer fine-tuning / LoRA | learning rate 1e-5–5e-4 log (LoRA tolerates higher) · epochs 1–5 · LoRA r {8, 16, 32, 64}, alpha ≈ r–2r · warmup ratio · weight_decay · effective batch size (via gradient accumulation) |
| Random forest / extra trees | n_estimators 200–1000 · max_depth {None, 8–32} · min_samples_leaf 1–20 · max_features {sqrt, log2, 0.3–1.0} |
| SVM / logistic / ridge | C 1e-4–1e3 log · gamma 1e-5–1 log · penalty or l1_ratio |

Use a log scale for anything that spans orders of magnitude (learning rates, regularization). Prefer one learning-rate parameter over many coupled ones.

## 3. Run the study (resumable, with pruning)
```python
import optuna

def objective(trial):
    params = {
        "lr": trial.suggest_float("lr", 1e-5, 1e-2, log=True),
        "weight_decay": trial.suggest_float("weight_decay", 1e-6, 1e-1, log=True),
        "batch_size": trial.suggest_categorical("batch_size", [32, 64, 128]),
        "dropout": trial.suggest_float("dropout", 0.0, 0.5),
    }
    model, opt = build(params)                      # the user's existing code
    for epoch in range(MAX_EPOCHS):
        train_one_epoch(model, opt)
        score = evaluate(model)                     # validation only
        trial.report(score, epoch)
        if trial.should_prune():
            raise optuna.TrialPruned()
    return score

study = optuna.create_study(
    study_name="my-model-v1",
    storage="sqlite:///optuna.db",                  # survives crashes; rerun to continue
    load_if_exists=True,
    direction="maximize",
    sampler=optuna.samplers.TPESampler(seed=42),
    pruner=optuna.pruners.MedianPruner(n_startup_trials=5, n_warmup_steps=2),  # or HyperbandPruner
)
study.enqueue_trial(BASELINE_PARAMS)                # make sure defaults are evaluated
study.optimize(objective, n_trials=N, timeout=SECONDS, gc_after_trial=True)
```
- **Pruning integrations** (`pip install optuna-integration`): `LightGBMPruningCallback`, `XGBoostPruningCallback`, `PyTorchLightningPruningCallback`. For the HF Trainer, use `trainer.hyperparameter_search(backend="optuna", hp_space=..., n_trials=N, direction=...)`.
- **Parallel workers:** run the same script several times against shared storage. Use PostgreSQL or MySQL rather than SQLite for many workers.
- **Logging:** send each trial to the project's tracker (W&B, MLflow), with the trial number and params as config.
- **Long trials:** combine with the `training-checkpointing` skill.

## 4. Analyse before accepting the result
- Check `optuna.importance.get_param_importances(study)`, and look at the optimization history and parallel-coordinate plots (`optuna.visualization`).
- **Boundary check:** if a best value sits at the edge of its range, widen the range and continue the same study.
- **Noise check:** retrain the top 3 configurations with 3 seeds each. Choose by the mean, and report the spread. A 0.2% gain inside the seed noise isn't a gain.
- Too many trials on a small validation set overfit it. Prefer CV, or keep the trial count proportional to the data.

## 5. Finish
1. Retrain the winner (optionally on train+validation) with the final epoch count, then evaluate **once** on the test set.
2. **Write the best parameters back** into the project's config file (YAML, JSON, or the Hydra config), with a comment giving the study name, trial number, validation score, and date. Don't leave them only in a notebook.
3. Report to the user: a baseline-versus-tuned table (validation and test), the most important parameters, the compute used, and how to continue the study (`rerun the script; load_if_exists=True resumes it`).

Alternatives in this collection: `optim-agent` (the agent proposes each trial itself, which is useful when trials are few and expensive) and `wandb-primary` (W&B Sweeps).
