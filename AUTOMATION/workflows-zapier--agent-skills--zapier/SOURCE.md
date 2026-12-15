# agent-skills (zapier)

**What it does:** Official Zapier skills to install the Zapier SDK CLI and create, list, inspect run history of, modify and add AI steps to code-based durable Zapier Workflows.

| | |
|---|---|
| Source | https://github.com/zapier/agent-skills |
| Commit | `489ed95c4e287c9cbee710d56c44ba7dec838c05` (2026-12-11) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `install`
- `doctor`
- `create`
- `list`
- `history`
- `modify`
- `ai-by-zapier`

## Notes
Early Access/experimental (Zapier Workflows EA, @zapier/zapier-sdk-cli, zapier-sdk login). Folder names are generic (create, list, ...) and differ from frontmatter names (workflows-create, workflows-list, ...): install each folder under its frontmatter name. workflows-doctor Step 0 runs scripts/skill-freshness-check.sh, which self-updates the skill bundle daily via 'npx --yes skills update ...' (eval of a constant, env-overridable command) - defeats pinning; remove Step 0 if you pin versions. Zapier's broader zapier-mcp/zapier-sdk skills are published only at zapier.com/.well-known/agent-skills (no git repo) and are not included.

**Renamed by this collection:** `ai-by-zapier` → `workflows-ai-by-zapier` (folder renamed to match its declared name); `create` → `workflows-create` (folder renamed to match its declared name); `doctor` → `workflows-doctor` (folder renamed to match its declared name); `history` → `workflows-history` (folder renamed to match its declared name); `install` → `workflows-install` (folder renamed to match its declared name); `list` → `workflows-list` (folder renamed to match its declared name); `modify` → `workflows-modify` (folder renamed to match its declared name).
