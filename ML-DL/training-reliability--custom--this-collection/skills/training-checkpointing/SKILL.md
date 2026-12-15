---
name: training-checkpointing
description: "Add robust checkpointing and auto-resume to any model training run (PyTorch, Lightning, Hugging Face Trainer, Keras, JAX): periodic and on-preemption saves with atomic writes, keep last-K plus best, full state including optimizer, scheduler, AMP scaler and RNG, exact resume, rank-0 saving under DDP/FSDP, and safe loading (weights_only, safetensors). Use when training runs for more than a few minutes, when the user mentions epochs, checkpoints, resuming, crashes, preemption, spot instances or Colab disconnects, or when reviewing a training script."
---

# Training checkpointing and resume

A training run should survive a crash, a preemption or a closed laptop with at most a few minutes lost, and resume **exactly** where it stopped. Apply this to the user's existing training code. Don't rewrite their training loop.

## 1. Inspect first
Find the framework, the training loop, where the model, optimizer and scheduler are created, whether AMP or distributed training is used, and any existing save logic. Reuse the framework's built-in checkpointing when there is one (section 4). Write custom code only for plain PyTorch.

## 2. What a checkpoint must contain (full state)
| Item | Why |
|---|---|
| model `state_dict` (under DDP: `model.module.state_dict()`) | weights |
| optimizer `state_dict` | momentum and Adam moments; without them the resumed loss jumps |
| LR scheduler `state_dict` | keeps the schedule position |
| AMP `GradScaler` `state_dict` | keeps the loss-scale |
| `epoch`, `global_step`, batch index within the epoch | resume position |
| RNG states: Python, NumPy, torch CPU, all CUDA devices | reproducible shuffling, dropout and augmentation |
| best metric so far, plus the config or hyperparameters | to keep "best", and to know what produced it |
| sampler or dataloader state, if supported (for example `StatefulDataLoader`) | exact mid-epoch resume |

## 3. Plain PyTorch reference implementation
```python
import os, glob, random, signal, numpy as np, torch

def _rng_state():
    st = np.random.get_state()  # store as tensors so weights_only=True loading works
    return {"python": random.getstate(), "torch": torch.get_rng_state(),
            "cuda": torch.cuda.get_rng_state_all() if torch.cuda.is_available() else [],
            "numpy": (st[0], torch.from_numpy(st[1].copy()), st[2], st[3], st[4])}

def _set_rng_state(s):
    random.setstate(s["python"]); torch.set_rng_state(s["torch"])
    if s["cuda"]: torch.cuda.set_rng_state_all(s["cuda"])
    n = s["numpy"]; np.random.set_state((n[0], n[1].numpy(), n[2], n[3], n[4]))

def save_checkpoint(path, *, model, optimizer, scheduler=None, scaler=None, epoch, step, best_metric, config):
    state = {"model": (model.module if hasattr(model, "module") else model).state_dict(),
             "optimizer": optimizer.state_dict(),
             "scheduler": scheduler.state_dict() if scheduler else None,
             "scaler": scaler.state_dict() if scaler else None,
             "epoch": epoch, "step": step, "best_metric": best_metric,
             "config": config, "rng": _rng_state()}
    tmp = f"{path}.tmp"
    torch.save(state, tmp)
    os.replace(tmp, path)          # atomic: a crash mid-save never corrupts the last good checkpoint

def latest_checkpoint(ckpt_dir):
    files = sorted(glob.glob(os.path.join(ckpt_dir, "step_*.pt")), key=os.path.getmtime)
    return files[-1] if files else None

def load_checkpoint(path, *, model, optimizer, scheduler=None, scaler=None, device="cpu"):
    state = torch.load(path, map_location=device, weights_only=True)  # never unpickle arbitrary objects
    (model.module if hasattr(model, "module") else model).load_state_dict(state["model"])
    optimizer.load_state_dict(state["optimizer"])
    if scheduler and state["scheduler"]: scheduler.load_state_dict(state["scheduler"])
    if scaler and state["scaler"]: scaler.load_state_dict(state["scaler"])
    _set_rng_state(state["rng"])
    return state["epoch"], state["step"], state["best_metric"]

def prune(ckpt_dir, keep_last=3):
    files = sorted(glob.glob(os.path.join(ckpt_dir, "step_*.pt")), key=os.path.getmtime)
    for f in files[:-keep_last]:
        os.remove(f)                # best.pt is a separate file and is never pruned
```
Wire it in:
- **On start:** `ckpt = latest_checkpoint(dir)`. If one exists, load it and continue from `step + 1`. Log "resumed from …".
- **Every N steps or M minutes,** and at each epoch end: save `step_{step:08d}.pt`, then `prune()`.
- **When the validation metric improves:** also save `best.pt`. Keep model weights only, or the full state if the user wants to resume from best.
- **On preemption:** catch `SIGTERM` (and `SIGINT`), set a flag, save at the next safe point, then exit:
  ```python
  stop = False
  def _handle(sig, frame):
      global stop; stop = True
  signal.signal(signal.SIGTERM, _handle)
  # in the loop: if stop: save_checkpoint(...); break
  ```

### Distributed
- **DDP:** save only on rank 0 (`if dist.get_rank() == 0: save_checkpoint(...)`), then call `dist.barrier()` before anyone continues. Every rank loads, with `map_location` set to its own device.
- **FSDP / sharded models:** use `torch.distributed.checkpoint` (`dcp.save` and `dcp.load`, with `get_state_dict` and `set_state_dict` from `torch.distributed.checkpoint.state_dict`), not `torch.save` on rank 0.

## 4. Use the framework's built-in checkpointing
- **PyTorch Lightning:** `ModelCheckpoint(dirpath=..., monitor="val_loss", mode="min", save_top_k=1, save_last=True, every_n_train_steps=N)`. Resume with `trainer.fit(model, datamodule, ckpt_path="last")`.
- **Hugging Face Trainer:** `TrainingArguments(save_strategy="steps", save_steps=N, save_total_limit=3, load_best_model_at_end=True, metric_for_best_model="eval_loss", eval_strategy="steps", eval_steps=N, save_safetensors=True)`. Resume with `trainer.train(resume_from_checkpoint=True)`.
- **Keras 3:** `keras.callbacks.ModelCheckpoint("ckpt/best.keras", monitor="val_loss", save_best_only=True)` plus `keras.callbacks.BackupAndRestore(backup_dir="ckpt/backup")` for automatic resume.
- **JAX / Flax:** Orbax `ocp.CheckpointManager(dir, options=ocp.CheckpointManagerOptions(max_to_keep=3, save_interval_steps=N))`.

## 5. Safety and storage
- **Loading:** use `torch.load(..., weights_only=True)`, which is the default since PyTorch 2.6. Never set `weights_only=False` on files you didn't create. Share released weights as **safetensors**.
- **Storage:** checkpoints live outside the repo (add the folder to `.gitignore`). Estimate disk use as weights ×3 (Adam) × keep-count. On ephemeral machines (Colab, spot), also sync to durable storage (a bucket, the HF Hub, or W&B Artifacts) when the user has one.
- **Logging:** log the checkpoint path and step to the experiment tracker.

## 6. Verify, and tell the user what you verified
1. Run a short training run, save at step k, kill it, then resume.
2. Check that the step counter continues at k+1, the learning rate matches the schedule, and the loss continues smoothly with no spike.
3. Check that pruning keeps exactly the last K checkpoints plus `best`.
Report the save interval, the location, the keep-count, and how to resume (the exact command).
