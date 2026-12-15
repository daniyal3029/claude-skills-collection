# skills (anthropics)

**What it does:** Official Anthropic skill for creating, editing and evaluating skills, with eval runs, benchmark/variance analysis, a review viewer and description-trigger optimization.

| | |
|---|---|
| Source | https://github.com/anthropics/skills |
| Commit | `c82f95bc9d46711013adb11f692bcd915f559ce0` (2026-12-04) |
| License | Apache-2.0 (skills/skill-creator/LICENSE.txt) |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `skill-creator`

## Notes
Sparse clone (skills/skill-creator only). Eval/description-optimization scripts need Python and the claude CLI (they call `claude -p` via subprocess, stripping only the CLAUDECODE env var; no permission bypass flags); eval-viewer serves a local HTML review page. Winner over superpowers writing-skills, claude-plugins-official plugin-dev/skill-development and NeoLab create-skill. Same skill is also vendored in anthropics/claude-plugins-official/plugins/skill-creator: take it from anthropics/skills (canonical).
