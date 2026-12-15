# cli (firecrawl)

**What it does:** Official Firecrawl CLI skills to search the web, scrape/map/crawl sites into clean markdown, run AI structured extraction, download sites and monitor pages for changes.

| | |
|---|---|
| Source | https://github.com/firecrawl/cli |
| Commit | `1cb285d67f9e801d76588acc632a256e05165060` (2026-12-15) |
| License | ISC (declared in package.json; repo has no LICENSE file - the identical skills in firecrawl/skills carry an ISC LICENSE) |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `firecrawl`
- `firecrawl-search`
- `firecrawl-scrape`
- `firecrawl-map`
- `firecrawl-crawl`
- `firecrawl-agent`
- `firecrawl-monitor`
- `firecrawl-download`
- `firecrawl-interact`
- `firecrawl-alexandria`
- `firecrawl-parse`
- `firecrawl-research-index`
- `firecrawl-developer-index`

## Notes
Prereq: firecrawl-cli (npm i -g firecrawl-cli) + Firecrawl account/API key (keyless free tier; paid credits). allowed-tools restricted to Bash(firecrawl *). Umbrella 'firecrawl' description tells the agent to use Firecrawl for ordinary web research even when not named (will pre-empt built-in WebFetch/WebSearch). Non-core: firecrawl-interact (overlaps browser-use), firecrawl-alexandria (overlaps Apify ready-made scrapers), firecrawl-parse (overlaps anthropics docx/xlsx/pdf for local files), firecrawl-research-index / firecrawl-developer-index (paper search / library docs; out of scope). Not included: firecrawl-build*/firecrawl-workflows (only in the firecrawl/skills catalog). rules/security.md adds prompt-injection handling guidance.
