# SECURITY: Security skills

Defensive security only: static analysis (Semgrep, CodeQL), differential and variant review, secure-coding guardrails, OWASP review, threat modelling, supply-chain and dependency risk, secret scanning, GitHub Actions hardening, auditing skills for malicious content, fuzzing and smart-contract audits. No offensive tooling.

**13 packs, 75 skills.** Every pack comes from the original author or official organization, pinned to an exact commit. Folder name = `<what-it-does>--<project>--<owner>`; each folder has `SOURCE.md` (repo, commit, license, notes), the upstream `LICENSE`, and `skills/<name>/SKILL.md`.

## Install

Run from the root of this repo. `--project` installs into the current project's `.claude/skills/`; leave it out to install for your user (`~/.claude/skills/`).

```bash
python3 install.py --category SECURITY --preset core --project   # recommended: one best skill per job, no overlaps (17 skills)
python3 install.py --category SECURITY --preset fuzzing --project   # add-on (6 skills)
python3 install.py --category SECURITY --preset smart-contracts --project   # add-on (3 skills)
python3 install.py --category SECURITY --preset core --project --lean   # same skills, but only 3 load automatically; the rest run with /name
python3 install.py --category SECURITY --pack <pack-folder> --project   # one whole pack
python3 install.py --category SECURITY --skill <skill-name> --project   # one skill
```

Don't install the whole category. Every installed skill's description is loaded into every session, so extra skills cost tokens and can trigger on the wrong task. [OVERLAPS.md](OVERLAPS.md) explains which skill wins each job and why. Skills in **bold** below are in the core preset.

## Presets

| Preset | Skills |
|---|---|
| `auto (always-on in --lean)` | `explain-security`, `sentry-security-review`, `codeguard` |
| `core` | `explain-security`, `semgrep`, `codeql`, `differential-review`, `sharp-edges`, `variant-analysis`, `fp-check`, `supply-chain-risk-auditor`, `codeguard`, `sentry-security-review`, `gha-security-review`, `secret-serialization`, `skill-scanner`, `security-threat-model`, `security-best-practices`, `secret-scanning`, `dependabot` |
| `fuzzing` | `harness-writing`, `libfuzzer`, `atheris`, `cargo-fuzz`, `wycheproof`, `property-based-testing` |
| `smart-contracts` | `secure-workflow-guide`, `token-integration-analyzer`, `entry-point-analyzer` |

## Packs

