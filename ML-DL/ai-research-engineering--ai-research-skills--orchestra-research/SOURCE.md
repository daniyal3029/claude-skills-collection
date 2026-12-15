# ai-research-skills (orchestra-research)

**What it does:** AI-research engineering library (~15k stars): PyTorch training recipes and architecture/optimizer selection, LoRA/QLoRA via PEFT, Accelerate distributed training, LLM benchmarking with lm-eval-harness, MLflow tracking/registry, quantization, distillation, autonomous research orchestration, ML paper writing and research ideation.

| | |
|---|---|
| Source | https://github.com/Orchestra-Research/AI-Research-SKILLs |
| Commit | `773a52944ba4747a18bd4ae9ade53fff041adcbc` (2026-06-15) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `ml-training-recipes`
- `peft`
- `accelerate`
- `lm-evaluation-harness`
- `0-autoresearch-skill`
- `mlflow`
- `bitsandbytes`
- `knowledge-distillation`
- `ml-paper-writing`
- `brainstorming-research-ideas`

## Notes
Folder != name: peft->peft-fine-tuning, accelerate->huggingface-accelerate, lm-evaluation-harness->evaluating-llms-harness, 0-autoresearch-skill->autoresearch (suggest installing that folder as 'autoresearch'), bitsandbytes->quantizing-models-bitsandbytes. GPU needed for most training/eval content. autoresearch is OPTIONAL: it tells the agent to run fully autonomously without asking for confirmation and to start an open-ended /loop every 20m (cost/runaway risk; it does not bypass harness permissions). ml-training-recipes checkpoint snippet uses torch.load(weights_only=False) - only for trusted checkpoints. Last commit is 6 months older than other packs. Skipped as auto-generated doc dumps: unsloth, axolotl, deepspeed. Skipped as duplicates: trl-fine-tuning (HF trl-training wins), pytorch-lightning (K-Dense wins), weights-and-biases (official wandb wins), sentence-transformers (HF wins). Skipped by scope: 14-agents, 15-rag, 16-prompt-engineering, 17-observability (AGENTS), 12-inference-serving (PRODUCTION), academic-plotting (needs Gemini; dataviz elsewhere).

**Renamed by this collection:** `0-autoresearch-skill` → `autoresearch` (folder renamed to match its declared name); `accelerate` → `huggingface-accelerate` (folder renamed to match its declared name); `bitsandbytes` → `quantizing-models-bitsandbytes` (folder renamed to match its declared name); `lm-evaluation-harness` → `evaluating-llms-harness` (folder renamed to match its declared name); `peft` → `peft-fine-tuning` (folder renamed to match its declared name).
