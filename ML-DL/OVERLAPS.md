# ML-DL: overlaps, exclusions, gaps Each pack's pinned commit and license are in its SOURCE.md.

> **Note:** this file records the research decisions. The installable preset lists are in [`presets/`](presets/); if a count or name here differs, `presets/core.txt` is current. Skills renamed to avoid clashes are listed in each pack's SOURCE.md.

The CORE preset (one skill per job, 17 skills):

- **huggingface:** hf-cli, hf-mem, huggingface-datasets, huggingface-papers, trl-training
- **orchestra-research:** ml-training-recipes, peft, accelerate, lm-evaluation-harness
- **k-dense-ai:** scikit-learn, pytorch-lightning, transformers, exploratory-data-analysis, paper-lookup, literature-review
- **wandb:** wandb-primary
- **optim-agent:** optim-agent

## Overlap groups (winner and why)

| Job | Winner (core) | Alternatives kept as optional | Not selected | Why the winner |
|---|---|---|---|---|
| Finding and searching papers | K-Dense `paper-lookup` | – | DeepMind `literature_search_arxiv` / `literature_search_openalex`; K-Dense `research-lookup`, `bgpt-paper-search`, `exa-search`, `parallel-web` | Covers 18 scholarly APIs (arXiv, Semantic Scholar, OpenAlex, Crossref, CORE, Unpaywall, OpenCitations, Zenodo, and others) and records provenance. The DeepMind skills cover one source each and need a separate `uv` skill. The others need paid third-party APIs. |
| Reading an ML paper and finding its code, models and datasets (reproduction starting point) | HF `huggingface-papers` | – | – | Official. It reads HF/arXiv paper pages as markdown and returns linked GitHub repos, models, datasets and Spaces. It complements paper-lookup, which only searches. |
| Literature review and synthesis | K-Dense `literature-review` | Orchestra `brainstorming-research-ideas`, K-Dense `scientific-critical-thinking` | K-Dense `hypothesis-generation` | Systematic, reproducible review workflow with citation checking. Ideation and claim-critique are separate jobs, so they stay optional. |
| Autonomous research / experiment loop | none in core | Orchestra `autoresearch`, W&B `wandb-autoresearch` | karpathy/autoresearch (no SKILL.md) | `autoresearch` orders the agent not to ask for confirmation and to start an endless `/loop`, so it is opt-in only. `wandb-autoresearch` needs W&B Launch queues. For bounded tuning, use `optim-agent`. |
| Writing the paper | none in core | Orchestra `ml-paper-writing` | Orchestra `academic-plotting` (needs Gemini), `systems-paper-writing`; K-Dense `citation-management`, `scientific-writing` | Best ML-venue-specific writer, with NeurIPS/ICML/ICLR/ACL/AAAI/COLM templates and citation verification. |
| Training-pipeline structure (deep learning) | K-Dense `pytorch-lightning` | – | Orchestra `pytorch-lightning` (same folder name) | Reviewed against Lightning 2.6.6, including its checkpoint-loading security fixes. CPU-tested templates for the LightningModule, DataModule and Trainer, and covers ModelCheckpoint and EarlyStopping. Orchestra's copy is older, but its `references/hyperparameter-tuning.md` (Optuna, Ray Tune, W&B sweeps; 556 lines) is good source material for a custom HPO skill. |
| Training recipes, picking architectures, optimizers and LR schedules, debugging loss spikes and OOM | Orchestra `ml-training-recipes` | – | – | Data-type × data-scale architecture table, AdamW/Muon, scaling laws, keep/discard experiment loop. No equivalent elsewhere. |
| Classical ML: pipelines, cross-validation, model selection, tuning | K-Dense `scikit-learn` | NVIDIA `cuml` (GPU) | K-Dense `optimize-for-gpu` | Covers pipelines, preprocessing, evaluation and GridSearchCV, with runnable scripts. `cuml` is the official NVIDIA way to run the same code on a GPU. |
| HF Transformers Trainer fine-tuning (any task) | K-Dense `transformers` | – | – | No official HF Transformers skill exists. HF `trl-training` is LLM post-training only. |
| LLM post-training (SFT, DPO, GRPO, KTO, reward models) | HF `trl-training` | – | Orchestra `trl-fine-tuning` (`fine-tuning-with-trl`), `grpo-rl-training` | Official skill from the TRL maintainers. It is concise (77 lines) and current (AsyncGRPO, vLLM colocate). |
| Parameter-efficient fine-tuning (LoRA, QLoRA) | Orchestra `peft` | – | Orchestra `unsloth`, `axolotl`, `llama-factory` | The Unsloth and Axolotl skills are auto-generated doc dumps (the Unsloth folder is 1.9 MB). No official Unsloth or Axolotl skill exists. |
| Vision and embedding-model fine-tuning | none in core | HF `huggingface-vision-trainer`, HF `train-sentence-transformers` | Orchestra `sentence-transformers` | Official, but specialised and built around HF Jobs. |
| Distributed and multi-GPU training | Orchestra `accelerate` | – | Orchestra `deepspeed` (doc dump), `pytorch-fsdp2`, `megatron-core`, `torchtitan`, `ray-train`; NVIDIA `nemo-*` | Accelerate is the simplest unified entry point (DDP, FSDP, DeepSpeed). The others are niche. |
| GPU memory planning and hardware detection | HF `hf-mem` | K-Dense `get-available-resources` | – | `hf-mem` answers "does model X fit on my GPU?" without downloading it. `get-available-resources` profiles the local host. |
| Experiment tracking | W&B `wandb-primary` | Orchestra `mlflow` (self-hosted, model registry), HF `huggingface-trackio` (free, local or HF Spaces) | Orchestra `weights-and-biases`, `tensorboard`, `swanlab`; mlflow/skills `mlflow-onboarding` | Official skill. One skill covers runs, Artifacts (checkpoint versioning) and Sweeps (HPO). Keep one alternative for users without a W&B account. Orchestra `mlflow` was picked over the official mlflow/skills because the official pack is GenAI/agent-tracing focused, and its onboarding skill mostly links to tutorials for classical ML. |
| Hyperparameter tuning | `optim-agent` | W&B Sweeps (inside `wandb-primary`) | jeremylongshore `tuning-hyperparameters` / `optuna-study-creator`; stanfish06 `optuna` | The only dedicated, reasonably popular HPO skill (~790 stars, MIT). Its workflow has baseline-first, bounded budget, resumable studies, and failed/pruned bookkeeping. See Gaps. |
| Data prep and EDA | K-Dense `exploratory-data-analysis`, HF `huggingface-datasets` | NVIDIA `accelerated-computing-cudf` | Orchestra `nemo-curator`, `ray-data` | EDA covers profiling plus missingness and leakage audits. huggingface-datasets inspects Hub datasets (splits, rows, stats, parquet). Different jobs. |
| Evaluation | Orchestra `lm-evaluation-harness` (LLMs); scikit-learn skill (classical) | K-Dense `statistical-analysis` (significance of model comparisons) | Orchestra `bigcode-evaluation-harness`, `nemo-evaluator`; mlflow `mlflow-evaluation` (GenAI → AGENTS) | The industry-standard LLM benchmark harness. |
| Explainability and compression | none in core | K-Dense `shap`, Orchestra `bitsandbytes`, `knowledge-distillation` | Orchestra `gguf`, `gptq`, `awq`, `hqq`, `model-pruning`, `model-merging`, `flash-attention` | Optional "make the model better or smaller" add-ons. |
| Kaggle-style competition workflow | none in core | NVIDIA `nvidia-kaggle-skill` | shepsci/kaggle-skill; Kaggle/kaggle-skills | NVIDIA-org repo with submission-quota and confirmation guards. Kaggle's official repo only covers benchmarks, hackathon judging and an agent exam. |
| Specialised modelling | none in core | K-Dense `torch-geometric` (GNN), `stable-baselines3` (RL), `aeon` (time-series ML) | K-Dense `timesfm-forecasting`, `umap-learn`, `pufferlib` | Optional, by modality. |