| Pack | What it does | Skills | Source | License |
|---|---|---|---|---|
| [project-explainer--custom--this-collection](project-explainer--custom--this-collection/) | Reads the current project and explains its security side with file references, a diagram, one end-to-end flow, risks, and which skills from this collection to use next. | **`explain-security`** | Written for this collection (no upstream repo) | MIT |
| [code-audit--skills--trailofbits](code-audit--skills--trailofbits/) | Trail of Bits audit toolkit: Semgrep/CodeQL scans with SARIF processing, security diff review, footgun/secure-defaults analysis, dependency supply-chain audit,… | `agentic-actions-auditor`, **`codeql`**, `constant-time-analysis`, `cvss-scoring`, **`differential-review`**, **`fp-check`**, `property-based-testing`, `sarif-parsing`, **`semgrep`**, `semgrep-rule-creator`, **`sharp-edges`**, **`supply-chain-risk-auditor`**, **`variant-analysis`**, `vulnerability-triage-brocards` | [trailofbits/skills](https://github.com/trailofbits/skills) | CC-BY-SA-4.0 |
| [code-security-rules--skills--semgrep](code-security-rules--skills--semgrep/) | Official Semgrep skills (beta): secure-coding rules generated from Semgrep's open rules (OWASP, IaC, 15+ languages), OWASP LLM Top 10 guidance, and running Semgrep… *(downloaded from the author at install time; license does not allow re-hosting)* | `code-security`, `llm-security`, `semgrep-official` | [semgrep/skills](https://github.com/semgrep/skills) | Semgrep Rules License v1.0 |
| [dependency-security--skills--socketdev](dependency-security--skills--socketdev/) | Socket.dev supply-chain skills: vet a package before adding it (malware, alerts, CVEs, scores), dependency scans, and fix workflows (upgrade, replace, patch, remove),… | `socket-connect`, `socket-fix`, `socket-inspect`, `socket-scan`, `socket-setup` | [socketdev/skills](https://github.com/socketdev/skills) | MIT |
| [fuzzing--skills--trailofbits](fuzzing--skills--trailofbits/) | Security fuzzing and crypto test-vector skills from the Trail of Bits Testing Handbook (appsec.guide): harness design, libFuzzer, Atheris, cargo-fuzz, sanitizers,… | `address-sanitizer`, `aflpp`, `atheris`, `cargo-fuzz`, `constant-time-testing`, `coverage-analysis`, `fuzzing-dictionary`, `fuzzing-obstacles`, `harness-writing`, `libafl`, `libfuzzer`, `ossfuzz`, `ruzzy`, `wycheproof` | [trailofbits/skills](https://github.com/trailofbits/skills) | CC-BY-SA-4.0 |
| [github-security-config--awesome-copilot--github](github-security-config--awesome-copilot--github/) | GitHub platform security setup: secret scanning and push protection (custom patterns, alert triage, blocked pushes), Dependabot configuration, CodeQL code-scanning… | **`dependabot`**, `github-codeql`, `github-security-review`, **`secret-scanning`**, `threat-model-analyst` | [github/awesome-copilot](https://github.com/github/awesome-copilot) | MIT |
| [owasp-review--claude-code-owasp--agamm](owasp-review--claude-code-owasp--agamm/) | Single OWASP skill: review and secure implementation mapped to OWASP Top 10:2025, ASVS 5.0, OWASP Top 10 for LLM Applications and for Agentic Applications, with… | `owasp-security` | [agamm/claude-code-owasp](https://github.com/agamm/claude-code-owasp) | MIT |
| [secure-coding-guardrails--project-codeguard--cosai-oasis](secure-coding-guardrails--project-codeguard--cosai-oasis/) | CoSAI (OASIS) Project CodeGuard: secure-by-default rules the agent applies while writing or reviewing code (injection, authN/Z, sessions, secrets, crypto,… | **`codeguard`**, `codeguard-security-review`, `memory-safe-migration` | [cosai-oasis/project-codeguard](https://github.com/cosai-oasis/project-codeguard) | CC-BY-4.0 |
| [security-review--skills--getsentry](security-review--skills--getsentry/) | Sentry security team skills: high-confidence code security review with data-flow verification, GitHub Actions exploitation review, secret leakage via… | `django-access-review`, **`gha-security-review`**, **`secret-serialization`**, `security-model`, **`sentry-security-review`**, **`skill-scanner`** | [getsentry/skills](https://github.com/getsentry/skills) | Apache-2.0 |
| [security-scan--claude-plugins-official--anthropics](security-scan--claude-plugins-official--anthropics/) | Anthropic's Claude Security plugin: multi-agent codebase/diff scans with challenged findings, triage of other scanners' SARIF, patch generation, threat model,… *(link only: Install inside Claude Code (license: internal use with Anthropic products only, not re-hostable):)* | — | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Proprietary |
| [smart-contract-audit--skills--trailofbits](smart-contract-audit--skills--trailofbits/) | Trail of Bits smart-contract security (building-secure-contracts): secure development workflow, token integration checks, entry-point mapping, audit prep, maturity… | `algorand-vulnerability-scanner`, `audit-prep-assistant`, `cairo-vulnerability-scanner`, `code-maturity-assessor`, `cosmos-vulnerability-scanner`, `entry-point-analyzer`, `guidelines-advisor`, `secure-workflow-guide`, `solana-vulnerability-scanner`, `substrate-vulnerability-scanner`, `token-integration-analyzer`, `ton-vulnerability-scanner` | [trailofbits/skills](https://github.com/trailofbits/skills) | CC-BY-SA-4.0 |
| [snyk-remediation--studio-recipes--snyk](snyk-remediation--studio-recipes--snyk/) | Snyk Studio skills: scan-fix-validate-PR remediation (SAST+SCA), secure-at-inception scanning of new code, dependency health checks, container image and IaC… | `ai-inventory`, `container-security`, `drift-detector`, `iac-security`, `sbom-analyzer`, `secure-at-inception`, `secure-dependency-health-check`, `snyk-fix` | [snyk/studio-recipes](https://github.com/snyk/studio-recipes) | Apache-2.0 |
| [threat-model-best-practices--skills--openai](threat-model-best-practices--skills--openai/) | OpenAI curated security skills: repo-grounded AppSec threat model, framework-specific secure-defaults review for Python/JS-TS/Go web stacks (Django, Flask, FastAPI,… | **`security-best-practices`**, `security-ownership-map`, **`security-threat-model`** | [openai/skills](https://github.com/openai/skills) | Apache-2.0 |

## Start here

Install the core preset, then ask Claude to **explain this project**. The custom `explain-security` skill reads the repo and writes an overview with diagrams, citing `path:line`, and suggests which other skills in this category fit the project.
