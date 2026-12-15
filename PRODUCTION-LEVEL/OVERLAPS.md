# PRODUCTION-LEVEL: overlaps, winners, and items left out

> **Note:** this file records the research decisions. The installable preset lists are in [`presets/`](presets/); if a count or name here differs, `presets/core.txt` is current. Skills renamed to avoid clashes are listed in each pack's SOURCE.md.

Researched 2026-12-16. The manifest has 14 packs, 81 kept skills, and 51 in the CORE preset (the core_skills column).
Every repo was cloned and checked. Paths, frontmatter names, licenses, and commits were checked against those clones.

## Overlap groups (one winner per job)

| Job | Winner (core) | Alternatives and why they lost |
|---|---|---|
| Test-driven development | superpowers `test-driven-development` | addyosmani `test-driven-development` and mattpocock `tdd` cover the same job. superpowers has the strictest "iron law" loop, and the superpowers plan and execution skills (AI-OPTIMIZER) call it by name. mattpocock `tdd` also depends on his `codebase-design` skill. |
| Debugging and root-cause analysis | superpowers `systematic-debugging` | addyosmani `debugging-and-error-recovery` and mattpocock `diagnosing-bugs` are both good. superpowers wins on its 4-phase method, bundled techniques (root-cause tracing, defense in depth, condition-based waiting, find-polluter.sh), and its links into the rest of superpowers. wshobson `debugging-strategies` is also covered. |
| Verification before completion | superpowers `verification-before-completion`, **held in the AI-OPTIMIZER manifest** | Not repeated here. Install the AI-OPTIMIZER superpowers pack next to this one. |
| Code review (requesting and receiving) | superpowers `requesting-code-review` + `receiving-code-review` | addyosmani `code-review-and-quality`, mattpocock `code-review`, getsentry/skills `code-review` and `find-bugs`, caveman `caveman-review`, wshobson `code-review-excellence`. Only superpowers covers both sides (getting a review and handling the feedback without blindly agreeing), and the superpowers execution flow uses both. Claude Code's built-in `/code-review` also exists. |
| End of branch, git workflow, SemVer, changelog | superpowers `finishing-a-development-branch` (decide merge, PR, keep, or discard) + addyosmani `git-workflow-and-versioning` (atomic commits, trunk-based work, SemVer, changelog) | These two don't overlap: one is the end-of-branch decision, the other is everyday habits. awesome-copilot `github-release` is kept as **non-core**: a step-by-step release PR (SemVer from the diff, Keep a Changelog) for when you want a procedure. Lost: wshobson `changelog-automation`, getsentry `commit` and `create-branch` (Sentry-specific conventions), caveman `caveman-commit` (a compressed-output style variant), awesome-copilot `git-commit`/`gitmoji`, openai `yeet`. |
| Refactoring and code quality | addyosmani `code-simplification` | getsentry `code-simplifier`, awesome-copilot `refactor`/`review-and-refactor`, Claude Code's built-in `/simplify`. mattpocock `improve-codebase-architecture` is module-level architecture work (closer to BACKEND), needs his `codebase-design` + `grilling` skills, and writes an HTML report, so it was left out. |
| CI/CD pipeline authoring and deploy strategy | addyosmani `ci-cd-and-automation` + `shipping-and-launch` | wshobson `github-actions-templates`, `deployment-pipeline-design`, `gitlab-ci-patterns`. addyosmani covers quality gates, feature flags, staged rollouts, rollback, and launch checklists in one coherent voice. |
| CI failure triage | awesome-copilot `diagnose-ci-gate` | openai `gh-fix-ci`, getsentry `iterate-pr`, Datadog `unblock-pr`/`triage-flaky-test`, PostHog `debugging-ci-failures`. diagnose-ci-gate classifies a failure from evidence (bug, flaky, environment, pipeline, or caused by this change) before anyone touches code or re-runs. |
| CI cost and speed audit | awesome-copilot `github-actions-efficiency` | The "CI Optimization" section of addyosmani ci-cd covers basics. This skill does the dedicated audit, so both are core but serve different jobs: authoring vs auditing. |
| Infrastructure as code (Terraform) | hashicorp `terraform-style-guide`, `terraform-test`, `refactor-module` (non-core: stacks, search-import, policy) | antonbabenko `terraform-skill` (Apache-2.0, about 2.5k stars) is excellent and also covers OpenTofu. It lost only because it overlaps the official HashiCorp skills. Swap it in for OpenTofu shops. |
| Containers | docker `docker-project-foundations`, `docker-build-strategies`, `docker-compose-patterns`, `docker-destructive-guardrails` | awesome-copilot `multi-stage-dockerfile` and community "docker" skills. The official Docker skills are the better source. |
| Kubernetes | LukasNiessen `kubernetes-skill` | wshobson `k8s-manifest-generator`, `helm-chart-scaffolding`, `gitops-workflow`, `k8s-security-policies`. There is no official K8s/CNCF skill. kubernetes-skill is one failure-mode workflow covering manifests, Helm, Kustomize, GitOps, and the managed-cloud platforms. |
| Observability principles | addyosmani `observability-and-instrumentation` | It complements OTel rather than duplicating it: it decides *what* to log, measure, trace, and alert on, while the OTel pack covers *how* in each SDK. |
| OpenTelemetry instrumentation | ollygarden `otel-*` (12 core) | dash0hq/agent-skills (`otel-collector`, `otel-ottl`, `otel-semantic-conventions`, `otel-instrumentation`: same topics, 4 skills), grafana `opentelemetry` (Grafana-Cloud-oriented, flagged MEDIUM by a third-party scanner), Datadog DDOT skills (vendor), Sentry `sentry-otel-exporter-setup` (kept non-core, Sentry-specific). |
| Error tracking | Sentry `sentry-instrument`, `sentry-debug-issue`, `sentry-setup-releases`, `sentry-fix-stack-traces` | openai `sentry` (a thin issue reader), Datadog error tracking (vendor alternative, no core), sentry-for-ai `skills-legacy/*` (older per-SDK skills, superseded). |
| Metrics, logs, dashboards, load testing | grafana `k6`, `promql` (non-core: alerting-irm, loki, dashboarding, k6-perf-test-website) | wshobson `prometheus-configuration`, `grafana-dashboards`, `distributed-tracing`. grafana `prometheus` overlaps `promql`. The Grafana Labs originals win. k6 is the core pick for scalability and load testing. |
| SLOs and error budgets | wshobson `slo-implementation` (vendor-neutral) | grafana `alerting-irm` (kept non-core, Grafana-specific). |
| Incident runbooks and on-call | wshobson `incident-runbook-templates` (non-core: `on-call-handoff-patterns`) | grafana `oncall-irm` (Grafana Cloud only). |
| Postmortems | awesome-copilot `incident-postmortem` | wshobson `postmortem-writing`. awesome-copilot follows the Google SRE format, uses fishbone plus 5 Whys, and explicitly forbids inventing timestamps or causes. |
| Reliability (errors, retries, degradation) | wshobson `error-handling-patterns` | wshobson `python-resilience` (Python-only, a subset of this job). |
| Backend performance and scalability | addyosmani `performance-optimization` (measure first; N+1, pagination, indexes, caching) + grafana `k6` (load tests) | FRONTEND's addyosmani web-quality skills win for Core Web Vitals and page performance. Cloudflare `web-perf` was left out for the same reason. |
| Production docs (ADRs) | addyosmani `documentation-and-adrs` | awesome-copilot `create-architectural-decision-record`, mattpocock `grill-with-docs`. |
| Deprecation and migrations | addyosmani `deprecation-and-migration` | No real competitor. |
| Deploy: Vercel | vercel-labs `deploy-to-vercel` (non-core: `vercel-optimize`) | openai `vercel-deploy` is a copy-style alternative; the vendor original wins. vercel-labs `vercel-cli-with-tokens` was **excluded for safety**: it has the agent `printenv VERCEL_TOKEN` and grep `.env`, putting secrets into the transcript. |
| Deploy: Cloudflare | cloudflare `cf-cli`, `wrangler`, `workers-best-practices` (non-core: frameworks-on-cloudflare, workers-profiling) | openai `cloudflare-deploy` and tech-leads-club `cloudflare-deploy` (third-party). |
| Deploy: Netlify | netlify `netlify-deploy`, `netlify-config` (non-core: frameworks, caching) | openai `netlify-deploy` and tech-leads-club `netlify-deploy` (third-party). |
| Vendor APM (Datadog) | datadog-labs `dd-pup`, `dd-monitors`, `dd-logs`, `dd-apm` (no core; optional for Datadog shops) | The Sentry + OTel + Grafana stack is the core. |