Folder-name notes:
- Folder names are unique across the kept set.
- Folder and frontmatter name differ for these Orchestra skills: `peft`→`peft-fine-tuning`, `accelerate`→`huggingface-accelerate`, `lm-evaluation-harness`→`evaluating-llms-harness`, `bitsandbytes`→`quantizing-models-bitsandbytes`, `0-autoresearch-skill`→`autoresearch`. Install `0-autoresearch-skill` as `autoresearch`.
- optim-agent's skill is the repo root. Install only `SKILL.md` into a folder named `optim-agent`.

## Considered and left out

| Candidate | Source | Reason |
|---|---|---|
| mlflow/skills (10 skills) | official MLflow | Mostly GenAI tracing and agent evaluation (AGENTS category). `mlflow-onboarding` is thin for classical ML. `mlflow-sagemaker` is deployment. |
| Kaggle/kaggle-skills | official Kaggle | Benchmark authoring, hackathon judging, agent exam, template. No ML-training workflow. |
| google-deepmind/science-skills | official DeepMind | Mostly biology and chemistry databases. The arXiv and OpenAlex search skills are good but single-source, and need a separate `uv` skill. Alternative to paper-lookup. |
| NVIDIA/skills (other 505) | official NVIDIA | Stack-specific: NeMo, Megatron-Bridge, TAO, BioNeMo, Jetson, DOCA, Isaac, and others. |
| Anyscale agent skills (Ray, Ray Tune) | Anyscale | Shipped through a private repo and the Anyscale CLI, not on GitHub. No official ray-project Tune skill. |
| karpathy/autoresearch | Karpathy | `program.md` for that repo's own `train.py`, not a SKILL.md skill. |
| Orchestra `unsloth`, `axolotl`, `deepspeed` | Orchestra | Auto-generated "Comprehensive assistance … generated from official documentation" doc dumps, with placeholder Quick Reference sections. |
| Orchestra `trl-fine-tuning`, `pytorch-lightning`, `weights-and-biases`, `sentence-transformers`, `tensorboard` | Orchestra | Duplicates of chosen winners. |
| Orchestra 14-agents, 15-rag, 16-prompt-engineering, 17-observability, 12-inference-serving, 07-safety-alignment | Orchestra | Belong to other categories (AGENTS, PRODUCTION-LEVEL, SECURITY). |
| K-Dense `optimize-for-gpu`, `hypothesis-generation`, `citation-management`, `research-lookup`, `bgpt-paper-search`, `exa-search`, `parallel-web`, `paperzilla`, `paperclip` | K-Dense | Overlap with winners, or need paid or third-party services. |
| wandb `weave-instrument`, `agentlens-tracing-instrument`, `wandb-eval-tables` | official W&B | LLM and agent tracing (AGENTS). |
| HF `huggingface-gradio`, `huggingface-spaces`, `huggingface-zerogpu`, `transformers-js`, `hf-cloud-*` (6 SageMaker skills), `mcp-skills/*` | official HF | FRONTEND or deployment. The `mcp-skills` need the HF MCP server tools. |
| jeremylongshore/claude-code-plugins-plus-skills (`tuning-hyperparameters`, `optuna-study-creator`, `model-checkpoint-manager`) | community mass-generated pack | Low quality scores on Tessl (for example 19% overall for `optuna-study-creator`). Generic. |
| stanfish06/skillquarium (`optuna`, `dvc`), daviddwlee84 `dvc-ml-workflow`, shepsci/kaggle-skill | individual authors | Small or unvetted. Better official or popular alternatives exist. |
| aradotso `paper2code`, ray0907 `arxiv-research-skill`, sebastianelvis/reaper, wanshuiyin auto-research | individual authors or aggregator | Low adoption, or found only via aggregators. Paper-to-code reproduction stays a partial gap. |
| NousResearch/hermes-agent mlops skills, davila7/claude-code-templates, firecrawl/ai-research-skills, OpenLAIR/dr-claw, synthetic-sciences/openscience | redistributors | Mostly copies or derivatives of Orchestra skills. Use the originals. |

