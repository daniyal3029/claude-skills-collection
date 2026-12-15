# skills (huggingface)

**What it does:** Official Hugging Face skills for the Hub CLI (models/datasets/Jobs/papers), GPU-memory fit estimation, dataset inspection, reading ML papers with linked models/datasets/code, TRL post-training (SFT/DPO/GRPO/KTO/reward), Trackio tracking, and vision / sentence-transformers fine-tuning on HF Jobs.

| | |
|---|---|
| Source | https://github.com/huggingface/skills |
| Commit | `b6c2970abe68217cdca8236c92c1cb82cbb1b0c7` (2026-12-11) |
| License | Apache-2.0 (repo); hf-mem frontmatter says MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `hf-cli`
- `hf-mem`
- `huggingface-datasets`
- `huggingface-papers`
- `trl-training`
- `huggingface-trackio`
- `huggingface-vision-trainer`
- `train-sentence-transformers`

## Notes
Needs HF account + HF_TOKEN for Hub writes and Jobs; HF Jobs is paid cloud compute. hf-cli install line pipes the official https://hf.co/cli/install.sh to bash (vendor host, acceptable). huggingface-trackio = optional free/local alternative to W&B; vision-trainer and train-sentence-transformers are optional specialised fine-tuners (both cover checkpoint push to Hub). The older hugging-face-model-trainer / -evaluation / -paper-publisher / -jobs skills are no longer in skills/ at this commit (TRL work moved to trl-training). Skipped: huggingface-gradio, huggingface-spaces, huggingface-zerogpu, transformers-js (FRONTEND/deploy), hf-cloud-* SageMaker skills (deployment, PRODUCTION-LEVEL), mcp-skills/* (need the HF MCP server tools).
