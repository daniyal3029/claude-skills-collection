# superpowers (obra)

**What it does:** Spec-first agent workflow: Socratic brainstorming to a design, bite-sized implementation plans, then execution by fresh subagents per task (two-stage review), parallel-agent dispatch, worktree isolation and evidence-before-claims verification.

| | |
|---|---|
| Source | https://github.com/obra/superpowers |
| Commit | `522986dabe61efd8bee711a6ffe30df679cf6195` (2026-12-11) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `brainstorming`
- `writing-plans`
- `executing-plans`
- `subagent-driven-development`
- `dispatching-parallel-agents`
- `verification-before-completion`
- `using-git-worktrees`
- `using-superpowers`

## Notes
Best installed as the Claude Code plugin (/plugin install superpowers@claude-plugins-official or obra marketplace): its SessionStart hook injects using-superpowers; as loose skills, using-superpowers is opt-in (non-core) because it forces a skill check before every reply (extra tokens). Skills reference each other as superpowers:<name>. executing-plans = inline fallback to subagent-driven-development (non-core). DEFERRED TO PRODUCTION-LEVEL curator (same repo/commit): skills/test-driven-development, skills/systematic-debugging, skills/requesting-code-review, skills/receiving-code-review (anti-performative-agreement review), skills/finishing-a-development-branch; writing-plans/executing-plans/subagent-driven-development cite them, so install them too if PRODUCTION does not. Skipped: writing-skills (alt to anthropics skill-creator), diagnosing-superpowers (plugin-internal debugging). Security: SessionStart hook only reads/injects the bootstrap skill; brainstorming optional 'visual companion' runs a local Node server bound to 127.0.0.1 with a random token, opened only after user consent; its page loads a logo from primeradiant.com carrying the Superpowers version (documented telemetry, disable with SUPERPOWERS_DISABLE_TELEMETRY=1 or DISABLE_TELEMETRY). SDD scripts only create .superpowers/sdd/ workspace files. No remote-script piping, no credential access.
