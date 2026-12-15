# BACKEND: overlaps and exclusions

> **Note:** this file records the research decisions. The installable preset lists are in [`presets/`](presets/); if a count or name here differs, `presets/core.txt` is current. Skills renamed to avoid clashes are listed in each pack's SOURCE.md.

Snapshot date: 2026-12-16. Each candidate below was cloned from its original GitHub repo (the pinned commit is in each pack's SOURCE.md). Aggregators (skills.sh, tessl, mcpservers.org, etc.) were used only to find repos.

## Overlap groups (winner per job)

| Job | Winner (kept) | Alternatives (not kept, or kept for a narrower scope) | Why the winner |
|---|---|---|---|
| Postgres schema, indexing, query tuning, RLS, pooling | `supabase-postgres-best-practices` (supabase/agent-skills) | neondatabase/postgres-skills `postgres-best-practices`; planetscale/database-skills `postgres`; wshobson `postgresql-table-design` and `sql-optimization-patterns` | Official, the most widely adopted, and works on any Postgres. Each of its 30+ rules is a short file ranked by impact, with wrong and right SQL. Neon's skill is a solid choice for ops topics (replication, backups, major upgrades, isolation levels), but its trigger description is the same as Supabase's, so the two would compete. PlanetScale's version contains a hosting plug and points to remote reference URLs. The wshobson versions are thinner. |
| General REST/GraphQL API design (naming, versioning, pagination, errors, rate limits) | `api-design-principles` (wshobson) | addyosmani/agent-skills `api-and-interface-design`; wshobson `openapi-spec-generation` | wshobson covers REST and GraphQL more broadly, with references for REST, GraphQL schema and a checklist. Addy Osmani's skill is excellent on contract-first design, Hyrum's Law and idempotency keys, but most of it duplicates wshobson's. Swap it in if you prefer that style. |
| OpenAPI spec authoring and linting | `api-design` (wso2/agent-skills) | wshobson `openapi-spec-generation` | Guided design-first workflow, Spectral-based assessment (REST guidelines, OWASP API Top 10, agent readiness) and auto-fix. Complements `api-design-principles` rather than duplicating it. |
| GraphQL schema design | `graphql-schema` (apollographql/skills) | wshobson `api-design-principles/references/graphql-schema-design.md` (stays inside that skill) | Official Apollo skill, vendor-neutral, deeper on nullability, pagination, errors and security. |
| gRPC / Protobuf | `protobuf` (bufbuild/claude-plugins) for schema and tooling; `golang-grpc` (samber) for Go server code | community gRPC skills (melodic-software, jeremylongshore, terminalskills) | Official from Buf, the maintainers of the standard protobuf toolchain. The samber skill only covers Go implementation, so the two complement each other. |
| Backend architecture (Clean/Hexagonal/DDD, microservices, CQRS, event sourcing, sagas) | wshobson `architecture-patterns`, `microservices-patterns`, `cqrs-implementation`, `event-store-design`, `projection-patterns`, `saga-orchestration` | none comparable from an official org | Best-maintained vendor-neutral set. CQRS, event store and projections are three complementary parts of event sourcing. Only `cqrs-implementation` and `saga-orchestration` are in CORE. |
| Payments (Stripe) | `stripe-best-practices` (+ `stripe-docs`, `stripe-implementation-planner`, `connect-recommend`) from stripe/ai | wshobson `stripe-integration`, `billing-automation`, `paypal-integration` | Official and current (API version 2026-11-18). wshobson's Stripe guidance is generic and can go stale. |
| Auth / authz, generic | wshobson `auth-implementation-patterns` | — | Vendor-neutral JWT, OAuth2, sessions and RBAC. |
| Auth, library-specific | better-auth/skills (6 skills, not redistributable); `nestjs-auth` for NestJS | neon-auth (Managed Better Auth on Neon) | Each is only relevant to its own stack, so they don't compete with the generic skill. |
| DB migrations | wshobson `database-migration` (generic, zero-downtime, several ORMs) | `django-safe-migration` (Django), `prisma-cli` (Prisma migrate) are kept as stack-specific | Generic winner goes in CORE. The stack-specific skills only trigger in their own frameworks. |
| Background jobs / durable workflows | `temporal-developer` (temporalio) for durable workflows; wshobson `python-background-jobs` (Celery/RQ patterns); `django-celery-expert` for Django | wshobson `workflow-orchestration-patterns` (Temporal concepts); inngest/inngest-skills; triggerdotdev/skills; community BullMQ skills | Temporal is open source, official and multi-language. Inngest and Trigger.dev are tied to their SaaS products, and Trigger.dev's repo has no license. The BullMQ skills found were thin community copies. |
| FastAPI | `fastapi` (official, inside fastapi/fastapi) | wshobson `fastapi-templates`; many community fastapi skills | Official and versioned with the library. |
| NestJS | nestjs/agent-skills (5 of 6 skills) | Kadajett/agent-nestjs-skills, m8ig/be-skills | Official. `nestjs-testing` is left to PRODUCTION. |
| Node.js / Express / Fastify | wshobson `nodejs-backend-patterns` | — | No official Express or Fastify skill exists. |
| Go | samber/cc-skills-golang (8 backend-relevant skills) | cxuu/golang-skills (Apache-2.0, 20 style-guide skills); spf13/go-skills; madflojo/go-style-agent-skill | There is no official Go-team skill. samber's collection is the most adopted and covers backend topics (database, gRPC, layout) that cxuu's lacks. |
| Django | vintasoftware/django-ai-plugins (4 skills) | saaspegasus/django-skills (only dependency and type-fix utilities); community django-pro and django-expert copies | Django has no official skills. Vinta is a reputable Django consultancy and its skills are deep. |
| Redis / caching | redis/agent-skills `redis-core` (CORE), `redis-connections`, `redis-clustering` | simba-git/redis-best-practices (personal) | Official. |
| MongoDB | mongodb/agent-skills `mongodb-schema-design`, `mongodb-query-optimizer`, `mongodb-connection` | romiluz13/mongodb-agent-skills (community mirror) | Official. |
| MySQL | planetscale/database-skills `mysql` | — | The only MySQL/InnoDB skill from an authoritative vendor. It contains a PlanetScale hosting plug (see the pack's SOURCE.md). |
| Postgres BaaS / serverless platforms | `supabase` skill (in the Supabase pack) | neondatabase/agent-skills (`neon`, `neon-postgres`, `neon-auth`, …) | We kept one platform skill, from the pack we already ship for Postgres rules. Neon's skills are good and Apache-2.0; add them if your users run on Neon. |
| ORM | prisma/skills (6 skills) | Drizzle: no official skill exists (checked the drizzle-orm repo and the likely drizzle-team skill repo names); community drizzle skills are unvetted. `nestjs-data` covers @nestjs/drizzle and TypeORM. | Official Prisma. |

## CORE preset (15 skills, non-overlapping)

api-design-principles, architecture-patterns, microservices-patterns, cqrs-implementation, saga-orchestration, auth-implementation-patterns, database-migration (wshobson) · supabase-postgres-best-practices · stripe-best-practices · fastapi · nestjs, nestjs-feature · graphql-schema · protobuf · redis-core

## Considered and left out

| Source | Reason |
|---|---|
| neondatabase/postgres-skills `postgres-best-practices` (Apache-2.0) | Good, but overlaps the Supabase Postgres winner (same triggers). It is the best alternative if you want deeper ops coverage. |
| neondatabase/agent-skills (neon, neon-postgres, neon-auth, neon-functions, …) | Vendor-platform specific and redundant with the Supabase platform skill and the Postgres winner. Optional add-on. |
| planetscale/database-skills `postgres`, `vitess`, `neki` | `postgres` has a hosting plug and overlaps Supabase. Vitess and Neki only apply to PlanetScale. |
| planetscale/skills | Operates the PlanetScale product, not backend design. |
| addyosmani/agent-skills `api-and-interface-design` | Overlaps `api-design-principles`. The rest of that repo belongs to PRODUCTION/workflow categories. |
| wshobson `postgresql-table-design`, `sql-optimization-patterns`, `stripe-integration`, `billing-automation`, `paypal-integration`, `fastapi-templates`, `workflow-orchestration-patterns`, `openapi-spec-generation` | Each loses to an official or stronger winner in its group. |
| wshobson `pci-compliance`, `backend-api-security` plugin | SECURITY category. |
| wshobson `temporal-python-testing`, `python-resilience`, `go-concurrency-patterns` | Testing belongs to PRODUCTION. Resilience is covered by `microservices-patterns`. Go concurrency is covered by samber `golang-concurrency`. |
| temporalio/skill-temporal-developer | Identical content to the kept copy in temporalio/agent-skills (verified with diff). The standalone repo keeps the skill at its root, which makes a poor folder to copy. |
| temporalio/agent-skills `temporal-ops`, `temporal-observability`, `temporal-serverless`, `temporal-cloud-setup` | Ops/infra/monitoring (PRODUCTION), and Temporal Cloud is a paid service. |
| inngest/inngest-skills (Apache-2.0) | Tied to the Inngest service. Temporal plus Celery patterns cover the job. Optional for Inngest users. |
| triggerdotdev/skills | No license file. Tied to the Trigger.dev service, and mostly about AI-agent tasks. |
| Community BullMQ skills (sickn33, popey, davila7 copies) | Mirrors and aggregators with thin or placeholder content. No official Taskforcesh skill. |
| laravel/boost `laravel-best-practices` (MIT) | Rule files are Blade templates (`*.blade.php`) that Laravel Boost renders when installing (`php artisan boost:install`). They aren't standalone; Laravel users should install them through Boost. |
| laravel/agent-skills | No license file. Its three skills are starter-kit upgrade, Laravel Cloud deploy and Nightwatch monitoring, so not backend design. |
| Amplicode/spring-skills | No license file. Tied to the Amplicode IDE plugin. No official Spring skill library exists (Spring AI only ships tooling to load skills). |
| igmarin/rails-agent-skills | Community project with a reviewer warning on Tessl. Not vetted enough, and no official Rails skill exists. |
| saaspegasus/django-skills | Only fix-types and dependency-upgrade utilities, nothing on backend design. |
| vintasoftware `django-reviewer` | Code review belongs to PRODUCTION. |
| nestjs/agent-skills `nestjs-testing` | Testing belongs to PRODUCTION. |
| stripe/ai `stripe-pay`, `stripe-projects`, `stripe-bfcm-dashboard`, `stripe-directory`, `stripe-apps`, `metronome`, `connect-required-verification-information` | stripe-pay moves real money and stripe-projects provisions third-party services; both are risky for an agent. The rest are niche or dashboards. |
| apollographql `apollo-client`, `apollo-ios`, `apollo-kotlin`, `graphql-operations`, `apollo-mcp-server`, `apollo-connectors`, `graphos-factory`, `apollo-router`, `rover` | Client-side (FRONTEND or mobile), AGENTS, deprecated, or GraphOS platform ops. |
| redis agent/LLM skills (`add-agent-memory`, `redis-semantic-cache`, `redis-search`, …), `redis-security`, `redis-observability` | AGENTS, SECURITY and PRODUCTION categories. |
| mongodb `mongodb` front-door, `mongodb-mcp-setup`, `mongodb-natural-language-querying`, `mongodb-search-and-ai`, stream processing, QE sizing | Routing to Atlas, MCP setup, AGENTS or niche Atlas features. |
| prisma `prisma-compute`, `prisma-driver-adapter-implementation`, `prisma-database-setup`/`prisma-postgres` (deprecated aliases), `prisma-mongodb-upgrade` | Deployment hosting, contributor-only, deprecated stubs, or niche. |
| cloudflare/skills (`workers-best-practices`, `durable-objects`, …) | Platform runtime and deployment. Better placed in an infra category, not backend design. |
| cxuu/golang-skills, spf13/go-skills, madflojo/go-style-agent-skill | Alternatives to samber's Go collection: style-guide focused or opinion pieces. |
| Drizzle ORM | No official drizzle-team skill exists. Community skills are unvetted, and some are flagged risky by registry scanners. |
| Community "api-design" / "openapi" skills on skills.sh (bm629, oakoss, kentoshimizu, …) | Individual authors without track record. Better sources were chosen. |

## Security sanity check (all kept skill folders)

- **Executable files found and read:** wshobson `api-design-principles/assets/rest-api-template.py` is an inert FastAPI example that imports only fastapi, pydantic and uvicorn. wso2 `api-design/scripts/assess.js` only runs `spectral --version` and `spectral lint`, writes a local HTML report and optionally opens it with `open`, `xdg-open` or `start`. It makes no network calls and doesn't read environment variables. The wso2 Spectral custom functions are pure rule checks. The `report_template.html` script only renders embedded JSON. bufbuild `Makefile.example` runs only buf commands. samber `golang-project-layout/assets/Makefile` and `.gitignore` are templates with no remote fetches.
- **Greps across all 60 folders:** checked for curl/wget piped to a shell, remote `.sh`/`.ps1` URLs, `iex`/Invoke-Expression, base64 decoding, `atob`, "dangerously", bypassPermissions, `--no-verify`, skip-permissions, prompt-override phrases and env dumps. Every hit was a false positive (`|env|` block parameters in Ruby test code, the `env-variables` rule name, Django `__iexact`).
- **Pre-approved tools to review:** some frontmatter `allowed-tools` fields grant tools up front. Apollo skills allow `Bash(npm:*)`, `Bash(npx:*)` and `Bash(node:*)`. samber Go skills allow `Bash(go:*)`, `Bash(golangci-lint:*)` and `Bash(git:*)`, and golang-grpc adds WebFetch and context7 MCP. Stripe skills allow only scoped `stripe` CLI subcommands.
- **Instructions that fetch remote content:** the `supabase` skill tells the agent to fetch supabase.com/changelog.md. stripe-best-practices falls back to docs.stripe.com/.well-known/skills/. planetscale `mysql` links to its reference files on raw.githubusercontent.com. All three are first-party hosts.
- **Nothing rejected on security grounds.** stripe-pay was excluded as a precaution because it moves money.