## Security review (what was checked)

- Grepped every clone for `curl|wget … | sh`, `base64 -d`, `eval`/`exec`, `dangerously`/`skip-permissions`/`bypassPermissions`, and env or credential access.
- Read the network and subprocess code in every selected skill's scripts.

**Pipe-to-shell installers.** These appear only in docs, and only from vendor hosts: `hf.co/cli/install.sh` (hf-cli), `astral.sh` (uv), `ollama.com`, `lambdalabs.com` (in skipped skills), and `paperclip.gxl.ai` (skipped). Acceptable.

**Credentials.** Each is read from env and sent only to its own vendor API:
- `HF_TOKEN` to huggingface.co
- `WANDB_API_KEY` to api.wandb.ai or `WANDB_BASE_URL`
- `KAGGLE_API_TOKEN` to kaggle.com / api.kaggle.com
- optional `OPENALEX_API_KEY` / `CROSSREF_MAILTO` (paper-lookup) and `OPENROUTER_API_KEY` (literature-review's optional schematic script)

No exfiltration was found.

**optim-agent package.** Its only `subprocess` call runs the local `claude -p` / `codex exec` / `opencode run` CLI in AgentSampler mode. It has no network code.

**Behavioural flag.** Orchestra `autoresearch` tells the agent "Do not ask the user for permission or confirmation" and to start a `/loop 20m … never stop`. It does not bypass harness permissions, but it can cause runaway cost or actions. It is marked optional and not core.

**Unsafe snippet.** Orchestra `ml-training-recipes` uses `torch.load(..., weights_only=False)` in its checkpoint snippet. That is fine for your own checkpoints but unsafe for untrusted files.

**Provenance.** NVIDIA skills are signed (`skill.oms.sig`). K-Dense ships its own scanner and report (`scan_skills.py`, `docs/security-report.json`).

## Gaps (the coordinator may write these)

1. **Checkpointing and resume during and after training: GAP. No dedicated legit skill exists.** Coverage today is scattered:
   - K-Dense `pytorch-lightning`: ModelCheckpoint
   - Orchestra `ml-training-recipes`: about 30 lines in `references/domain-specific.md`, using `weights_only=False`
   - HF vision and sentence-transformers trainers: push checkpoints to the Hub
   - W&B Artifacts
   - NVIDIA `nemo-mbridge-resiliency`: Megatron only

   The only "checkpoint manager" skill found (jeremylongshore) is low quality.

   Suggested skill, `training-checkpointing`. It should cover:
   - framework-agnostic save every N steps/epochs and on SIGTERM/preemption
   - atomic writes (tmp file plus rename)
   - keep-last-K plus best-by-metric rotation
   - full state: model, optimizer, scheduler, scaler, epoch/step, RNG states for torch/numpy/python/CUDA, sampler and dataloader position
   - auto-resume from latest
   - safetensors with `torch.load(weights_only=True)`
   - DDP/FSDP rank-0 save and distributed checkpoint
   - mapping to Lightning `ModelCheckpoint`, HF `save_total_limit` / `resume_from_checkpoint`, and Keras `ModelCheckpoint`
   - optional upload to W&B Artifacts or the HF Hub
2. **Hyperparameter tuning for "any model": PARTIAL GAP.** There is no official Optuna, Ray Tune or Lightning skill. `optim-agent` is legit and dedicated, but it is agent-as-sampler (sequential, LLM-chosen trials), not a classic TPE/ASHA search engine. W&B Sweeps need an account.

   Suggested skill, `hyperparameter-tuning-optuna`. It should cover:
   - detect the model family and propose a search space: sklearn, XGBoost/LightGBM/CatBoost, PyTorch/Lightning, HF Trainer (`hyperparameter_search`)
   - TPE sampler plus Median/Hyperband pruning wired to per-epoch reports
   - SQLite storage so a study resumes after interruption
   - parallel trials
   - write the best params back into the project config and retrain on the full data
   - log trials to W&B, MLflow or Trackio

   Orchestra `pytorch-lightning/references/hyperparameter-tuning.md` (MIT) is a good reference to draw from.
3. **Data and model versioning (DVC): GAP.** No official DVC/Treeverse skill exists, only small community ones. W&B Artifacts and HF Hub datasets partly cover it.
4. **Paper reproduction (paper → runnable code → match reported numbers): PARTIAL GAP.** `huggingface-papers` finds linked code, models and datasets, and `literature-review` and `scientific-critical-thinking` help assess claims. No reputable dedicated "reproduce this paper" skill was found.
5. **Official Unsloth, Axolotl, PyTorch-core and scikit-learn-project skills: none exist.** The K-Dense and Orchestra community versions are used instead. For LoRA and QLoRA, Orchestra `peft` plus HF `trl-training` cover the need.
