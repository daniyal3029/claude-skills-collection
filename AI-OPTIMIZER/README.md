# AI-OPTIMIZER: AI optimizer skills

Make the AI itself work better: spend fewer tokens, manage context, plan before coding, think critically instead of agreeing by default, hand off and interrogate plans, use subagents and parallel agents well, and write good skills, CLAUDE.md files and hooks.

**9 packs, 31 skills.** Every pack comes from the original author or official organization, pinned to an exact commit. Folder name = `<what-it-does>--<project>--<owner>`; each folder has `SOURCE.md` (repo, commit, license, notes), the upstream `LICENSE`, and `skills/<name>/SKILL.md`.

## Install

Run from the root of this repo. `--project` installs into the current project's `.claude/skills/`; leave it out to install for your user (`~/.claude/skills/`).

```bash
python3 install.py --category AI-OPTIMIZER --preset core --project   # recommended: one best skill per job, no overlaps (19 skills)
python3 install.py --category AI-OPTIMIZER --preset core --project --lean   # same skills, but only 5 load automatically; the rest run with /name
python3 install.py --category AI-OPTIMIZER --pack <pack-folder> --project   # one whole pack
python3 install.py --category AI-OPTIMIZER --skill <skill-name> --project   # one skill
```

Don't install the whole category. Every installed skill's description is loaded into every session, so extra skills cost tokens and can trigger on the wrong task. [OVERLAPS.md](OVERLAPS.md) explains which skill wins each job and why. Skills in **bold** below are in the core preset.

## Presets

| Preset | Skills |
|---|---|
| `auto (always-on in --lean)` | `explain-ai-setup`, `brainstorming`, `writing-plans`, `dispatching-parallel-agents`, `verification-before-completion` |
| `core` | `explain-ai-setup`, `brainstorming`, `writing-plans`, `subagent-driven-development`, `dispatching-parallel-agents`, `verification-before-completion`, `using-git-worktrees`, `skill-creator`, `grilling`, `grill-me`, `handoff`, `caveman`, `doubt-driven-development`, `context-engineering`, `long-horizon-prompting`, `claude-md-improver`, `session-report`, `hook-development`, `claude-automation-recommender` |

## Packs

| Pack | What it does | Skills | Source | License |
|---|---|---|---|---|
| [project-explainer--custom--this-collection](project-explainer--custom--this-collection/) | Reads the current project and explains its AI-assistant setup side with file references, a diagram, one end-to-end flow, risks, and which skills from this collection… | **`explain-ai-setup`** | Written for this collection (no upstream repo) | MIT |
| [claude-code-tuning--claude-plugins-official--anthropics](claude-code-tuning--claude-plugins-official--anthropics/) | Official Claude Code optimizer skills: audit/grade and fix CLAUDE.md files, explorable HTML report of token/cache/subagent/skill spend from local transcripts, hook… | **`claude-automation-recommender`**, **`claude-md-improver`**, **`hook-development`**, **`session-report`** | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Apache-2.0 |
| [context-engineering--agent-skills-for-context-engineering--muratcankoylan](context-engineering--agent-skills-for-context-engineering--muratcankoylan/) | Context-engineering knowledge pack: pseudo-formal launch briefs for long-running and parallel agent runs, plus diagnosing context rot, compressing/handing off long… | `context-compression`, `context-degradation`, `context-fundamentals`, `context-optimization`, `filesystem-context`, **`long-horizon-prompting`** | [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) | MIT |
| [critical-review-context--agent-skills--addyosmani](critical-review-context--agent-skills--addyosmani/) | Anti-sycophancy and session hygiene: doubt-driven-development sends each non-trivial claim/decision to a fresh-context subagent biased to disprove it;… | **`context-engineering`**, **`doubt-driven-development`** | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| [grilling-handoff--skills--mattpocock](grilling-handoff--skills--mattpocock/) | Short, high-signal thinking/workflow skills: relentless design-tree interrogation of a plan with recommended answers (grilling, /grill-me), a compact session handoff… | **`grill-me`**, **`grilling`**, **`handoff`**, `writing-for-agents` | [mattpocock/skills](https://github.com/mattpocock/skills) | MIT |
| [persistent-planning--planning-with-files--othmanadi](persistent-planning--planning-with-files--othmanadi/) | Manus-style working memory on disk (task_plan.md, findings.md, progress.md) with lifecycle hooks that re-inject the active plan so long tasks survive context resets… | `planning-with-files` | [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | MIT |
| [skill-authoring--skills--anthropics](skill-authoring--skills--anthropics/) | Official Anthropic skill for creating, editing and evaluating skills, with eval runs, benchmark/variance analysis, a review viewer and description-trigger optimization. | **`skill-creator`** | [anthropics/skills](https://github.com/anthropics/skills) | Apache-2.0 |
| [token-saving--caveman--juliusbrussee](token-saving--caveman--juliusbrussee/) | Original viral 'caveman' terse-output mode: answer-first, no filler, code/commands/errors kept verbatim, cutting prose output tokens; plus caveman-compress to shrink… | **`caveman`**, `caveman-compress`, `megacave`, `ultracave` | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | Apache-2.0 |
| [workflows--superpowers--obra](workflows--superpowers--obra/) | Spec-first agent workflow: Socratic brainstorming to a design, bite-sized implementation plans, then execution by fresh subagents per task (two-stage review),… | **`brainstorming`**, **`dispatching-parallel-agents`**, `executing-plans`, **`subagent-driven-development`**, **`using-git-worktrees`**, `using-superpowers`, **`verification-before-completion`**, **`writing-plans`** | [obra/superpowers](https://github.com/obra/superpowers) | MIT |

## Start here

Install the core preset, then ask Claude to **explain this project**. The custom `explain-ai-setup` skill reads the repo and writes an overview with diagrams, citing `path:line`, and suggests which other skills in this category fit the project.
