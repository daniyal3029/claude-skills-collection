# superpowers (obra)

**What it does:** Strict red-green-refactor TDD, 4-phase root-cause debugging (root-cause tracing, defense in depth, condition-based waiting, test-polluter bisect), requesting and receiving code review, and a safe end-of-branch integration flow.

| | |
|---|---|
| Source | https://github.com/obra/superpowers |
| Commit | `522986dabe61efd8bee711a6ffe30df679cf6195` (2026-12-11) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `test-driven-development`
- `systematic-debugging`
- `requesting-code-review`
- `receiving-code-review`
- `finishing-a-development-branch`

## Notes
Production-engineering subset only, handed over by AI-OPTIMIZER. The AI-OPTIMIZER pack for this repo already holds verification-before-completion, using-git-worktrees, brainstorming, writing-plans, executing-plans, subagent-driven-development, dispatching-parallel-agents, and using-superpowers, so they are not repeated here. Install both packs together: systematic-debugging links to superpowers:verification-before-completion, requesting-code-review links to superpowers:subagent-driven-development/executing-plans, and those plan and execution skills call back into TDD, debugging, and review. Not taken by either pack: writing-skills and diagnosing-superpowers. TDD's writing-good-tests.md only mentions superpowers:writing-skills in passing. Security check: find-polluter.sh is a local bisect loop over test files, no network calls. The repo's hooks/ (session-start) is NOT included.
