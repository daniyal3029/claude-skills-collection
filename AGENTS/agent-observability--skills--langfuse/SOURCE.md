# skills (langfuse)

**What it does:** Official Langfuse skill for framework-neutral, open-source LLM/agent observability: instrumentation, traces, prompt management, datasets, LLM-as-judge evals and calibration, dashboards and cost analysis via the Langfuse CLI/API; plus migration from other observability tools.

| | |
|---|---|
| Source | https://github.com/langfuse/skills |
| Commit | `9f3c7c0b15ca996632023d29ac45fc07f52edb98` (2026-12-15) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `langfuse`
- `migrate-to-langfuse`

## Notes
Needs a Langfuse project key pair (LANGFUSE_PUBLIC_KEY/SECRET_KEY). SKILL.md pre-approves Bash(curl *langfuse.com/*) and read-only 'npx @langfuse/cli api ...' calls (official npm package). Reading user trace data carries an indirect prompt-injection surface (as with any trace tool). Skipped .cursor/skills/skill-creator (repo-internal).
