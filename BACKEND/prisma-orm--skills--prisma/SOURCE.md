# skills (prisma)

**What it does:** Official Prisma skills: set up Prisma ORM and connect a database, write queries with the Prisma Client API, use the CLI/migrations, and upgrade v6->v7 or v6/v7->Prisma 8.

| | |
|---|---|
| Source | https://github.com/prisma/skills |
| Commit | `78e8a4c8458f088b772d1d0177c3a632024d3f3d` (2026-12-15) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `prisma-orm-setup`
- `prisma-client-api`
- `prisma-cli`
- `prisma-postgres-setup`
- `prisma-upgrade-v7`
- `prisma-postgres-upgrade`

## Notes
Skill folders sit at repo root. Requires Node + prisma package. prisma-postgres-setup provisions a Prisma Postgres database (hosted Prisma service with a free tier) and is cross-referenced by prisma-orm-setup. Skipped: prisma-database-setup and prisma-postgres (deprecated alias stubs), prisma-compute (deployment to Prisma's hosting = not backend design), prisma-driver-adapter-implementation (for Prisma adapter authors), prisma-mongodb-upgrade (niche). Not in core because ORM choice is project-specific. No scripts.
