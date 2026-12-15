# AI-OPTIMIZER: overlap decisions

> **Note:** this file records the research decisions. The installable preset lists are in [`presets/`](presets/); if a count or name here differs, `presets/core.txt` is current. Skills renamed to avoid clashes are listed in each pack's SOURCE.md.

Scope: spend fewer tokens, manage context, think critically instead of agreeing by default, plan before coding, use subagents and parallel agents well, write skills, CLAUDE.md files and hooks.
All repos were cloned and checked on 2026-12-16. Each pack's pinned commit and license are in its SOURCE.md.

## Core preset (one winner per job)

| Job | Winner (pack / skill) | Why |
|---|---|---|
| Terse output, fewer output tokens | caveman / `caveman` | The original viral repo (JuliusBrussee). Apache-2.0. It keeps code, commands and errors exactly as written, and the repo publishes honest numbers for the savings. |
| Measure where the tokens go | claude-plugins-official / `session-report` | Official. Reads local transcripts with no hook or network. Reports token, cache, subagent and skill spend, plus the most expensive prompts. Beats `caveman-stats`, which needs the caveman plugin's hooks and only counts output tokens. |
| CLAUDE.md quality and size | claude-plugins-official / `claude-md-improver` | Official. Audits, grades (including a conciseness score) and makes targeted fixes after approval. |
| Context hygiene in a coding session | addyosmani / `context-engineering` | Practical for coding work: context levels, rules files, context packing, budgets, restartable sessions. The muratcankoylan context skills are deeper theory aimed at people building agent systems. |
| Long-running and parallel launch briefs | muratcankoylan / `long-horizon-prompting` | Nothing else covers this: success predicates, stop and return conditions, and worker output contracts for orchestrator runs. |
| Pre-code design (new idea to spec) | superpowers / `brainstorming` | Socratic refinement that produces a design doc and hands off straight to `writing-plans`. Mature, MIT. |
| Stress-testing a plan the user already has | mattpocock / `grilling` (+ `/grill-me` alias) | Short (about 30 lines). Works through the decisions as a tree, gives a recommended answer for each, and sends subagents to look up facts instead of asking the user. Pushes back instead of agreeing. Complements `brainstorming`, which starts from an idea rather than an existing plan. |
| Adversarial review of claims and decisions | addyosmani / `doubt-driven-development` | Hands each claim to a fresh-context subagent told to disprove it, with stop conditions. The strongest guard against the agent approving its own work. |
| Implementation plan | superpowers / `writing-plans` | Bite-sized tasks with exact files and checks. Feeds subagent-driven-development. |
| Running a plan with many agents | superpowers / `subagent-driven-development` | A fresh subagent per task, a spec review then a quality review, and a ledger on disk. |
| Parallel independent work | superpowers / `dispatching-parallel-agents` | Short, independent rules for when and how to fan out agents. |
| Isolation for parallel agents | superpowers / `using-git-worktrees` | Uses native worktree tools first and falls back to git worktree. |
| Honesty about completion | superpowers / `verification-before-completion` | Show evidence before claiming success, which stops "done!" claims that were never checked. |
| Session handoff and compaction | mattpocock / `handoff` | Tiny, no scripts. Points to existing artifacts instead of copying them, and redacts secrets. |
| Skill authoring | anthropics/skills / `skill-creator` | Official. Includes evals, benchmarks and description-trigger optimization. |
| Hooks and workflow automation | claude-plugins-official / `hook-development` | Official guide to every hook event, with lint, test and schema validators. |
| Optimizing the Claude Code setup | claude-plugins-official / `claude-automation-recommender` | Official. Recommends hooks, subagents, skills and MCP servers for a codebase. |

## Overlap groups

1. **Planning and specs:** superpowers `writing-plans` **wins**.
   - Left out: addyosmani `spec-driven-development` / `planning-and-task-breakdown` / `incremental-implementation`; mattpocock `to-spec` / `to-tickets` / `wayfinder` / `implement-spec`; NeoLab `sdd` / `plan-task`.
   - Why: the mattpocock tools need an issue tracker set up through `setup-matt-pocock-skills`, and the addyosmani ones repeat the superpowers flow.
2. **Ideation and interviews:** superpowers `brainstorming` (new ideas) and mattpocock `grilling` (existing plans) **win**.
   - Left out: addyosmani `idea-refine` / `interview-me`; NeoLab `brainstorm`.
3. **Critical and anti-sycophancy review:** addyosmani `doubt-driven-development` **wins**.
   - Left out: NeoLab reflexion `reflect` / `critique` (GPL-3.0, 477 to 650 lines each, and its plugin adds a Bun hook); community `anti-sycophancy` skills (dpejoh, sickn33 aggregator), which are small, little used, or come from aggregators.
   - superpowers `receiving-code-review` (no performative agreement with reviewers) is a code-review skill, so it goes to PRODUCTION-LEVEL.
