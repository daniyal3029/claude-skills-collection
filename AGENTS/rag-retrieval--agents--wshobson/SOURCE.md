# agents (wshobson)

**What it does:** Framework-neutral RAG and retrieval skills from wshobson's llm-application-dev plugin: RAG pipelines and vector DB choice, hybrid vector+keyword search with fusion/reranking, embedding model and chunking strategy, vector index (HNSW/quantization) tuning, plus LLM evaluation metrics and prompt-engineering patterns for apps.

| | |
|---|---|
| Source | https://github.com/wshobson/agents |
| Commit | `ec7a90c03fcb6a453bf79e14de611b23d04c1c53` (2026-12-14) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `rag-implementation`
- `hybrid-search-implementation`
- `embedding-strategies`
- `vector-index-tuning`
- `llm-evaluation`
- `prompt-engineering-patterns`

## Notes
Sparse checkout of plugins/llm-application-dev. Skipped langchain-architecture (superseded by official langchain-build-agent) and similarity-search-patterns (overlaps rag-implementation + vector-index-tuning). llm-evaluation is an alternative to muratcankoylan evaluation/advanced-evaluation; prompt-engineering-patterns is non-core (claude-api also has a prompt-audit flow). prompt-engineering-patterns/scripts/optimize-prompt.py is a local example script (no network/exfil). The plugin's agents/ and commands/ are Claude Code subagents, not skills - not taken.
