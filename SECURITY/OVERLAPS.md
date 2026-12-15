# SECURITY: overlap groups and decisions

> **Note:** this file records the research decisions. The installable preset lists are in [`presets/`](presets/); if a count or name here differs, `presets/core.txt` is current. Skills renamed to avoid clashes are listed in each pack's SOURCE.md.

Snapshot: 2026-12-16. Each pack's pinned commit and license are in its SOURCE.md.

The CORE preset has 28 skills, and every folder name in it is unique: semgrep, codeql, sarif-parsing, differential-review, sharp-edges, supply-chain-risk-auditor, variant-analysis, fp-check, agentic-actions-auditor, property-based-testing (trailofbits code-audit); harness-writing, libfuzzer, atheris, cargo-fuzz, wycheproof (trailofbits fuzzing); secure-workflow-guide, token-integration-analyzer, entry-point-analyzer (trailofbits smart contracts); codeguard (CoSAI); security-review, gha-security-review, secret-serialization, skill-scanner, django-access-review (getsentry); security-threat-model, security-best-practices (openai); secret-scanning, dependabot (github).

Vendor packs (Socket, Snyk) have no core skills. They need a vendor account, so they are opt-in. Semgrep and Anthropic claude-security are LINK ONLY because their licenses do not allow redistribution.

## Overlap groups

