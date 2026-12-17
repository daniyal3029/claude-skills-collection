# BACKEND: Backend skills

Server-side architecture and APIs: architecture patterns (clean/hexagonal, DDD, CQRS, sagas, microservices), REST/GraphQL/gRPC endpoint design, OpenAPI review, databases (Postgres, MySQL, MongoDB, Redis, Prisma), auth, payments, durable workflows, and framework best practices (FastAPI, NestJS, Django, Go).

**17 packs, 61 skills.** Every pack comes from the original author or official organization, pinned to an exact commit. Folder name = `<what-it-does>--<project>--<owner>`; each folder has `SOURCE.md` (repo, commit, license, notes), the upstream `LICENSE`, and `skills/<name>/SKILL.md`.

## Install

Run from the root of this repo. `--project` installs into the current project's `.claude/skills/`; leave it out to install for your user (`~/.claude/skills/`).

```bash
python3 install.py --category BACKEND --preset core --project   # recommended: one best skill per job, no overlaps (16 skills)
python3 install.py --category BACKEND --preset core --project --lean   # same skills, but only 3 load automatically; the rest run with /name
python3 install.py --category BACKEND --pack <pack-folder> --project   # one whole pack
python3 install.py --category BACKEND --skill <skill-name> --project   # one skill
```

Don't install the whole category. Every installed skill's description is loaded into every session, so extra skills cost tokens and can trigger on the wrong task. [OVERLAPS.md](OVERLAPS.md) explains which skill wins each job and why. Skills in **bold** below are in the core preset.

## Presets

| Preset | Skills |
|---|---|
| `auto (always-on in --lean)` | `explain-backend`, `api-design-principles`, `architecture-patterns` |
| `core` | `explain-backend`, `api-design-principles`, `architecture-patterns`, `microservices-patterns`, `cqrs-implementation`, `saga-orchestration`, `auth-implementation-patterns`, `database-migration`, `supabase-postgres-best-practices`, `stripe-best-practices`, `fastapi`, `nestjs`, `nestjs-feature`, `graphql-schema`, `protobuf`, `redis-core` |

## Packs

