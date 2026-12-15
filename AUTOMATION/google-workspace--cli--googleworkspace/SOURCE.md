# cli (googleworkspace)

**What it does:** gws CLI skills to automate Gmail, Drive, Calendar, Sheets, Docs, Slides, Chat, Tasks, Forms, Apps Script and Workspace events with structured JSON, plus cross-service workflow helpers (standup report, meeting prep, email-to-task).

| | |
|---|---|
| Source | https://github.com/googleworkspace/cli |
| Commit | `a03c82b813732736e64d62910fd98f48b01a40c7` (2026-12-15) |
| License | Apache-2.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `gws-shared`
- `gws-gmail`
- `gws-gmail-send`
- `gws-gmail-read`
- `gws-gmail-triage`
- `gws-gmail-reply`
- `gws-gmail-reply-all`
- `gws-gmail-forward`
- `gws-gmail-watch`
- `gws-drive`
- `gws-drive-upload`
- `gws-calendar`
- `gws-calendar-agenda`
- `gws-calendar-insert`
- `gws-sheets`
- `gws-sheets-read`
- `gws-sheets-append`
- `gws-docs`
- `gws-docs-write`
- `gws-slides`
- `gws-chat`
- `gws-chat-send`
- `gws-tasks`
- `gws-forms`
- `gws-keep`
- `gws-meet`
- `gws-people`
- `gws-script`
- `gws-script-push`
- `gws-events`
- `gws-events-subscribe`
- `gws-events-renew`
- `gws-admin-reports`
- `gws-classroom`
- `gws-workflow`
- `gws-workflow-email-to-task`
- `gws-workflow-file-announce`
- `gws-workflow-meeting-prep`
- `gws-workflow-standup-report`
- `gws-workflow-weekly-digest`

## Notes
Prereq: gws CLI (npm i -g @googleworkspace/cli) + Google Cloud OAuth client (gws auth setup / gws auth login). Per README, gws lives in the googleworkspace GitHub org but is a community project, 'not an officially supported Google product', pre-1.0; Google now ships the official gwscli whose skills install via 'gwscli skills install' (no public git skill source found) - prefer gwscli where it covers your needs. Every skill reads ../gws-shared/SKILL.md (keep together). Skipped persona-* (10), recipe-* (41) and gws-modelarmor* (4). Sparse clone (skills/, LICENSE).
