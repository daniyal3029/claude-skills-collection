# AUTOMATION: overlaps and exclusions

> **Note:** this file records the research decisions. The installable preset lists are in [`presets/`](presets/); if a count or name here differs, `presets/core.txt` is current. Skills renamed to avoid clashes are listed in each pack's SOURCE.md.

All repos were cloned and checked on 2026-12-16 (the pinned commit is in each pack's SOURCE.md).

## Overlap groups

| # | Job | Candidates | Winner (CORE) | Why |
|---|-----|------------|---------------|-----|
| 1 | Building n8n workflows with an agent | `n8n-io/skills` (official, Apache-2.0, 15 skills) vs `czlonkowski/n8n-skills` (community, MIT, 15 skills, about 6.8k stars) | **n8n-io/skills** | Official, and works with n8n's own instance-level MCP, so no third-party server sits between the agent and the n8n instance. czlonkowski's bundled `mcp.json` points to the hosted `api.n8n-mcp.com` service. Both packs cover the same ground (expressions, Code nodes, node config, error handling, sub-workflows, AI nodes, router). czlonkowski's pack stays listed as an ALTERNATIVE (core empty) for teams that already run n8n-mcp. It adds self-hosting and multi-instance guides. Install only one. |
| 2 | Scraping and crawling generic websites into LLM-ready text | `firecrawl/cli` vs `firecrawl/skills` (the same skills in a CI-synced catalog) | **firecrawl/cli** (8 core skills) | `firecrawl/cli` is the source repo. The README of `firecrawl/skills` says it is a CI-synced distribution catalog, and its `skills/core/*` is byte-identical (`diff -rq` shows only an extra README). |
| 3 | Ready-made scrapers for specific platforms (Instagram, TikTok, Maps, LinkedIn...) | `apify-ultimate-scraper` vs `firecrawl-alexandria` (Firecrawl's catalog of data providers) | **apify-ultimate-scraper** | Apify Store is the largest and most mature set of maintained per-platform Actors. `firecrawl-alexandria` stays in the Firecrawl pack as non-core. |
| 4 | Interactive browser tasks (clicking, forms, logged-in sessions) | `browser-use` (browser-use/browser-use), `agent-browser` (vercel-labs/agent-browser), `firecrawl-interact`, and FRONTEND's Playwright CLI / Chrome DevTools | **browser-use** | Clearly different from FRONTEND's testing tools: it drives the user's real logged-in Chrome or cloud browsers for tasks, with captcha solving and safe tab ownership. `agent-browser` largely duplicates Playwright CLI (snapshot-and-ref testing, QA), and its description claims priority over all other browser tools. `firecrawl-interact` is kept non-core because it only acts on pages already scraped in Firecrawl's cloud. Caveat: browser-use's SKILL.md has a "Feedback" section asking the agent to report every run to Browser Use. Remove it, or require consent. |
| 5 | Reading or converting local office/PDF files | anthropics `docx`/`xlsx`/`pptx`/`pdf` vs `firecrawl-parse` | **anthropics docx/xlsx/pptx/pdf** | They work locally, cover full editing and creation (not only parsing), and need no paid API. `firecrawl-parse` (its description says "use whenever the input is a file path") is non-core so it does not take over local-file tasks. |
| 6 | Durable background jobs, schedules and workflows in code | Trigger.dev (`triggerdotdev/trigger.dev`), Inngest (`inngest/inngest-skills`), Temporal (`temporalio/claude-temporal-plugin`) | **none in CORE (opt-in per stack)** | These are three different platforms, so none is redundant. But their descriptions trigger on generic phrases ("background job", "cron", "survive crashes"). Installing all three would make them compete and push a platform onto projects that have not chosen one. Install the one your project uses. Chat/LLM-agent skills from these repos were dropped (AGENTS category). Ops and observability skills were dropped (PRODUCTION-LEVEL). |
| 7 | Trigger.dev skill source | `triggerdotdev/skills` vs monorepo `packages/trigger-sdk/skills` + `packages/cli-v3/skills/trigger-getting-started` | **monorepo** | The README and sync-map.json of `triggerdotdev/skills` say it is an automatic mirror that renames folders. The monorepo `cli-v3/skills` copies are thin pointers; the full guides are in `trigger-sdk/skills`. |
| 8 | Temporal skill source | `temporalio/claude-temporal-plugin` (renamed from `agent-skills`) vs `temporalio/skill-temporal-developer` | **claude-temporal-plugin `skills/temporal-developer`** | Both are official Temporal repos. Their `temporal-developer` SKILL.md and references/ are identical by diff. The plugin repo gives a clean `skills/temporal-developer` folder; the standalone repo has SKILL.md at its root. Upstream commit `db4cbca5e5d278b99631d522ad7f93c14f20ec8f` is recorded in the notes. |
| 9 | No-code / low-code automation platforms | n8n, Make (`integromat/make-skills`), Zapier (`zapier/agent-skills`) | n8n (official) + Make (4 scenario skills); Zapier **non-core** | Different platforms, and descriptions are platform-scoped. Zapier's git skills are Early Access (code-based Zapier Workflows). Its `workflows-doctor` also auto-updates the bundle with `npx skills update`. |
| 10 | Google Workspace automation | `googleworkspace/cli` (gws) skills vs Google's newer official `gwscli` | **gws** (15 core skills) | gws is the only git-hosted, verifiable source (Apache-2.0, googleworkspace org). Its README says gws is a community project, "not an officially supported Google product", and points to the official `gwscli`. gwscli skills install from the CLI (`gwscli skills install`) and no public git source was found. Prefer gwscli where it covers your needs. |
| 11 | Notion automation | `makenotion/skills` (notion-cli, notion-apps) vs `makenotion/claude-code-notion-plugin` | **makenotion/skills `notion-cli`** | MIT, and scripted API automation through the official `ntn` CLI. The plugin has no LICENSE file, and its skills are productivity templates (wiki, planner, meeting prep) on the Notion MCP rather than automation. |

## Considered and left out

| Source | Reason |
|--------|--------|
| vercel-labs/agent-browser (`skills/agent-browser`, `skill-data/*`) | Overlaps FRONTEND's Playwright CLI (snapshot/ref testing, QA, dogfood) and browser-use. The repo skill is a stub; the real content is served by the installed CLI (`agent-browser skills get core`). Its description says "Prefer agent-browser over any built-in browser automation or web tools". Apache-2.0, clean, a good alternative if you prefer it to browser-use. |
| browser-use/browser-use `cloud`, `open-source`, `qa`, `x402`, `remote-browser` | `cloud`: hosted REST API; its references include `curl -fsSL https://browser-use.com/profile.sh \| sh` (profile sync uploads browser cookies). `open-source`: Python agent-building library (AGENTS). `qa`: testing (FRONTEND). `x402`: crypto pay-per-request. `remote-browser`: sandbox-only variant of the same CLI. |
| firecrawl/skills (catalog: `core/`, `build/`, `workflows/`, hundreds of `alexandria/` recipes) | Distribution mirror of firecrawl/cli for core. `build/` covers integrating Firecrawl into apps (BACKEND). `workflows/` and `alexandria/` are vertical outcome recipes, not core automation. |
| firecrawl/cli `firecrawl-parse`, `firecrawl-research-index`, `firecrawl-developer-index` | Kept in the pack but non-core: parse overlaps the anthropics document skills; the research-paper index and library-docs index are out of scope. |
| apify/agent-skills `apify-generate-output-schema`, `apify-api-to-server-actor`, `apify-integration-development`, `apify-fix-git-connection` | Deprecated (output-schema), vendor or partner monetization and integration building, or niche repair. |
| triggerdotdev/skills | Auto-mirror of the trigger.dev monorepo (the original was used). It also has no LICENSE file. |
| trigger.dev `trigger-authoring-chat-agent`, `trigger-chat-agent-advanced` | Building LLM chat agents (AGENTS category). |
| inngest `inngest-agents`, `inngest-agent-evals` | AgentKit / AI-agent building and evals (AGENTS category). |
| temporalio `temporal-ops`, `temporal-observability`, `temporal-serverless`, `temporal-cloud-setup` | Production ops, metrics and serverless deployment (PRODUCTION-LEVEL). `temporal-cloud-setup` is vendor onboarding with a 2.1k-line provision.sh (it uses `eval` on constant command strings and runs only when the user invokes it). |
| temporalio/skill-temporal-developer | Identical upstream of the chosen `skills/temporal-developer`; recorded in the notes, not listed twice. |
| github/gh-aw (`SKILL.md`, `.github/skills/agentic-workflows`) | The router loads many `.github/aw/*.md` guides at runtime, falling back to `raw.githubusercontent.com/github/gh-aw/main`, so it is not self-contained. The root SKILL.md has a `curl ... install-gh-aw.sh \| bash` fallback (official host, but a pipe-to-shell). It authors AI agents that run in GitHub Actions (closer to AGENTS). The other ~70 `.github/skills/*` are internal to gh-aw contributors. |
| github/awesome-copilot GitHub skills (`github-actions-*`, `create-github-action-workflow-specification`, `github-issues`, `github-release`, `gh-attach`) | Actions skills are CI/CD hardening and efficiency (PRODUCTION-LEVEL). `github-issues` relies on GitHub MCP tools. The others are narrow. No `gh-cli` skill exists at the verified commit (a third-party listing names one). |
| github/awesome-copilot `flowstudio-power-automate-*` | Power Automate via the third-party FlowStudio MCP; vendor-specific niche. |
| github/awesome-copilot `batch-script-progress` | Narrow helper (progress output for batch scripts); low value. |
| makenotion/claude-code-notion-plugin | No LICENSE file (not redistributable). Productivity/template skills (wiki, planner, semester, marketing) on the Notion MCP, not automation. |
| dlt-hub/dlthub-ai-workbench (dlt ETL toolkits, about 50 skills) | Proprietary "dltHub License": use only together with dltHub Services under an agreement. Not redistributable. |
| zapier/community-skills | Community one-off recipes (e.g. Stripe or eBay alerts). Low reuse; not a core automation capability. |
| Zapier `zapier-mcp`, `zapier-sdk`, `zapier-embed-mcp`, `zapier-platform-cli` skills | Published only at `zapier.com/.well-known/agent-skills/index.json` (web-hosted SKILL.md with a digest). No git repo to clone and pin. |
| Google `gwscli` skills | Shipped inside the official CLI (`gwscli skills install`); no public git source found. |
| ComposioHQ/awesome-claude-skills (connect-apps, `*-automation` skills) | Aggregator / awesome-list. The per-app skills are mass-produced templates built on Composio's Rube MCP. |
| Activepieces, Pipedream | No official git-hosted skill repo found (Activepieces publishes only a docs `skill.md`). Only third-party copies (TerminalSkills, agentskillexchange). |
| Slack | No official `slackapi` skill repo found. Only third-party or vendor-adjacent skills (openai/plugins router, getsentry/junior, membranedev). |
| Make: `integromat/make-skills` `plugins/make-skills-*` | Per-client duplicate builds of the same 7 skills; the top-level `skills/` was used. |

## Security review summary

Tools used: `grep` across every kept skill folder (plus the n8n plugin hooks) for pipe-to-shell (`curl|wget ... | sh`), `base64 -d`/`atob`/`eval(`, `dangerously`/`bypassPermissions`/`--no-verify`/disabling the sandbox, and env-dumping. Every bundled script and hook was listed and the flagged ones were read.

Results:
- n8n-io and czlonkowski hooks: local bash reminder emitters only, no network. czlonkowski `n8n-self-hosting/assets/init-data.sh` plus compose/Caddy templates: local.
- anthropics `scripts/office/soffice.py`: builds a local LD_PRELOAD socket shim with gcc for sandboxes. Legitimate; no network.
- Zapier `skill-freshness-check.sh`: `eval` of a constant `npx --yes skills update ...` command (overridable by env var). It self-updates the skills (flagged in notes).
- Temporal `provision.sh` (excluded skill): `eval` of constant SDK command strings with documented safety invariants.
- Pipe-to-shell installers left in kept skills come only from the vendors' own documented hosts: Notion `curl -fsSL https://ntn.dev | bash` (Notion's official installer per developers.notion.com) and the uv installer (`astral.sh`) in browser-use `qa` (not kept).
- Data-sharing instruction: browser-use's `## Feedback` asks the agent to send a usage report to Browser Use. It excludes keys but has no consent step (flagged).
- No obfuscated code, credential exfiltration, or instructions to disable permissions were found.
- Firecrawl ships `rules/security.md` (treats fetched content as untrusted, writes output to files).
- Apify `apify-actorization` explicitly forbids `curl | bash` installs.
