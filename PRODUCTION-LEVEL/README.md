# PRODUCTION-LEVEL: Production level skills

Shipping and running software at production quality: TDD, systematic debugging, code review, CI/CD, release and versioning, documentation and ADRs, performance, error handling, infrastructure as code (Terraform, Docker, Kubernetes), observability (OpenTelemetry, Sentry, Grafana, Datadog), SRE and incident response, and deploying to Vercel, Cloudflare and Netlify.

**15 packs, 82 skills.** Every pack comes from the original author or official organization, pinned to an exact commit. Folder name = `<what-it-does>--<project>--<owner>`; each folder has `SOURCE.md` (repo, commit, license, notes), the upstream `LICENSE`, and `skills/<name>/SKILL.md`.

## Install

Run from the root of this repo. `--project` installs into the current project's `.claude/skills/`; leave it out to install for your user (`~/.claude/skills/`).

```bash
python3 install.py --category PRODUCTION-LEVEL --preset core --project   # recommended: one best skill per job, no overlaps (14 skills)
python3 install.py --category PRODUCTION-LEVEL --preset infra --project   # add-on (14 skills)
python3 install.py --category PRODUCTION-LEVEL --preset observability --project   # add-on (18 skills)
python3 install.py --category PRODUCTION-LEVEL --preset core --project --lean   # same skills, but only 3 load automatically; the rest run with /name
python3 install.py --category PRODUCTION-LEVEL --pack <pack-folder> --project   # one whole pack
python3 install.py --category PRODUCTION-LEVEL --skill <skill-name> --project   # one skill
```

Don't install the whole category. Every installed skill's description is loaded into every session, so extra skills cost tokens and can trigger on the wrong task. [OVERLAPS.md](OVERLAPS.md) explains which skill wins each job and why. Skills in **bold** below are in the core preset.

## Presets

| Preset | Skills |
|---|---|
| `auto (always-on in --lean)` | `explain-production-readiness`, `systematic-debugging`, `test-driven-development` |
| `core` | `explain-production-readiness`, `test-driven-development`, `systematic-debugging`, `requesting-code-review`, `receiving-code-review`, `finishing-a-development-branch`, `ci-cd-and-automation`, `shipping-and-launch`, `git-workflow-and-versioning`, `code-simplification`, `documentation-and-adrs`, `observability-and-instrumentation`, `performance-optimization`, `error-handling-patterns` |
| `infra` | `docker-project-foundations`, `docker-build-strategies`, `docker-compose-patterns`, `docker-destructive-guardrails`, `kubernetes-skill`, `terraform-style-guide`, `terraform-test`, `refactor-module`, `diagnose-ci-gate`, `github-actions-efficiency`, `incident-postmortem`, `incident-runbook-templates`, `slo-implementation`, `deprecation-and-migration` |
| `observability` | `otel-collector`, `otel-semantic-conventions`, `otel-ottl`, `otel-declarative-config`, `otel-sdk-versions`, `otel-upgrade`, `otel-js`, `otel-python`, `otel-go`, `otel-java`, `otel-dotnet`, `otel-ruby`, `sentry-instrument`, `sentry-debug-issue`, `sentry-setup-releases`, `sentry-fix-stack-traces`, `k6`, `promql` |

## Packs

