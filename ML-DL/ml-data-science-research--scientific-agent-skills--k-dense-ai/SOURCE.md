# scientific-agent-skills (k-dense-ai)

**What it does:** ML/research subset of K-Dense's very popular (~60k stars) science pack: scikit-learn pipelines/CV/tuning, PyTorch Lightning structure with ModelCheckpoint/early stopping, Transformers Trainer fine-tuning, EDA with leakage audits, multi-API paper search and systematic literature review, SHAP explainability, statistics for model comparison, resource detection, GNN / RL / time-series ML.

| | |
|---|---|
| Source | https://github.com/K-Dense-AI/scientific-agent-skills |
| Commit | `157fc7be3a4b6784821be0b58fa19d69b26990e0` (2026-12-14) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `scikit-learn`
- `pytorch-lightning`
- `transformers`
- `exploratory-data-analysis`
- `paper-lookup`
- `literature-review`
- `shap`
- `statistical-analysis`
- `scientific-critical-thinking`
- `get-available-resources`
- `torch-geometric`
- `stable-baselines3`
- `aeon`

## Notes
Repo renamed from K-Dense-AI/claude-scientific-skills (301 redirect verified). Per-skill 'license:' frontmatter names the wrapped library's licence (BSD-3/Apache-2.0); repo LICENSE is MIT. paper-lookup optionally uses OPENALEX_API_KEY / CROSSREF_MAILTO; literature-review's optional schematic script uses OPENROUTER_API_KEY (vendor API only). Repo ships its own scanner (scan_skills.py, docs/security-report.json). Optional: shap, statistical-analysis, scientific-critical-thinking, get-available-resources, torch-geometric, stable-baselines3, aeon. the remaining 164 skills (mostly chemistry, biology, clinical, databases, writing) deliberately not selected; also skipped optimize-for-gpu (NVIDIA cuml/cudf win), hypothesis-generation (overlaps research ideation), citation-management (ml-paper-writing covers), research-lookup / bgpt-paper-search / exa-search / parallel-web (need third-party paid APIs).