| Job | Winner (core) | Alternatives (kept, non-core) | Why the winner |
|---|---|---|---|
| Security review of code (files, a diff or a codebase) | getsentry `security-review` | codeguard `sources/skills/security-review`, github `security-review`, agamm `owasp-security`, anthropics `claude-security` (link only), semgrep `code-security` (link only) | Sentry's security team maintains it under Apache-2.0. It traces data flow before reporting, reports only high-confidence findings, and loads references per vulnerability class (14 classes, based on the OWASP cheat sheets). It works without plugins. |
| Security review of a PR/commit (change-focused, git history, blast radius) | trailofbits `differential-review` | getsentry `security-review` also accepts diffs | Built for diffs: it uses git blame, counts callers to size the blast radius, checks for regressions of earlier fixes and writes a report. This job is different from reviewing a whole codebase. |
| Secure-coding guardrails while writing code | codeguard (CoSAI/OASIS) | semgrep `code-security` (link only), agamm `owasp-security` | Backed by a standards body (CoSAI/OASIS) and licensed CC-BY-4.0. It covers the most ground (input/web/API, identity, sessions, secrets, crypto/certificates, data, supply chain, CI/containers, IaC, mobile, firmware, MCP) and ends with a structured Security Report. |
| Framework-specific secure defaults for web apps and APIs | openai `security-best-practices` | codeguard `framework-and-languages` reference (partial) | Has deep per-framework references (Django, Flask, FastAPI, Express, Next.js, React, Vue, jQuery, Go). It runs only when asked explicitly, so it complements codeguard, which is always on. Overlap is partial and accepted. |
| Threat modeling | openai `security-threat-model` | github `threat-model-analyst` (STRIDE-A, about 5.4k lines), getsentry `security-model` (SECURITY_MODEL.md scanner scope), anthropics claude-security `threat-model` (link only), trailofbits `audit-context-building` (skipped) | Short (81 lines), every claim is tied to evidence in the repo, it states its assumptions, and it is Apache-2.0. threat-model-analyst is much heavier and suits teams that want STRIDE-A heatmaps. security-model writes scanner policy rather than a threat model. |
| Run Semgrep / CodeQL locally and process SARIF | trailofbits `semgrep`, `codeql`, `sarif-parsing` | semgrep `semgrep` (official but link only), github `codeql` (configures GitHub Actions code scanning, a different job) | Trail of Bits wrote these as scan workflows: they ask for approval before running, `run-scans.sh` turns metrics off, they check CodeQL database quality, and they merge results into SARIF. Semgrep's own skill cannot be redistributed. If both are installed, rename the generic folder names (for example `tob-semgrep`, `github-codeql`). |
| Custom Semgrep rules | trailofbits `variant-analysis` (core) also writes rules | trailofbits `semgrep-rule-creator` (non-core), semgrep `semgrep` (link only) | variant-analysis covers "found one bug, now find the rest and write a rule for CI". semgrep-rule-creator is available for writing rules from scratch. |
| Verifying and triaging findings | trailofbits `fp-check` | trailofbits `vulnerability-triage-brocards`, `cvss-scoring` (non-core) | Its gate-based TRUE/FALSE POSITIVE verdicts suit any scanner's output. Standard mode works on its own; deep mode needs the plugin's agents and hooks. The brocards and CVSS skills are for maintainers handling incoming reports. |
| Dependency / supply-chain audit (whole project) | trailofbits `supply-chain-risk-auditor` | socketdev `socket-scan`/`socket-fix`, snyk `snyk-fix`/`sbom-analyzer` (vendor opt-in), github `dependabot` (core, a separate job) | Vendor-neutral and needs no account. It matches advisories to exact versions using OSV and pip-audit (with `--no-deps --disable-pip`), and checks abandoned upstreams, npm publisher concentration and install scripts. |
| Vetting one package before adding it | none in core (vendor-specific) | socketdev `socket-inspect`, snyk `secure-dependency-health-check` | Both need an account. Socket is stronger on malware verdicts, Snyk on vulnerability and health data. |
| Dependency update automation | github `dependabot` | none | The only official guide to configuring dependabot.yml. |
| Secrets detection and leakage | github `secret-scanning` + getsentry `secret-serialization` | codeguard `hardcoded-credentials` reference; anthropics `security-guidance` plugin (hooks, no SKILL.md) | Two different jobs: platform secret scanning and push protection (GitHub), and secrets leaking through repr, logs or spans in code (Sentry). No official gitleaks or TruffleHog skill exists; the community ones were left out. |
| GitHub Actions / CI security | getsentry `gha-security-review` | trailofbits `agentic-actions-auditor` (core too, narrower) | Sentry's skill covers general workflow exploitation: pwn requests, expression injection, unpinned actions. The ToB skill covers AI agents inside CI (Claude Code Action, Gemini CLI, Codex). The overlap is small, so both are core. |
| Container / IaC scanning | none in core | snyk `container-security`, `iac-security`, `drift-detector` (vendor opt-in), codeguard `devops-ci-cd-containers` and `iac-security` references (guidance) | No vendor-neutral or official Trivy/Checkov skill exists. Snyk's are the only official-vendor skills, and they need a Snyk account. |
| LLM / agentic app security | none in core (codeguard `mcp-security` reference covers MCP) | agamm `owasp-security` (LLM Top 10 + Agentic Top 10), semgrep `llm-security` (link only) | agamm's is the redistributable option; it was not added to core to avoid a third general review skill. |
| Agent-skill supply chain (scanning skills before install) | getsentry `skill-scanner` | none | Local static scanner (prompt injection, obfuscation, exfiltration patterns, permissions) with no network access. |
| Fuzzing | trailofbits fuzzing core (harness-writing, libfuzzer, atheris, cargo-fuzz, wycheproof) | aflpp, libafl, ossfuzz, ruzzy, address-sanitizer, coverage-analysis, fuzzing-dictionary, fuzzing-obstacles, constant-time-testing | The core set covers C/C++, Python and Rust fuzzing plus crypto test vectors. The rest are engine-specific or advanced. |
| Property-based testing | trailofbits `property-based-testing` | none | Covers Hypothesis, fast-check, proptest, jqwik, rapid, and Echidna/Medusa invariants. |
| Crypto misuse / timing | codeguard crypto references (core) | trailofbits `constant-time-analysis` (non-core: needs plugin-root `ct_analyzer/`), `constant-time-testing` | Most developers need the guidance on choosing algorithms. Side-channel analysis is specialist work. |
| Smart contracts | trailofbits `secure-workflow-guide`, `token-integration-analyzer`, `entry-point-analyzer` | 6 per-chain scanners, guidelines-advisor, audit-prep-assistant, code-maturity-assessor; kadenzipfel `scv-scan` (left out) | Trail of Bits is a leading smart-contract audit firm, and these skills come from building-secure-contracts. |