| Pack | What it does | Skills | Source | License |
|---|---|---|---|---|
| [project-explainer--custom--this-collection](project-explainer--custom--this-collection/) | Reads the current project and explains its production readiness side with file references, a diagram, one end-to-end flow, risks, and which skills from this… | **`explain-production-readiness`** | Written for this collection (no upstream repo) | MIT |
| [ci-release-incident--awesome-copilot--github](ci-release-incident--awesome-copilot--github/) | GitHub-hosted skills that triage a red CI check from evidence (bug, flaky, environment, or pipeline), audit GitHub Actions for wasted minutes and cost, write… | `diagnose-ci-gate`, `github-actions-efficiency`, `github-release`, `incident-postmortem` | [github/awesome-copilot](https://github.com/github/awesome-copilot) | MIT |
| [datadog-observability--agent-skills--datadog-labs](datadog-observability--agent-skills--datadog-labs/) | Datadog's official skills to drive Datadog through the pup CLI: monitors, log search, and APM traces and services, including Single-Step Instrumentation and OTel/DDOT… | `dd-apm`, `dd-logs`, `dd-monitors`, `dd-pup` | [datadog-labs/agent-skills](https://github.com/datadog-labs/agent-skills) | MIT |
| [deploy-cloudflare--skills--cloudflare](deploy-cloudflare--skills--cloudflare/) | Cloudflare's official skills to deploy and operate Workers with the new cf CLI or legacy Wrangler (dry-runs, versions, rollback, secrets), production Workers best… | `cf-cli`, `frameworks-on-cloudflare`, `workers-best-practices`, `workers-profiling`, `wrangler` | [cloudflare/skills](https://github.com/cloudflare/skills) | Apache-2.0 |
| [deploy-netlify--context-and-tools--netlify](deploy-netlify--context-and-tools--netlify/) | Netlify's official skills for CLI auth, site linking, Git, manual, and CI deploys and deploy troubleshooting, netlify.toml builds, redirects, headers, and deploy… | `netlify-caching`, `netlify-config`, `netlify-deploy`, `netlify-frameworks` | [netlify/context-and-tools](https://github.com/netlify/context-and-tools) | MIT |
| [deploy-vercel--agent-skills--vercel-labs](deploy-vercel--agent-skills--vercel-labs/) | Vercel's official skills to deploy apps to Vercel (preview by default, production only on request) and to run a data-backed cost and performance optimization of… | `deploy-to-vercel`, `vercel-optimize` | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | MIT |
| [docker-containers--skills--docker](docker-containers--skills--docker/) | Docker's official skills to containerize a project, write optimized and hardened multi-stage Dockerfiles, build robust Compose stacks, and confirm before destructive… | `docker-build-strategies`, `docker-compose-patterns`, `docker-destructive-guardrails`, `docker-docs`, `docker-project-foundations` | [docker/skills](https://github.com/docker/skills) | Apache-2.0 |
| [engineering-discipline--superpowers--obra](engineering-discipline--superpowers--obra/) | Strict red-green-refactor TDD, 4-phase root-cause debugging (root-cause tracing, defense in depth, condition-based waiting, test-polluter bisect), requesting and… | **`finishing-a-development-branch`**, **`receiving-code-review`**, **`requesting-code-review`**, **`systematic-debugging`**, **`test-driven-development`** | [obra/superpowers](https://github.com/obra/superpowers) | MIT |
| [error-tracking--plugin-claude--getsentry](error-tracking--plugin-claude--getsentry/) | Sentry's official skills: instrument any platform (errors, tracing, logs, metrics, profiling, crons), debug and fix production issues end to end, wire up releases and… | `sentry-create-alert`, `sentry-debug-issue`, `sentry-fix-stack-traces`, `sentry-get-started`, `sentry-instrument`, `sentry-otel-exporter-setup`, `sentry-setup-releases` | [getsentry/plugin-claude](https://github.com/getsentry/plugin-claude) | MIT |
| [kubernetes--kubernetes-skill--lukasniessen](kubernetes--kubernetes-skill--lukasniessen/) | Failure-mode workflow ('KubeShark') for writing and reviewing Kubernetes manifests, Helm, Kustomize, and GitOps: security contexts, requests/limits/PDBs, network… | `kubernetes-skill` | [LukasNiessen/kubernetes-skill](https://github.com/LukasNiessen/kubernetes-skill) | MIT |
| [observability-load-testing--skills--grafana](observability-load-testing--skills--grafana/) | Grafana Labs' official skills for k6 load, stress, spike, and soak testing, PromQL authoring and optimization, Grafana alerting/IRM/SLOs, LogQL/Loki, and… | `alerting-irm`, `dashboarding`, `k6`, `k6-perf-test-website`, `loki`, `promql` | [grafana/skills](https://github.com/grafana/skills) | Apache-2.0 |
| [opentelemetry--opentelemetry-agent-skills--ollygarden](opentelemetry--opentelemetry-agent-skills--ollygarden/) | Vendor-neutral OpenTelemetry skills: Collector config and OTTL, semantic conventions, version-pinned SDK setup for JS/Python/Go/Java/.NET/Ruby, declarative config,… *(downloaded from the author at install time; license does not allow re-hosting)* | `otel-browser`, `otel-cicd`, `otel-collector`, `otel-collector-builder`, `otel-declarative-config`, `otel-dotnet`, `otel-go`, `otel-java`, `otel-js`, `otel-ottl`, `otel-profiles`, `otel-python`, `otel-ruby`, `otel-sdk-versions`, `otel-semantic-conventions`, `otel-span-events-to-logs-migration`, `otel-telemetry-emissions`, `otel-telemetrygen`, `otel-upgrade`, `otel-weaver` | [ollygarden/opentelemetry-agent-skills](https://github.com/ollygarden/opentelemetry-agent-skills) | Apache-2.0 |
| [production-engineering--agent-skills--addyosmani](production-engineering--agent-skills--addyosmani/) | Vendor-neutral production playbooks: CI/CD quality gates (GitHub Actions), launch checklists, staged rollouts and rollback, git and SemVer workflow,… | **`ci-cd-and-automation`**, **`code-simplification`**, `deprecation-and-migration`, **`documentation-and-adrs`**, **`git-workflow-and-versioning`**, **`observability-and-instrumentation`**, **`performance-optimization`**, **`shipping-and-launch`** | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT |
| [sre-reliability--agents--wshobson](sre-reliability--agents--wshobson/) | SRE reliability playbooks: incident runbooks (detect, triage, mitigate, recover, communicate), SLIs/SLOs with error budgets and burn-rate alerts, cross-language error… | **`error-handling-patterns`**, `incident-runbook-templates`, `on-call-handoff-patterns`, `slo-implementation` | [wshobson/agents](https://github.com/wshobson/agents) | MIT |
| [terraform-iac--agent-skills--hashicorp](terraform-iac--agent-skills--hashicorp/) | HashiCorp's official Terraform skills: style conventions, .tftest.hcl testing, turning monoliths into modules, plus Stacks, Search/bulk import, and Terraform Policy. | `refactor-module`, `terraform-policy`, `terraform-search-import`, `terraform-stacks`, `terraform-style-guide`, `terraform-test` | [hashicorp/agent-skills](https://github.com/hashicorp/agent-skills) | MPL-2.0 |

## Start here

Install the core preset, then ask Claude to **explain this project**. The custom `explain-production-readiness` skill reads the repo and writes an overview with diagrams, citing `path:line`, and suggests which other skills in this category fit the project.