| Pack | What it does | Skills | Source | License |
|---|---|---|---|---|
| [project-explainer--custom--this-collection](project-explainer--custom--this-collection/) | Reads the current project and explains its backend side with file references, a diagram, one end-to-end flow, risks, and which skills from this collection to use next. | **`explain-backend`** | Written for this collection (no upstream repo) | MIT |
| [backend-architecture-api--agents--wshobson](backend-architecture-api--agents--wshobson/) | Vendor-neutral backend fundamentals: REST/GraphQL API design (naming, versioning, pagination, errors, rate limits), Clean/Hexagonal/DDD architecture, microservices,… | **`api-design-principles`**, **`architecture-patterns`**, **`auth-implementation-patterns`**, **`cqrs-implementation`**, **`database-migration`**, `event-store-design`, **`microservices-patterns`**, `nodejs-backend-patterns`, `projection-patterns`, `python-background-jobs`, **`saga-orchestration`** | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| [better-auth--skills--better-auth](better-auth--skills--better-auth/) | Official Better Auth skills: scaffold auth in TS/JS apps, configure server/client, sessions and adapters, email+password flows, organizations/RBAC/multi-tenancy, 2FA,… *(downloaded from the author at install time; license does not allow re-hosting)* | `better-auth-best-practices`, `better-auth-security-best-practices`, `create-auth`, `email-and-password-best-practices`, `organization-best-practices`, `two-factor-authentication-best-practices` | [better-auth/skills](https://github.com/better-auth/skills) | NONE |
| [django-backend--django-ai-plugins--vintasoftware](django-backend--django-ai-plugins--vintasoftware/) | Django skills from Vinta Software (long-time Django consultancy): models/ORM/views/DRF APIs and performance, Celery background tasks, zero-downtime Django migrations… | `cdrf-expert`, `django-celery-expert`, `django-expert`, `django-safe-migration` | [vintasoftware/django-ai-plugins](https://github.com/vintasoftware/django-ai-plugins) | MIT |
| [durable-workflows-temporal--agent-skills--temporalio](durable-workflows-temporal--agent-skills--temporalio/) | Official Temporal skill for durable workflows and background job orchestration: workflows/activities/workers, signals/queries/updates, sagas, versioning,… | `temporal-developer` | [temporalio/agent-skills](https://github.com/temporalio/agent-skills) | MIT |
| [fastapi-official--fastapi--fastapi](fastapi-official--fastapi--fastapi/) | Official FastAPI skill shipped inside the fastapi package: Annotated params, dependencies, Pydantic models, response models, streaming/SSE, routers, and upgrade… | **`fastapi`** | [fastapi/fastapi](https://github.com/fastapi/fastapi) | MIT |
| [go-backend--cc-skills-golang--samber](go-backend--cc-skills-golang--samber/) | Go backend skills from a well-known Go library author (samber/lo, samber/do): project layout, error handling, concurrency, context propagation, database/sql/sqlx/pgx… | `golang-concurrency`, `golang-context`, `golang-database`, `golang-design-patterns`, `golang-error-handling`, `golang-grpc`, `golang-project-layout`, `golang-structs-interfaces` | [samber/cc-skills-golang](https://github.com/samber/cc-skills-golang) | MIT |
| [graphql-schema-server--skills--apollographql](graphql-schema-server--skills--apollographql/) | Official Apollo skills: GraphQL schema design best practices (types, nullability, naming, pagination, errors, security), building GraphQL servers with Apollo Server… | `apollo-federation`, `apollo-server`, **`graphql-schema`** | [apollographql/skills](https://github.com/apollographql/skills) | MIT |
| [mongodb-data-modeling--agent-skills--mongodb](mongodb-data-modeling--agent-skills--mongodb/) | Official MongoDB skills: document schema design patterns and anti-patterns (embed vs reference, unbounded arrays, validation), query and index optimization, and… | `mongodb-connection`, `mongodb-query-optimizer`, `mongodb-schema-design` | [mongodb/agent-skills](https://github.com/mongodb/agent-skills) | Apache-2.0 |
| [mysql-best-practices--database-skills--planetscale](mysql-best-practices--database-skills--planetscale/) | PlanetScale's MySQL/InnoDB skill: schema and primary-key design, data types/charsets, composite and covering indexes, query tuning with EXPLAIN, transactions/locking,… | `mysql` | [planetscale/database-skills](https://github.com/planetscale/database-skills) | MIT |
| [nestjs-official--agent-skills--nestjs](nestjs-official--agent-skills--nestjs/) | Official NestJS skills: project setup and module system, adding endpoints (controllers/services/validation), databases via @nestjs/drizzle and @nestjs/typeorm,… | **`nestjs`**, `nestjs-auth`, `nestjs-data`, **`nestjs-feature`**, `nestjs-production` | [nestjs/agent-skills](https://github.com/nestjs/agent-skills) | MIT |
| [openapi-design-assessment--agent-skills--wso2](openapi-design-assessment--agent-skills--wso2/) | Design OpenAPI 3.x specs from scratch through a guided flow, then assess and auto-fix them for REST design quality, OWASP API Top 10 security and AI-agent readiness,… | `api-design` | [wso2/agent-skills](https://github.com/wso2/agent-skills) | Apache-2.0 |
| [postgres-best-practices--agent-skills--supabase](postgres-best-practices--agent-skills--supabase/) | Official Supabase skills: impact-ranked Postgres rules (indexes, query plans, connection pooling, RLS, schema design, locking, pagination, N+1) usable on any… | `supabase`, **`supabase-postgres-best-practices`** | [supabase/agent-skills](https://github.com/supabase/agent-skills) | MIT |
| [prisma-orm--skills--prisma](prisma-orm--skills--prisma/) | Official Prisma skills: set up Prisma ORM and connect a database, write queries with the Prisma Client API, use the CLI/migrations, and upgrade v6->v7 or v6/v7->Prisma 8. | `prisma-cli`, `prisma-client-api`, `prisma-orm-setup`, `prisma-postgres-setup`, `prisma-postgres-upgrade`, `prisma-upgrade-v7` | [prisma/skills](https://github.com/prisma/skills) | MIT |
| [protobuf-grpc--claude-plugins--bufbuild](protobuf-grpc--claude-plugins--bufbuild/) | Official Buf skill for Protocol Buffers and gRPC/Connect: .proto design, buf.yaml/buf.gen.yaml, buf lint/breaking, protovalidate, schema evolution and troubleshooting. | **`protobuf`** | [bufbuild/claude-plugins](https://github.com/bufbuild/claude-plugins) | Apache-2.0 |
| [redis-caching-data--agent-skills--redis](redis-caching-data--agent-skills--redis/) | Official Redis skills: choosing data structures and key naming for caching, sessions, counters and leaderboards; client connection pooling and pipelining; Redis… | `redis-clustering`, `redis-connections`, **`redis-core`** | [redis/agent-skills](https://github.com/redis/agent-skills) | MIT |
| [stripe-payments--ai--stripe](stripe-payments--ai--stripe/) | Official Stripe skills: integration best practices (Checkout Sessions vs PaymentIntents, webhooks, subscriptions/Billing, Connect, Tax, restricted API keys), Stripe… | `connect-recommend`, **`stripe-best-practices`**, `stripe-docs`, `stripe-implementation-planner` | [stripe/ai](https://github.com/stripe/ai) | MIT |

## Start here

Install the core preset, then ask Claude to **explain this project**. The custom `explain-backend` skill reads the repo and writes an overview with diagrams, citing `path:line`, and suggests which other skills in this category fit the project.
