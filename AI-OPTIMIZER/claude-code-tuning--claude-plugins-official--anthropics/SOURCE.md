# claude-plugins-official (anthropics)

**What it does:** Official Claude Code optimizer skills: audit/grade and fix CLAUDE.md files, explorable HTML report of token/cache/subagent/skill spend from local transcripts, hook authoring guide with validators, and a recommender for hooks/subagents/skills/MCP to set up.

| | |
|---|---|
| Source | https://github.com/anthropics/claude-plugins-official |
| Commit | `2495147df4e7bba2ecf3365c8ddd2a5e0e3bf7c5` (2026-12-15) |
| License | Apache-2.0 (root and each plugin LICENSE) |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `claude-md-improver`
- `session-report`
- `hook-development`
- `claude-automation-recommender`

## Notes
Canonical home of the plugin skills formerly in anthropics/claude-code/plugins (that repo's plugins/ now has no SKILL.md, checked at 50b2f3fc 2026-12-15). claude-md-management also ships the /revise-claude-md command (commands/revise-claude-md.md, not a skill) - copy it if you want end-of-session learnings capture. session-report needs Node (analyze-sessions.mjs reads ~/.claude/projects locally, writes HTML; no network). hook-development scripts (hook-linter.sh, test-hook.sh, validate-hook-schema.sh) are local validators. Skipped: skill-creator copy (take anthropics/skills), plugin-dev skill-development/agent-development/command-development/plugin-structure/plugin-settings (plugin authoring, overlaps skill-creator), plugin-dev/mcp-integration and mcp-server-dev/* (AGENTS), hookify/writing-rules (frontmatter name writing-hookify-rules; needs hookify plugin runtime), frontend-design (FRONTEND), claude-security (SECURITY), others unrelated.
