# agent-skills (addyosmani)

**What it does:** Anti-sycophancy and session hygiene: doubt-driven-development sends each non-trivial claim/decision to a fresh-context subagent biased to disprove it; context-engineering structures rules files, context packing, budgets and restartable sessions for coding agents.

| | |
|---|---|
| Source | https://github.com/addyosmani/agent-skills |
| Commit | `57d90c8b288b6d87787e6451f24af6e095ef4488` (2026-12-02) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `doubt-driven-development`
- `context-engineering`

## Notes
Each skill bundles its own references/shared/*.md (self-contained). doubt-driven-development must run in the main session (spawns a reviewer subagent; degraded fallback inside subagents). Skipped as overlapping superpowers/mattpocock: idea-refine, interview-me, spec-driven-development, planning-and-task-breakdown, incremental-implementation, using-agent-skills, constraint-driven-development, source-driven-development. DEFERRED to PRODUCTION-LEVEL: test-driven-development, debugging-and-error-recovery, code-review-and-quality, code-simplification, ci-cd-and-automation, git-workflow-and-versioning, performance-optimization, deprecation-and-migration, documentation-and-adrs, observability-and-instrumentation, shipping-and-launch; security-and-hardening -> SECURITY; frontend-ui-engineering/accessibility-engineering/browser-testing-with-devtools -> FRONTEND; api-and-interface-design -> BACKEND. Repo hooks (sdd-cache, simplify-ignore, session-start) not needed for the selected skills.
