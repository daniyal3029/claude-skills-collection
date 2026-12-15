# trigger.dev (triggerdotdev)

**What it does:** Official Trigger.dev skills to bootstrap Trigger.dev in a project, author durable background tasks, schedules and queues, show realtime run progress in a frontend, and audit task costs.

| | |
|---|---|
| Source | https://github.com/triggerdotdev/trigger.dev |
| Commit | `22d6613873690c1e4ea543a8ac5853ae33781780` (2026-12-15) |
| License | MIT (packages/trigger-sdk/LICENSE and packages/cli-v3/LICENSE; repo root LICENSE is Apache-2.0) |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `trigger-getting-started`
- `trigger-authoring-tasks`
- `trigger-realtime-and-frontend`
- `trigger-cost-savings`

## Notes
Original source (triggerdotdev/skills is an auto-synced skills.sh mirror that renames folders to trigger-setup/trigger-tasks/trigger-realtime). Use the full guides in packages/trigger-sdk/skills, not the thin pointer copies in packages/cli-v3/skills (except trigger-getting-started, which exists only there). Prereq: Trigger.dev account/project, @trigger.dev/sdk + CLI, TRIGGER_SECRET_KEY; trigger-cost-savings uses the Trigger.dev MCP tools. Skipped trigger-authoring-chat-agent and trigger-chat-agent-advanced (LLM chat agents -> AGENTS). Core empty: opt-in per stack (generic background-job triggers compete with Inngest/Temporal). Sparse clone.
