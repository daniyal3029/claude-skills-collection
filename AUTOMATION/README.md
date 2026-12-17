# AUTOMATION: Automation skills

Workflow and task automation: n8n, Make, Zapier, Trigger.dev, Inngest, browser automation, web scraping (Firecrawl, Apify), Office documents (docx/xlsx/pptx/pdf), Google Workspace, Notion, and finding what to automate in a repo.

**14 packs, 127 skills.** Every pack comes from the original author or official organization, pinned to an exact commit. Folder name = `<what-it-does>--<project>--<owner>`; each folder has `SOURCE.md` (repo, commit, license, notes), the upstream `LICENSE`, and `skills/<name>/SKILL.md`.

## Install

Run from the root of this repo. `--project` installs into the current project's `.claude/skills/`; leave it out to install for your user (`~/.claude/skills/`).

```bash
python3 install.py --category AUTOMATION --preset core --project   # recommended: one best skill per job, no overlaps (7 skills)
python3 install.py --category AUTOMATION --preset google-workspace --project   # add-on (15 skills)
python3 install.py --category AUTOMATION --preset make --project   # add-on (4 skills)
python3 install.py --category AUTOMATION --preset n8n --project   # add-on (15 skills)
python3 install.py --category AUTOMATION --preset notion --project   # add-on (1 skills)
python3 install.py --category AUTOMATION --preset scraping --project   # add-on (9 skills)
python3 install.py --category AUTOMATION --preset core --project --lean   # same skills, but only 2 load automatically; the rest run with /name
python3 install.py --category AUTOMATION --pack <pack-folder> --project   # one whole pack
python3 install.py --category AUTOMATION --skill <skill-name> --project   # one skill
```

Don't install the whole category. Every installed skill's description is loaded into every session, so extra skills cost tokens and can trigger on the wrong task. [OVERLAPS.md](OVERLAPS.md) explains which skill wins each job and why. Skills in **bold** below are in the core preset.

## Presets

| Preset | Skills |
|---|---|
| `auto (always-on in --lean)` | `explain-automation`, `automate-this` |
| `core` | `explain-automation`, `automate-this`, `docx`, `xlsx`, `pptx`, `pdf`, `browser-use` |
| `google-workspace` | `gws-shared`, `gws-gmail`, `gws-gmail-send`, `gws-gmail-read`, `gws-gmail-triage`, `gws-drive`, `gws-drive-upload`, `gws-calendar`, `gws-calendar-agenda`, `gws-calendar-insert`, `gws-sheets`, `gws-sheets-read`, `gws-sheets-append`, `gws-docs`, `gws-docs-write` |
| `make` | `make-scenario-reference`, `make-scenario-explore`, `make-scenario-building`, `make-scenario-operations` |
| `n8n` | `n8n-agents-official`, `n8n-ai-nodes-official`, `n8n-binary-and-data-official`, `n8n-code-nodes-official`, `n8n-credentials-and-security-official`, `n8n-data-tables-official`, `n8n-debugging-official`, `n8n-error-handling-official`, `n8n-expressions-official`, `n8n-extending-mcp-official`, `n8n-loops-official`, `n8n-node-configuration-official`, `n8n-subworkflows-official`, `n8n-workflow-lifecycle-official`, `using-n8n-skills-official` |
| `notion` | `notion-cli` |
| `scraping` | `firecrawl`, `firecrawl-search`, `firecrawl-scrape`, `firecrawl-map`, `firecrawl-crawl`, `firecrawl-agent`, `firecrawl-monitor`, `firecrawl-download`, `apify-ultimate-scraper` |

## Packs