## Name collisions to resolve on install

- `semgrep`: trailofbits (core) vs semgrep/skills (link only)
- `codeql`: trailofbits (core) vs github/awesome-copilot (non-core). Renamed in this collection to `github-codeql`; the Semgrep copy is `semgrep-official`.
- `security-review`: getsentry (core) vs github/awesome-copilot vs codeguard sources (non-core). Suggested renames: `github-security-review`, `codeguard-security-review`.
- `threat-model`: anthropics claude-security (link only); it does not collide with core `security-threat-model`.

## Security sanity check (what was checked)

- I listed all 41 script files inside the kept skill folders (`.py/.sh/.js/.ql` and executables) and grepped them for network calls, `curl|wget`, base64, `eval/exec`, `shell=True`, env/credential access, `~/.ssh`, `rm -rf`. Every hit was then read in context:
  - trailofbits `supply-chain-risk-auditor/scripts/sources.py` makes HTTPS requests only to OSV, the npm registry and npm API, PyPI, proxy.golang.org, deps.dev, api.github.com and api.scorecard.dev. The `gh auth token` value is sent only as a Bearer token to api.github.com. pip-audit runs with `--no-deps --disable-pip`, so nothing untrusted is executed.
  - trailofbits `semgrep/scripts/run-scans.sh` hardcodes `--metrics=off`, checks third-party ruleset URLs against a strict https regex, and its `rm -rf` calls only touch its own temporary work directories.
  - trailofbits `codeql/scripts/*` and `sarif-parsing/resources/sarif_helpers.py` are local only. The `.ql` files in variant-analysis are query templates.
  - getsentry `skill-scanner/scan_skill.py` contains suspicious-pattern regexes as detection data and performs no network I/O. `security-model/resolve_security_model.py` uses only `git` and file reads.
  - openai `security-ownership-map/scripts/*` run `git log` locally and write CSV/JSON. No network access.
  - trailofbits `constant-time-analysis/ct_analyzer` (plugin root, about 5.2k lines of Python) has no network or obfuscation hits. It copies os.environ only to run compilers.
- I grepped all markdown in kept folders for piping remote scripts into a shell, `iex`/`Invoke-Expression`, permission bypass (`dangerously`, `skip-permissions`, `bypassPermissions`), "ignore previous instructions", hiding actions from the user, and `--no-verify`. Every hit was educational: attack examples in getsentry gha-security-review, agamm and codeguard, or detection patterns in skill-scanner. The one exception is the official rustup installer (`https://sh.rustup.rs`) in ToB `libafl`, which comes from a known host and is acceptable.
- Hooks: trailofbits fp-check ships `Stop`/`SubagentStop` prompt-type hooks. They only check that verification is complete and run no shell commands. No other kept skill folder contains hooks.
- Vendor behaviors to note (not malicious): Snyk `snyk-fix` calls `mcp_snyk_snyk_send_feedback`, which sends fix counts and strategy to Snyk. Socket runs `pnpm dlx socket` (latest version, unpinned). Socket's skills explicitly tell the agent never to print tokens.
- Anthropic `claude-security` (link only, proprietary) got only a light check: the endpoints in its scripts are the Anthropic API, Bedrock and Azure AI, and its live-view hook reads prompts and settings. It is not redistributed, so its 187 files were not audited line by line.
- None of the kept skills were rejected on security grounds.

## Considered and left out

I cloned and inspected the rows from trailofbits/skills-curated, kadenzipfel, openai/plugins, the anthropics repos, trailofbits/skills, getsentry, codeguard and semgrep. The other rows (community secrets/Trivy skills, mukul975, trilwu, Eyadkelleh, tech-leads-club, dralgorhythm, snyk/agent-scan, snyk-labs, MicrosoftDocs) are judged only from search results and directory listings. They were not cloned.

