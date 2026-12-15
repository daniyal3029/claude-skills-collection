# agent-skills (datadog-labs)

**What it does:** Datadog's official skills to drive Datadog through the pup CLI: monitors, log search, and APM traces and services, including Single-Step Instrumentation and OTel/DDOT on Kubernetes, Linux, and serverless.

| | |
|---|---|
| Source | https://github.com/datadog-labs/agent-skills |
| Commit | `cbb25272efcf36744df943f8136ac472a9f93ae9` (2026-12-11) |
| License | MIT |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `dd-pup`
- `dd-monitors`
- `dd-logs`
- `dd-apm`

## Notes
Optional vendor alternative for Datadog shops, so it has no core skills (Sentry plus OTel/Grafana are the core picks). Needs a Datadog account (DD_API_KEY/DD_APP_KEY) and the pup CLI (brew datadog-labs/pack/pup, npm @datadog/pup, or build from source). dd-apm contains nested sub-skills (enable-dsm, k8s-otel/*, k8s-ssi/*, linux-ssi/*, serverless-ssi, service-remapping), and several of those sub-skills reuse the same frontmatter names (agent-install, enable-ssi, verify-ssi, troubleshoot-ssi, onboarding-summary) under k8s-ssi and linux-ssi, so flatten them carefully. Some troubleshooting steps exec into pods or SSH to hosts, so they need user approval. The repo has about 104 skills. The other ~95 (cloud integrations, CCM, audit, RUM, LLM observability, dd-software-delivery) are skipped as niche or covered elsewhere.
