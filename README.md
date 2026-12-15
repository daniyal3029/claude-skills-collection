# Claude Skills Collection

A curated, de-duplicated set of **636 skills in 8 categories** for Claude Code (and any agent that reads `SKILL.md` files). Every pack comes from the original author or official organization, is pinned to the exact commit that was reviewed, and was scanned for unsafe content. Each category has a **core preset**: the best skill for each job and nothing that overlaps, so you get the benefit without filling Claude's context.

## Quick start

```bash
git clone https://github.com/daniyal3029/claude-skills-collection.git
cd your-project
python3 ../claude-skills-collection/install.py --category FRONTEND --preset core --project
```

That copies the frontend core skills into `your-project/.claude/skills/`. Start a new Claude Code session and they are active. Leave out `--project` to install for every project (`~/.claude/skills/`).

On Windows, use `py -3` instead of `python3`, or run `.\install.ps1` with the same arguments. Some upstream files have long paths: if git says `Filename too long`, clone with `git clone -c core.longpaths=true …` or into a short folder such as `C:\src`.

```bash
python3 install.py --list                                          # every category, preset and pack
python3 install.py --category BACKEND --category SECURITY --preset core --project
python3 install.py --category PRODUCTION-LEVEL --preset infra --project       # add-on preset
python3 install.py --category FRONTEND --pack nextjs--next.js--vercel --project
python3 install.py --skill training-checkpointing --project                   # one skill, any category
python3 install.py --all --preset core --dry-run                              # preview, copy nothing
```

Installed skills are never overwritten unless you pass `--force`. Requirements: Python 3.8+, and `git` for the few packs downloaded from their source at install time.

## Categories

| Folder | What it covers | Packs | Skills | Core preset |
|---|---|---|---|---|
| [FRONTEND](FRONTEND/) | UI design and taste, design systems, image/Figma to code, animation (GSAP, Lottie, Remotion), 3D (Three.js, WebGPU), framework best practices, browser testing | 36 | 147 + 1 plugin | 30 (~3.4k tokens) |
| [BACKEND](BACKEND/) | Architecture (clean/hexagonal, DDD, CQRS, sagas, microservices), REST/GraphQL/gRPC endpoints, OpenAPI, Postgres/MySQL/MongoDB/Redis/Prisma, auth, payments, FastAPI/NestJS/Django/Go | 17 | 61 | 16 (~1.9k) |
| [AGENTS](AGENTS/) | Claude API, MCP servers and apps, LangGraph, AI SDK, OpenAI Agents SDK, Google ADK, Pydantic AI, Mastra, CrewAI, multi-agent design, memory, RAG, voice, evals, tracing | 16 | 73 | 27 (~3.5k) |
| [AI-OPTIMIZER](AI-OPTIMIZER/) | Fewer tokens, context engineering, planning before coding, critical thinking instead of agreeing by default, subagents and parallel agents, writing skills/CLAUDE.md/hooks | 9 | 31 | 19 (~1.5k) |
| [AUTOMATION](AUTOMATION/) | n8n, Make, Zapier, Trigger.dev, Inngest, browser automation, scraping (Firecrawl, Apify), Office files, Google Workspace, Notion | 14 | 127 | 7 (~1.2k) |
| [SECURITY](SECURITY/) | Defensive only: Semgrep/CodeQL, differential and variant review, secure-coding guardrails, OWASP, threat modelling, supply chain, secrets, GitHub Actions, skill auditing, fuzzing, smart contracts | 13 | 75 + 1 link | 17 (~2.3k) |
| [PRODUCTION-LEVEL](PRODUCTION-LEVEL/) | TDD, debugging, code review, CI/CD, releases, ADRs, performance, Terraform/Docker/Kubernetes, OpenTelemetry/Sentry/Grafana/Datadog, SRE, deploys | 15 | 82 | 14 (~1.1k) |
| [ML-DL](ML-DL/) | Paper research and literature review, training pipelines and recipes, fine-tuning (TRL, PEFT), hyperparameter tuning, checkpointing, evaluation, experiment tracking, scikit-learn, GPU, Kaggle | 9 | 40 | 20 (~2.9k) |

Each category folder has a `README.md` (every pack, what it does, its source and license), `OVERLAPS.md` (which skill won each job and why the others lost), and `presets/`.