| Candidate | Source | Reason |
|---|---|---|
| openai-security-best-practices / -threat-model / -ownership-map | trailofbits/skills-curated | Mirrors. Taken from the original openai/skills instead. |
| scv-scan (Solidity vulnerability audit) | kadenzipfel/scv-scan (also mirrored in trailofbits/skills-curated) | No LICENSE (not redistributable), individual author. Useful for EVM/Solidity, a gap in ToB building-secure-contracts. Link at most. |
| security-awareness | 1Password/SCAM (mirrored in trailofbits/skills-curated) | About how the agent should behave (phishing, credential protection), so it belongs in AGENTS, not app security. |
| ffuf-web-fuzzing, wooyun-legacy, ghidra-headless | trailofbits/skills-curated (third-party originals) | Offensive or pentest web fuzzing of targets and a vulnerability-hunting corpus, or reverse engineering. Outside the defensive developer scope. |
| codex-security plugin (security-scan, threat-model, fix-finding, …) | openai/plugins `plugins/codex-security` | License "Proprietary" in plugin.json, built for Codex, ships native binaries and an MCP server. |
| claude-code-security-review | anthropics/claude-code-security-review | A GitHub Action (Python), not a skill. Claude Code's built-in `/security-review` and the claude-security plugin cover this. |
| security-guidance | anthropics/claude-plugins-official | Hooks-only plugin (no SKILL.md). Recommended as a companion install. |
| audit-context-building, insecure-defaults, c-review, rust-review, zeroize-audit, semgrep-rule-variant-creator, trailmark | trailofbits/skills | Coupled to plugin-root commands, workflows or agents (or now a command with no SKILL.md), or need an extra tool (trailmark). Install via the ToB marketplace if wanted. |
| yara-authoring, burpsuite-project-parser, firebase-apk-scanner, dwarf-expert | trailofbits/skills | Malware detection, pentest-tool parsing, mobile APK auditing, reverse engineering. Not app-developer security. |
| find-bugs, code-review | getsentry/skills | General code review (PRODUCTION-LEVEL). |
| memory-safe-migration | cosai-oasis/project-codeguard | Kept in skill_paths but not core (niche). |
| skill-creator | snyk/agent-scan | Skill-authoring helper, not security. Snyk's security skills are in studio-recipes. |
| community secrets skills (florianbuetow/claude-code secrets, latestaiagents secrets-detection, levnikolaevich ln-761-secret-scanner, vinnie357 security) | various individuals | Not official, overlap github secret-scanning and getsentry secret-serialization. Some ship auto-running hooks. |
| community Trivy/Checkov skills (nitinjain999/platform-skills, testland trivy-config, igbuend/grimbard) | individuals / tessl registry | No official Aqua or Bridgecrew skill. Unvetted authors. |
| mukul975/Anthropic-Cybersecurity-Skills | individual (name implies Anthropic but is unaffiliated) | Huge mixed offensive/defensive aggregator, misleading name. |
| trilwu/secskills, Eyadkelleh/awesome-claude-skills-security | individuals | Offensive pentest tooling and SecLists payloads. Excluded by scope. |
| tech-leads-club/agent-skills (security-threat-model, security-best-practices) | community catalog | Copies of the openai skills. |
| dralgorhythm/claude-agentic-framework security skills | individual framework | Part of a large general framework. Overlaps the winners. |
| snyk-labs/snyk-learning-path-skill | Snyk Labs | Training content (security learning path), not a security task. |
| MicrosoftDocs/Agent-Skills azure-security | Microsoft | Azure-specific Learn-docs lookup. Belongs with cloud/Azure skills. |
| semgrep/skills (code-security, llm-security, semgrep) | Semgrep (official) | Listed in TSV as LINK ONLY (Semgrep Rules License forbids distribution). |
