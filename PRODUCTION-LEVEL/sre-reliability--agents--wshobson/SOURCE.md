# agents (wshobson)

**What it does:** SRE reliability playbooks: incident runbooks (detect, triage, mitigate, recover, communicate), SLIs/SLOs with error budgets and burn-rate alerts, cross-language error handling (Result types, retries, circuit breakers, graceful degradation), and on-call handoffs.

| | |
|---|---|
| Source | https://github.com/wshobson/agents |
| Commit | `ec7a90c03fcb6a453bf79e14de611b23d04c1c53` (2026-12-14) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `incident-runbook-templates`
- `slo-implementation`
- `error-handling-patterns`
- `on-call-handoff-patterns`

## Notes
Very popular original repo by Seth Hobson. Each skill folder has its own references/. No CLIs needed. SLO examples use PromQL. Skipped: postmortem-writing (awesome-copilot incident-postmortem wins), k8s-manifest-generator, helm-chart-scaffolding, gitops-workflow (kubernetes-skill wins), github-actions-templates, deployment-pipeline-design (addyosmani wins), changelog-automation (addyosmani/github-release), python-resilience (Python-only, covered by error-handling-patterns), distributed-tracing, prometheus-configuration, grafana-dashboards (OTel/Grafana packs win). Security check: markdown only.