### "Explain this project" skills

Every category has a skill written for this collection that reads your repository and explains it from that category's angle, with diagrams and `path:line` citations, then suggests which other skills fit: `explain-frontend`, `explain-backend`, `explain-agents`, `explain-automation`, `explain-ai-setup`, `explain-security`, `explain-production-readiness`, `explain-ml-project`. They are in every core preset. Ask Claude to "explain this project" after installing.

## Why presets instead of everything

Claude loads the name and description of **every installed skill into every session**. Installing a whole category costs 3k–15k tokens before you type anything, and skills that do the same job compete to trigger. The core presets were built so that no two skills do the same job; [OVERLAPS.md](FRONTEND/OVERLAPS.md) in each category records the decision. Install the core preset for the areas you work in, then add packs or add-on presets when you need them. All eight core presets together are about 150 skills (~18k tokens), which is more than most projects need.

Some skills are also built into Claude apps: `claude-api` ships with Claude Code (so it is left out of the AGENTS core), and the Claude apps already ship `docx`, `xlsx`, `pptx`, `pdf` and `skill-creator`. Those copies are kept for other agents and for Claude Code users who don't have them; skip them if your client already has them.

## Safety

- **Sources:** only original repositories from the author or the official organization. Aggregator sites were used to find skills, never as the source.
- **Scanned:** `tools/scan_skills.py` checks every file for remote code piped to a shell, encoded execution, destructive commands, prompt injection, permission bypasses, credential exfiltration, hidden Unicode and shipped binaries. Every finding was reviewed by hand; the reviewed ones, with reasons, are in [tools/scan_allowlist.txt](tools/scan_allowlist.txt), and the latest report is [SECURITY-SCAN.md](SECURITY-SCAN.md). Run it yourself: `python3 -I tools/scan_skills.py . --report SECURITY-SCAN.md`.
- **Changes to upstream files** are rare and listed in that pack's `SOURCE.md`. For example, the browser-use skill told the agent to send usage reports on every run; that was changed to ask first.
- **Renames:** skills whose folder name differed from their declared name, or that clashed with another skill, were renamed (for example `sentry-security-review`, `github-codeql`, `semgrep-official`). Each rename is listed in the pack's `SOURCE.md`.
- The SECURITY category is defensive only. Offensive tooling was excluded.

## Licensing

Original work here (installer, tools, docs, presets and the `--custom--this-collection` skills) is MIT, see [LICENSE](LICENSE). Every other pack keeps its own license, kept in its folder and summarised in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md). Packs whose license doesn't allow redistribution are not stored here: the folder holds an `upstream.json`, and `install.py` downloads the files from the original repository at the reviewed commit when you install them.

## Layout

```
<CATEGORY>/
    README.md  OVERLAPS.md  presets/core.txt (+ add-on presets)
    <what-it-does>--<project>--<owner>/
        SOURCE.md       repo, exact commit, license, notes, changes made here
        LICENSE         upstream license
        skills/<name>/  the installable skill folders, each with SKILL.md
        plugin/         instead of skills/, for Claude Code plugins
        upstream.json   instead of skills/, when the license forbids re-hosting
        link.txt        install command, when the vendor only distributes it through its marketplace
```

For example `FRONTEND/design-taste--taste-skill--leonxlnx/` gives design taste, the project is taste-skill, and it comes from github.com/Leonxlnx.

## Contributing

1. Use the original repository and check that its license allows redistribution (otherwise add an `upstream.json`, as in the existing packs).
2. Copy only the skill folders into `<CATEGORY>/<what-it-does>--<project>--<owner>/skills/`, and add the upstream `LICENSE` and a `SOURCE.md` with the commit.
3. Check `OVERLAPS.md`: if an existing skill already does the job, say why yours is better or leave it out of the core preset.
4. Run `python3 -I tools/scan_skills.py .` and review every finding.

To update a pack, compare its source repository against the commit in `SOURCE.md` and copy the skill folders again.

## Credits

All third-party skills belong to their authors, including Anthropic, Vercel, OpenAI, Google, Microsoft, Hugging Face, Trail of Bits, Sentry, GitHub, HashiCorp, Cloudflare, Supabase, Stripe, Temporal, n8n, Notion and many independent authors. See each category README for the full list with links.
