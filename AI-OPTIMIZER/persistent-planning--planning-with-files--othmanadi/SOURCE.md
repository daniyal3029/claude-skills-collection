# planning-with-files (othmanadi)

**What it does:** Manus-style working memory on disk (task_plan.md, findings.md, progress.md) with lifecycle hooks that re-inject the active plan so long tasks survive context resets and compaction.

| | |
|---|---|
| Source | https://github.com/OthmanAdi/planning-with-files |
| Commit | `15109ceb006076635ef57e136848e822b07661b7` (2026-12-15) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `planning-with-files`

## Notes
Non-core alternative: overlaps superpowers writing-plans/SDD ledger and mattpocock handoff; pick it for long research/autonomous runs outside the superpowers flow. SKILL.md frontmatter declares hooks on UserPromptSubmit, PreToolUse (Write|Edit|Bash|Read|Glob|Grep), PostToolUse, Stop and PreCompact that run scripts/skill-hook.sh (needs sh; Python for inject-plan.py/session-catchup.py) - adds small per-tool overhead. Reviewed scripts: local file operations only, no network imports; session-catchup.py reads same-project local agent transcripts only when explicitly asked. Use skills/planning-with-files (canonical); .claude/.codex/.cursor/... copies and skills/i18n/* translations skipped; secure-planning/ not selected.