| Pack | What it does | Skills | Source | License |
|---|---|---|---|---|
| [project-explainer--custom--this-collection](project-explainer--custom--this-collection/) | Reads the current project and explains its automation side with file references, a diagram, one end-to-end flow, risks, and which skills from this collection to use next. | **`explain-automation`** | Written for this collection (no upstream repo) | MIT |
| [browser-automation--browser-use--browser-use](browser-automation--browser-use--browser-use/) | Official Browser Use CLI skill to drive your real, logged-in Chrome (or Browser Use cloud browsers) over CDP for web tasks, form filling, data extraction,… | **`browser-use`** | [browser-use/browser-use](https://github.com/browser-use/browser-use) | MIT |
| [durable-functions-inngest--inngest-skills--inngest](durable-functions-inngest--inngest-skills--inngest/) | Official Inngest skills to add durable, event-driven functions to TypeScript apps: setup, steps/waits, events and fan-out, flow control… | `inngest-api`, `inngest-api-cli`, `inngest-brownfield-audit`, `inngest-cli`, `inngest-cloud`, `inngest-durable-functions`, `inngest-events`, `inngest-flow-control`, `inngest-middleware`, `inngest-realtime`, `inngest-setup`, `inngest-steps`, `inngest-v3-v4-migration` | [inngest/inngest-skills](https://github.com/inngest/inngest-skills) | Apache-2.0 |
| [durable-tasks-trigger-dev--trigger.dev--triggerdotdev](durable-tasks-trigger-dev--trigger.dev--triggerdotdev/) | Official Trigger.dev skills to bootstrap Trigger.dev in a project, author durable background tasks, schedules and queues, show realtime run progress in a frontend,… | `trigger-authoring-tasks`, `trigger-cost-savings`, `trigger-getting-started`, `trigger-realtime-and-frontend` | [triggerdotdev/trigger.dev](https://github.com/triggerdotdev/trigger.dev) | MIT |
| [google-workspace--cli--googleworkspace](google-workspace--cli--googleworkspace/) | gws CLI skills to automate Gmail, Drive, Calendar, Sheets, Docs, Slides, Chat, Tasks, Forms, Apps Script and Workspace events with structured JSON, plus cross-service… | `gws-admin-reports`, `gws-calendar`, `gws-calendar-agenda`, `gws-calendar-insert`, `gws-chat`, `gws-chat-send`, `gws-classroom`, `gws-docs`, `gws-docs-write`, `gws-drive`, `gws-drive-upload`, `gws-events`, `gws-events-renew`, `gws-events-subscribe`, `gws-forms`, `gws-gmail`, `gws-gmail-forward`, `gws-gmail-read`, `gws-gmail-reply`, `gws-gmail-reply-all`, `gws-gmail-send`, `gws-gmail-triage`, `gws-gmail-watch`, `gws-keep`, `gws-meet`, `gws-people`, `gws-script`, `gws-script-push`, `gws-shared`, `gws-sheets`, `gws-sheets-append`, `gws-sheets-read`, `gws-slides`, `gws-tasks`, `gws-workflow`, `gws-workflow-email-to-task`, `gws-workflow-file-announce`, `gws-workflow-meeting-prep`, `gws-workflow-standup-report`, `gws-workflow-weekly-digest` | [googleworkspace/cli](https://github.com/googleworkspace/cli) | Apache-2.0 |
| [notion-api--skills--makenotion](notion-api--skills--makenotion/) | Official Notion skills for the ntn CLI: call any Notion API endpoint (pages, databases, file uploads), deploy and manage Notion Workers, and scaffold Notion Apps. | `notion-apps`, `notion-cli` | [makenotion/skills](https://github.com/makenotion/skills) | MIT |
| [office-documents--skills--anthropics](office-documents--skills--anthropics/) | Anthropic's document skills to create, read, edit and convert Word, Excel, PowerPoint and PDF files (tracked changes/comments, formulas and recalculation, slide… | **`docx`**, **`pdf`**, **`pptx`**, **`xlsx`** | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| [platform-scrapers--agent-skills--apify](platform-scrapers--agent-skills--apify/) | Official Apify skills to run ready-made Apify Actors for structured data from Instagram, TikTok, YouTube, LinkedIn, X, Google Maps/Search, Reddit, Airbnb and more,… | `apify-actor-development`, `apify-actor-runtime`, `apify-actorization`, `apify-ultimate-scraper` | [apify/agent-skills](https://github.com/apify/agent-skills) | Apache-2.0 |
| [scenarios-make--make-skills--integromat](scenarios-make--make-skills--integromat/) | Official Make.com skills to explore, build, run and debug Make scenarios through Make's MCP server, plus Make Endpoints, Functions v2 and secure credential requests. | `make-credential-requests`, `make-endpoints`, `make-functions-v2`, `make-scenario-building`, `make-scenario-explore`, `make-scenario-operations`, `make-scenario-reference` | [integromat/make-skills](https://github.com/integromat/make-skills) | MIT |
| [scripting-automation--awesome-copilot--github](scripting-automation--awesome-copilot--github/) | Turns a screen recording of a repetitive manual process into working automation (shell/Python/AppleScript scripts with dry-run, plus cron/launchd/GitHub Actions… | **`automate-this`** | [github/awesome-copilot](https://github.com/github/awesome-copilot) | MIT |
| [web-scraping--cli--firecrawl](web-scraping--cli--firecrawl/) | Official Firecrawl CLI skills to search the web, scrape/map/crawl sites into clean markdown, run AI structured extraction, download sites and monitor pages for changes. | `firecrawl`, `firecrawl-agent`, `firecrawl-alexandria`, `firecrawl-crawl`, `firecrawl-developer-index`, `firecrawl-download`, `firecrawl-interact`, `firecrawl-map`, `firecrawl-monitor`, `firecrawl-parse`, `firecrawl-research-index`, `firecrawl-scrape`, `firecrawl-search` | [firecrawl/cli](https://github.com/firecrawl/cli) | ISC |
| [workflows-n8n--skills--n8n-io](workflows-n8n--skills--n8n-io/) | Official n8n-team skills that teach the agent to design, build, debug and publish n8n workflows (expressions, Code nodes, loops/pagination, error handling,… | `n8n-agents-official`, `n8n-ai-nodes-official`, `n8n-binary-and-data-official`, `n8n-code-nodes-official`, `n8n-credentials-and-security-official`, `n8n-data-tables-official`, `n8n-debugging-official`, `n8n-error-handling-official`, `n8n-expressions-official`, `n8n-extending-mcp-official`, `n8n-loops-official`, `n8n-node-configuration-official`, `n8n-subworkflows-official`, `n8n-workflow-lifecycle-official`, `using-n8n-skills-official` | [n8n-io/skills](https://github.com/n8n-io/skills) | Apache-2.0 |
| [workflows-n8n-mcp--n8n-skills--czlonkowski](workflows-n8n-mcp--n8n-skills--czlonkowski/) | Popular community n8n pack (by the n8n-mcp author) for building, validating and fixing n8n workflows through the czlonkowski n8n-mcp MCP server, plus self-hosting and… | `n8n-agents`, `n8n-binary-and-data`, `n8n-code-javascript`, `n8n-code-python`, `n8n-code-tool`, `n8n-error-handling`, `n8n-expression-syntax`, `n8n-mcp-tools-expert`, `n8n-multi-instance`, `n8n-node-configuration`, `n8n-self-hosting`, `n8n-subworkflows`, `n8n-validation-expert`, `n8n-workflow-patterns`, `using-n8n-mcp-skills` | [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | MIT |
| [workflows-zapier--agent-skills--zapier](workflows-zapier--agent-skills--zapier/) | Official Zapier skills to install the Zapier SDK CLI and create, list, inspect run history of, modify and add AI steps to code-based durable Zapier Workflows. | `workflows-ai-by-zapier`, `workflows-create`, `workflows-doctor`, `workflows-history`, `workflows-install`, `workflows-list`, `workflows-modify` | [zapier/agent-skills](https://github.com/zapier/agent-skills) | MIT |

## Start here

Install the core preset, then ask Claude to **explain this project**. The custom `explain-automation` skill reads the repo and writes an overview with diagrams, citing `path:line`, and suggests which other skills in this category fit the project.