4. **Running work through subagents and parallel agents:** superpowers `subagent-driven-development` + `dispatching-parallel-agents` **win**.
   - Left out: NeoLab sadd `do-in-parallel` (2,352 lines, which works against saving tokens), `do-and-judge`, `do-competitively`, `tree-of-thoughts`, `launch-sub-agent`, and its own `subagent-driven-development` (derived from superpowers); caveman `cavecrew` (needs the plugin's agents).
   - Also left out: community worktree-fleet skills such as codervisor and SpillwaveSolutions (low adoption).
5. **Inline execution:** superpowers `executing-plans` is included but **not core**. It is the fallback when subagents are unavailable or the user picks inline execution, and `writing-plans` hands off to it.
6. **Session memory and handoff:** mattpocock `handoff` **wins** in core.
   - OthmanAdi `planning-with-files` is included but **not core**. It is the alternative for long autonomous or research runs: files on disk plus hooks that re-inject the plan.
   - muratcankoylan `context-compression` and `filesystem-context` are not core (reference depth).
   - Left out: softaworks `session-handoff` (same job, with scripts); mattpocock `claude-handoff` (still in-progress); obra `episodic-memory` (the skill is useless without its MCP server and plugin, see below).
7. **Token measurement:** `session-report` **wins**. Left out: caveman `caveman-stats` (depends on hooks).
8. **Making CLAUDE.md and AGENTS.md cheaper:**
   - `claude-md-improver` **wins** for audits and fixes.
   - caveman `caveman-compress` is included but **not core**. It rewrites memory files in caveman prose, which loses some nuance, so review the output.
   - mattpocock `writing-for-agents` is included but **not core**. It is writing guidance on how much context each always-loaded line costs.
   - Left out: softaworks `agent-md-refactor` (a progressive-disclosure split, same goal).
9. **Skill authoring:** anthropics `skill-creator` **wins**.
   - Left out: superpowers `writing-skills` (TDD for skills, a good alternative); plugin-dev `skill-development`; NeoLab `create-skill` / `apply-anthropic-skill-best-practices`; the duplicate `skill-creator` copy in claude-plugins-official (identical `SKILL.md`; take the canonical anthropics/skills one).
10. **Context engineering:** addyosmani `context-engineering` **wins** for coding sessions.
    - muratcankoylan `long-horizon-prompting` is core because nothing else covers it.
    - Its `context-fundamentals`, `context-degradation`, `context-optimization`, `context-compression` and `filesystem-context` are included but **not core** (theory).
    - Left out: NeoLab `context-engineering` (GPL).
    - The rest of muratcankoylan goes to AGENTS.
11. **Terse output variants:** `caveman` is core. `ultracave` and `megacave` ship with it because `caveman` routes `/caveman ultra` and `/caveman wenyan` to them.
12. **Prompt engineering:** no official, reputable standalone skill exists. The job is covered by `skill-creator`, `writing-for-agents` and `long-horizon-prompting`. Left out: NeoLab `prompt-engineering` (GPL-3.0, 559 lines); zircote, cuba6112 and others (low adoption or from aggregators).
13. **Model and effort routing:** no reputable original source exists, only many low-adoption community skills (for example softspark, maleko91). Left out. `subagent-driven-development` already covers choosing a model per task.

## Items deferred to other categories (same clones)

- **PRODUCTION-LEVEL:**
  - superpowers: `test-driven-development`, `systematic-debugging`, `requesting-code-review`, `receiving-code-review`, `finishing-a-development-branch`. Superpowers' plan and execution skills point to these, so install them if PRODUCTION does not.
  - addyosmani: `test-driven-development`, `debugging-and-error-recovery`, `code-review-and-quality`, `code-simplification`, `ci-cd-and-automation`, `git-workflow-and-versioning`, `performance-optimization`, `deprecation-and-migration`, `documentation-and-adrs`, `observability-and-instrumentation`, `shipping-and-launch`.
  - mattpocock: `tdd`, `diagnosing-bugs`, `code-review`, `improve-codebase-architecture`, `codebase-design`, `domain-modeling`, `pr`.
  - caveman: `caveman-review`, `caveman-commit`, `safe-refactor`, `surgical-patch`, `migration`, `verify-and-stop`, `investigate-first`, `lean-build`.
- **AGENTS:**
  - muratcankoylan: `multi-agent-patterns`, `memory-systems`, `tool-design`, `hosted-agents`, `evaluation`, `advanced-evaluation`, `harness-engineering`, `project-development`, `bdi-mental-states`, `latent-briefing`, `self-improvement-loops`, `self-managed-context`, `compaction-control-profiling`.
  - claude-plugins-official: `mcp-server-dev/*`, `plugin-dev/mcp-integration`.
- **SECURITY:** muratcankoylan `instruction-surface-security`; addyosmani `security-and-hardening`; mattpocock `misc/git-guardrails-claude-code`; claude-plugins-official `claude-security/*`.
- **FRONTEND:** addyosmani `frontend-ui-engineering`, `accessibility-engineering`, `browser-testing-with-devtools`; mattpocock `engineering/prototype`; claude-plugins-official `frontend-design`.
- **BACKEND:** addyosmani `api-and-interface-design`.

## Considered and left out

| Candidate | Repo checked | Reason |
|---|---|---|
| NeoLab Context Engineering Kit (reflexion, sadd, kaizen, fpf, customaize-agent) | NeoLabHQ/context-engineering-kit @65cedb27 (2026-12-13) | GPL-3.0 (copyleft). Skills are very long: `do-in-parallel` is 2,352 lines and `do-and-judge` 1,241, which defeats token saving. The `sadd` subagent-driven-development is a derivative of superpowers. Covered by superpowers + doubt-driven-development. |
| Get Shit Done (GSD) | gsd-build/get-shit-done @bdcaab2c (2026-05-31) | Not in Agent Skills format (no `SKILL.md`). It is an npx-installed set of commands, agents and hooks. Its spec-driven approach is covered by superpowers. |
| obra episodic-memory (`remembering-conversations`) | obra/episodic-memory @a432bcbf (2026-11-22), MIT | The skill only tells the agent to call the plugin's MCP search tools. It does nothing without the plugin, its MCP server and its archive hooks. Install the plugin separately if you want memory across sessions. |
| softaworks agent-toolkit (`session-handoff`, `agent-md-refactor`, `writing-clearly-and-concisely`, `skill-judge`) | softaworks/agent-toolkit @3027f20f (2026-03-05), MIT | These overlap the chosen winners (mattpocock `handoff`, `claude-md-improver`, `skill-creator`). The repo has had no commits since March 2026. |
| addyosmani `idea-refine`, `interview-me`, `spec-driven-development`, `planning-and-task-breakdown`, `using-agent-skills` | addyosmani/agent-skills @57d90c8b | Duplicate the superpowers and mattpocock workflow skills. |
| mattpocock `to-spec`, `to-tickets`, `wayfinder`, `implement`, `implement-spec`, `triage`, `retro`, `research`, `wizard`, `wait-what`, `teach`, `to-questionnaire` | mattpocock/skills @4cf254eb | They need issue-tracker setup, overlap superpowers planning, or fall outside this scope. |
| superpowers `writing-skills`, `diagnosing-superpowers` | obra/superpowers @522986da | `writing-skills` is the alternative to `skill-creator`. `diagnosing-superpowers` only debugs the plugin itself. |
| caveman Cloud skills (`caveman-setup`, `-discover`, `-manage`, `-optimize`, `-evidence-review`, `-learn`), `caveman-explore`, `caveman-help` | JuliusBrussee/caveman @c5fea1e0 | Tied to the commercial hosted Caveman Cloud gateway, which proxies your LLM requests (a privacy and cost dependency), or redundant with the built-in Explore. |
| claude-plugins-official plugin-dev (`skill-development`, `agent-development`, `command-development`, `plugin-structure`, `plugin-settings`), hookify `writing-rules` | anthropics/claude-plugins-official @2495147d | Plugin-authoring niche that overlaps `skill-creator`. hookify needs its own runtime, and its frontmatter name (`writing-hookify-rules`) does not match its folder (`writing-rules`). |
| anthropics/claude-code `plugins/` | anthropics/claude-code @50b2f3fc (2026-12-15), sparse | The plugin skills have moved. This directory no longer contains any `SKILL.md`, and the canonical copies are in claude-plugins-official. |
| Community anti-sycophancy skills (dpejoh/skills, sickn33 "antigravity-awesome-skills", woaiyrb, pm-claude-skills) | Discovery only (not cloned) | Low adoption, or aggregator re-hosts rather than originals. `doubt-driven-development` + `grilling` do the job better. |
| Community model-routing skills (softspark ai-toolkit, maleko91, castwright, others) | Discovery only | No reputable original; scattered low-adoption skills with conflicting model IDs and prices. |
| Community parallel-worktree skills (codervisor, SpillwaveSolutions, arcthur, joyco-studio, quickcall-dev) | Discovery only | Low adoption. Covered by superpowers `using-git-worktrees` + `dispatching-parallel-agents`. |
| Caveman forks (vadbosh, yvoolab, Zai69, Shawnchee/caveman-skill, gitee and cnb mirrors) | Discovery only | Mirrors or forks; the original is JuliusBrussee/caveman. |

## Security review summary

- **Searched:** all selected skill folders, for permission-bypass or prompt-injection phrasing (`dangerously`, `bypassPermissions`, `skip-permissions`, `--no-verify`, `ignore previous`). No hits.
- **Read:**
  - Every hook and script in the selected skills.
  - The plugin hooks of superpowers (SessionStart) and caveman (Node activate/tracker scripts, no network).
  - planning-with-files `skill-hook.sh` and the scripts it calls (local files only, no network imports).
  - skill-creator eval scripts (`claude -p` subprocess, no bypass flags).
  - caveman-compress (only talks to the LLM provider you configure; documented in its SECURITY.md).
  - session-report (reads `~/.claude/projects` locally).
- **Findings to know about:**
  - The superpowers brainstorming visual companion loads its logo from primeradiant.com, which reveals the Superpowers version. This is documented telemetry you can turn off. The companion server listens only on 127.0.0.1 and needs a token.
  - caveman's root installers are `curl|bash` and `irm|iex`, but they pull from the author's own GitHub. You don't need them when copying folders.
- **Rejected for this reason:** none of the selected items.
