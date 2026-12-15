# agent-skills (supabase)

**What it does:** Official Supabase skills: impact-ranked Postgres rules (indexes, query plans, connection pooling, RLS, schema design, locking, pagination, N+1) usable on any Postgres, plus a general Supabase platform skill (Auth, Edge Functions, Storage, Realtime, Queues).

| | |
|---|---|
| Source | https://github.com/supabase/agent-skills |
| Commit | `c9be0e931b7930f7d02126d04774d904c381e7d7` (2026-10-02) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `supabase-postgres-best-practices`
- `supabase`

## Notes
supabase-postgres-best-practices works for any Postgres (no Supabase account needed). The 'supabase' skill only matters if you use Supabase; it tells the agent to fetch supabase.com/changelog.md and may use the Supabase CLI/MCP server. No scripts in either folder (assets/ holds only a markdown issue template).
