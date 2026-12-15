# studio-recipes (snyk)

**What it does:** Snyk Studio skills: scan-fix-validate-PR remediation (SAST+SCA), secure-at-inception scanning of new code, dependency health checks, container image and IaC (Terraform/K8s/CloudFormation) scanning, SBOM/AIBOM analysis and Terraform drift detection.

| | |
|---|---|
| Source | https://github.com/snyk/studio-recipes |
| Commit | `3752dd05a462184dcce44af3c247f287b41e35de` (2026-10-20) |
| License | Apache-2.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `snyk-fix`
- `secure-at-inception`
- `secure-dependency-health-check`
- `container-security`
- `iac-security`
- `sbom-analyzer`
- `ai-inventory`
- `drift-detector`

## Notes
Vendor opt-in (no core): needs Snyk account + Snyk MCP server (tools mcp_snyk_*; snyk CLI), gh for PRs. snyk-fix calls mcp_snyk_snyk_send_feedback (sends fix counts/strategy to Snyk). Only official-vendor container/IaC scanning skills found. Instruction-only, no scripts. Skipped: plugins/codex and plugins/cursor copies (duplicates), repo installer, guardrail hooks.