## Considered and left out

| Candidate | Source | Reason |
|---|---|---|
| mattpocock/skills `tdd`, `diagnosing-bugs`, `code-review` | github.com/mattpocock/skills (MIT) | Duplicate jobs, superpowers wins. tdd needs `codebase-design`, code-review needs `setup-matt-pocock-skills`. |
| mattpocock/skills `improve-codebase-architecture` | same | Architecture work (BACKEND-adjacent). Depends on `codebase-design` and `grilling` and produces an HTML report. |
| mattpocock/skills `git-guardrails-claude-code` | same | Claude Code hook configuration, which belongs to AI-OPTIMIZER/SECURITY. |
| addyosmani/agent-skills `test-driven-development`, `debugging-and-error-recovery`, `code-review-and-quality` | github.com/addyosmani/agent-skills (MIT) | Duplicate jobs, superpowers wins. |
| addyosmani/agent-skills `incremental-implementation`, `spec-driven-development`, `planning-and-task-breakdown` | same | AI workflow and planning (AI-OPTIMIZER's area). |
| addyosmani `security-and-hardening` / `api-and-interface-design` / frontend skills | same | SECURITY / BACKEND / FRONTEND. |
| JuliusBrussee/caveman `caveman-review`, `caveman-commit` (`caveman-evidence-review`) | github.com/JuliusBrussee/caveman (Apache-2.0) | Compressed-output style variants of review and commit. Their triggers ("review this PR", "commit message") would collide with the winners. evidence-review is specific to Caveman Cloud. |
| superpowers `writing-skills`, `diagnosing-superpowers` | github.com/obra/superpowers | Not production engineering, and neither manifest takes them (writing-skills fits AI-OPTIMIZER if wanted). |
| antonbabenko/terraform-skill | github.com/antonbabenko/terraform-skill (Apache-2.0) | Overlaps official HashiCorp. Best alternative for OpenTofu. |
| hashicorp provider-* skills (10) and Packer (4) | hashicorp/agent-skills | Only matter to provider authors, or niche image builds. |
| getsentry/sentry-for-ai `src/skills` | github.com/getsentry/sentry-for-ai (MIT) | The source tree needs a build to pull in `references.yml`. Use the generated getsentry/plugin-claude instead. `skills-legacy/` is superseded. |
| getsentry/skills `code-review`, `find-bugs`, `iterate-pr`, `commit`, `pr-writer`, `gha-security-review` | github.com/getsentry/skills (Apache-2.0) | Written for Sentry employees with Sentry conventions, and they duplicate winners (gha-security-review belongs to SECURITY). |
| dash0hq/agent-skills | github.com/dash0hq/agent-skills (Apache-2.0) | A subset of ollygarden's OTel coverage. |
| grafana `opentelemetry`, `prometheus`, `tempo`, `pyroscope`, `mimir`, `performance-rca`, grafana-cloud/* | github.com/grafana/skills | Duplicates, Grafana-Cloud-only, or needs the gcx CLI. The OTel skill was flagged MEDIUM risk by a third-party scanner. |
| datadog-labs other ~95 skills (incl. `dd-software-delivery`) | github.com/datadog-labs/agent-skills (MIT) | Niche cloud and billing integrations. CI triage is covered by diagnose-ci-gate. |
| openai/skills `gh-fix-ci`, `gh-address-comments`, `vercel-deploy`, `netlify-deploy`, `cloudflare-deploy`, `render-deploy`, `sentry`, `yeet` | github.com/openai/skills | Built for Codex, and each duplicates a vendor-official or chosen winner. render-deploy would only matter for Render users. |
| wshobson/agents `postmortem-writing`, k8s/helm/gitops, GitHub Actions/pipeline, `changelog-automation`, `python-resilience`, tracing/prometheus/grafana | github.com/wshobson/agents (MIT) | Each loses to a winner listed above. |
| github/awesome-copilot `github-actions-hardening` | github.com/github/awesome-copilot (MIT) | Security review of workflows belongs to SECURITY. Good candidate for them. |
| github/awesome-copilot `multi-stage-dockerfile`, `create-architectural-decision-record`, `refactor*`, `git-commit`, language test skills | same | Duplicates, or too language-specific. |
| vercel-labs `vercel-cli-with-tokens` | github.com/vercel-labs/agent-skills | **Excluded for safety**: it prints tokens and `.env` secrets into the agent context. |
| docker `docker-agent-*`, `docker-sandboxes-*` | github.com/docker/skills | AGENTS / AI sandboxing. |
| cloudflare `web-perf`, `nextjs-on-cloudflare`, `agents-sdk`, platform-feature skills | github.com/cloudflare/skills | Belong to FRONTEND / AGENTS / BACKEND. |
| netlify functions/blobs/database/identity/forms/etc. | github.com/netlify/context-and-tools | BACKEND and platform features, not deploy or ops. |
| Community k8s/helm skills (greedychipmunk, terminalskills, jeffallan, kubectl-mcp-server skills) | various | Low adoption and unofficial. One ClawHub "kubernetes" skill was flagged for pulling remote code. |

## Security review performed
- Listed every non-markdown file in each kept folder and read the scripts: superpowers `find-polluter.sh`; hashicorp `list_resources.sh`; docker `verify-build.sh`, `verify-compose.sh`, `verify-setup.sh`; ollygarden `query-otel-semantic-conventions.sh`, `scan-span-events.sh`, `inspect-resolved.sh`; grafana k6 examples, `run-all.sh`, `lg-monitor.sh`, `run-with-monitor.sh`; vercel-optimize `lib/*.mjs` and `scripts/*.mjs`.
- Grepped all kept folders for pipe-to-shell, `iex`/`Invoke-Expression`, base64-decode execution, `--dangerously-skip-permissions`, `bypassPermissions`, `--no-verify`, credential paths, `printenv`/`env |`, and remote fetches.
- Results:
  - No pipe-to-shell from unknown hosts, no obfuscation, and no permission bypass.
  - Network use: ollygarden makes read-only calls to api.github.com for open-telemetry repos; Sentry calls the official sentry.io API with the user's token; vercel-optimize uses only the vercel CLI via execFile; Cloudflare's skill-feedback flow posts a public GitHub issue only after the user approves the exact text.
  - ollygarden `evals/files/hostile-*` are deliberate prompt-injection test fixtures pointing at `example.invalid`. They are inert, but drop `evals/` when installing.
  - vercel-labs `vercel-cli-with-tokens` was rejected for exposing secrets.
  - Datadog troubleshooting sub-skills `kubectl exec` into pods and SSH to hosts, so they need user approval (noted in the manifest).
