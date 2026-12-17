# ML-DL: ML / deep learning skills

Machine learning and deep learning: research (papers, literature review, autoresearch), pipeline structure and training recipes, fine-tuning (TRL, PEFT, Accelerate), hyperparameter tuning, checkpointing during and after training, evaluation, experiment tracking, data science and classic algorithms (scikit-learn), GPU performance, and Kaggle.

**9 packs, 40 skills.** Every pack comes from the original author or official organization, pinned to an exact commit. Folder name = `<what-it-does>--<project>--<owner>`; each folder has `SOURCE.md` (repo, commit, license, notes), the upstream `LICENSE`, and `skills/<name>/SKILL.md`.

## Install

Run from the root of this repo. `--project` installs into the current project's `.claude/skills/`; leave it out to install for your user (`~/.claude/skills/`).

```bash
python3 install.py --category ML-DL --preset core --project   # recommended: one best skill per job, no overlaps (20 skills)
python3 install.py --category ML-DL --preset core --project --lean   # same skills, but only 4 load automatically; the rest run with /name
python3 install.py --category ML-DL --pack <pack-folder> --project   # one whole pack
python3 install.py --category ML-DL --skill <skill-name> --project   # one skill
```

Don't install the whole category. Every installed skill's description is loaded into every session, so extra skills cost tokens and can trigger on the wrong task. [OVERLAPS.md](OVERLAPS.md) explains which skill wins each job and why. Skills in **bold** below are in the core preset.

## Presets

| Preset | Skills |
|---|---|
| `auto (always-on in --lean)` | `explain-ml-project`, `ml-training-recipes`, `training-checkpointing`, `hyperparameter-tuning` |
| `core` | `explain-ml-project`, `hf-cli`, `hf-mem`, `huggingface-datasets`, `huggingface-papers`, `trl-training`, `ml-training-recipes`, `peft-fine-tuning`, `huggingface-accelerate`, `evaluating-llms-harness`, `scikit-learn`, `pytorch-lightning`, `transformers`, `exploratory-data-analysis`, `paper-lookup`, `literature-review`, `wandb-primary`, `optim-agent`, `training-checkpointing`, `hyperparameter-tuning` |

## Packs

| Pack | What it does | Skills | Source | License |
|---|---|---|---|---|
| [project-explainer--custom--this-collection](project-explainer--custom--this-collection/) | Reads the current project and explains its machine-learning side with file references, a diagram, one end-to-end flow, risks, and which skills from this collection to… | **`explain-ml-project`** | Written for this collection (no upstream repo) | MIT |
| [ai-research-engineering--ai-research-skills--orchestra-research](ai-research-engineering--ai-research-skills--orchestra-research/) | AI-research engineering library (~15k stars): PyTorch training recipes and architecture/optimizer selection, LoRA/QLoRA via PEFT, Accelerate distributed training, LLM… | `autoresearch`, `brainstorming-research-ideas`, **`evaluating-llms-harness`**, **`huggingface-accelerate`**, `knowledge-distillation`, `ml-paper-writing`, **`ml-training-recipes`**, `mlflow`, **`peft-fine-tuning`**, `quantizing-models-bitsandbytes` | [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) | MIT |
| [experiment-tracking--skills--wandb](experiment-tracking--skills--wandb/) | Official Weights & Biases skills: runs, artifacts (model checkpoints/datasets), Sweeps hyperparameter search, Reports, Launch; plus a bounded autoresearch loop that… | `wandb-autoresearch`, **`wandb-primary`** | [wandb/skills](https://github.com/wandb/skills) | Apache-2.0 |
| [gpu-accelerated-ml--skills--nvidia](gpu-accelerated-ml--skills--nvidia/) | Official NVIDIA-verified skills for GPU-accelerating classical ML (cuML / zero-code-change cuml.accel for scikit-learn, UMAP, HDBSCAN) and pandas-style data prep… | `accelerated-computing-cudf`, `cuml` | [NVIDIA/skills](https://github.com/NVIDIA/skills) | CC-BY-4.0 |
| [hyperparameter-tuning--optim-agent--optim-agent](hyperparameter-tuning--optim-agent--optim-agent/) | Agent-as-sampler hyperparameter/config tuning: the agent reads the code, defines objective/budget, runs a baseline, then proposes and records sequential trials via an… | **`optim-agent`** | [Optim-Agent/optim-agent](https://github.com/Optim-Agent/optim-agent) | MIT |
| [kaggle-competitions--nvidia-kaggle--nvidia](kaggle-competitions--nvidia-kaggle--nvidia/) | Kaggle competition workflows: fetch overview/rules/evaluation, study winning writeups, index and search discussions and public kernels, reproduce kernels locally,… | `nvidia-kaggle-skill` | [NVIDIA/nvidia-kaggle](https://github.com/NVIDIA/nvidia-kaggle) | MIT |
| [ml-data-science-research--scientific-agent-skills--k-dense-ai](ml-data-science-research--scientific-agent-skills--k-dense-ai/) | ML/research subset of K-Dense's very popular (~60k stars) science pack: scikit-learn pipelines/CV/tuning, PyTorch Lightning structure with ModelCheckpoint/early… | `aeon`, **`exploratory-data-analysis`**, `get-available-resources`, **`literature-review`**, **`paper-lookup`**, **`pytorch-lightning`**, `scientific-critical-thinking`, **`scikit-learn`**, `shap`, `stable-baselines3`, `statistical-analysis`, `torch-geometric`, **`transformers`** | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT |
| [ml-training-hub--skills--huggingface](ml-training-hub--skills--huggingface/) | Official Hugging Face skills for the Hub CLI (models/datasets/Jobs/papers), GPU-memory fit estimation, dataset inspection, reading ML papers with linked… | **`hf-cli`**, **`hf-mem`**, **`huggingface-datasets`**, **`huggingface-papers`**, `huggingface-trackio`, `huggingface-vision-trainer`, `train-sentence-transformers`, **`trl-training`** | [huggingface/skills](https://github.com/huggingface/skills) | Apache-2.0 |
| [training-reliability--custom--this-collection](training-reliability--custom--this-collection/) | Fills two gaps the research found no legitimate skill for: robust checkpointing with exact auto-resume, and disciplined hyperparameter tuning with Optuna. | **`hyperparameter-tuning`**, **`training-checkpointing`** | Written for this collection (no upstream repo) | MIT |

## Start here

Install the core preset, then ask Claude to **explain this project**. The custom `explain-ml-project` skill reads the repo and writes an overview with diagrams, citing `path:line`, and suggests which other skills in this category fit the project.
