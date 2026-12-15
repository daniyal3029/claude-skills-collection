# caveman (juliusbrussee)

**What it does:** Original viral 'caveman' terse-output mode: answer-first, no filler, code/commands/errors kept verbatim, cutting prose output tokens; plus caveman-compress to shrink memory files like CLAUDE.md.

| | |
|---|---|
| Source | https://github.com/JuliusBrussee/caveman |
| Commit | `c5fea1e0b4f1a619f1c92f0ca5faa78d746bff97` (2026-12-08) |
| License | Apache-2.0 (since v3.0.0; pre-3.0 contributor code also MIT, LICENSE-MIT kept) |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `caveman`
- `ultracave`
- `megacave`
- `caveman-compress`

## Notes
Original repo confirmed (forks: vadbosh, yvoolab, Zai69, Shawnchee/caveman-skill, gitee mirrors). Honest numbers: savings apply to prose only; repo's own docs/HONEST-NUMBERS.md and third-party tests show much smaller whole-session savings than the 65-75% headline. caveman references ultracave/megacave as /caveman ultra and /caveman wenyan aliases, so they ship together (non-core). caveman-compress (non-core) needs Python plus claude CLI or ANTHROPIC_API_KEY (or opt-in opencode/codex/openai-compat endpoint); it overwrites the target file and keeps a backup under %LOCALAPPDATA%/caveman-compress/backups - review output, compressed CLAUDE.md may lose nuance. Mode persistence, statusline, /caveman-stats and cavecrew subagents need the plugin (claude plugin marketplace add JuliusBrussee/caveman; hooks run local Node scripts, no network). Skipped: caveman-stats (hook-dependent; session-report is the winner), cavecrew (needs plugin agents/), caveman-commit, caveman-review, investigate-first, lean-build, migration, safe-refactor, surgical-patch, verify-and-stop (PRODUCTION-LEVEL), caveman-setup/discover/manage/optimize/evidence-review/learn/explore/help (tied to the commercial hosted 'Caveman Cloud' gateway that routes your LLM traffic, or redundant). Root install.sh/install.ps1 are curl|bash / irm|iex installers from the author's own GitHub raw URL - not needed when copying skill folders.
