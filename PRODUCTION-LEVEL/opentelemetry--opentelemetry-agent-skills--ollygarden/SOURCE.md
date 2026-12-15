# opentelemetry-agent-skills (ollygarden)

**What it does:** Vendor-neutral OpenTelemetry skills: Collector config and OTTL, semantic conventions, version-pinned SDK setup for JS/Python/Go/Java/.NET/Ruby, declarative config, upgrades, and extras for CI/CD tracing, profiles, Weaver, and telemetrygen.

| | |
|---|---|
| Source | https://github.com/ollygarden/opentelemetry-agent-skills |
| Commit | `1f55c175397753d1c65139914a10e8219de2526c` (2026-12-15) |
| License | Apache-2.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `otel-collector`
- `otel-semantic-conventions`
- `otel-ottl`
- `otel-declarative-config`
- `otel-sdk-versions`
- `otel-upgrade`
- `otel-js`
- `otel-python`
- `otel-go`
- `otel-java`
- `otel-dotnet`
- `otel-ruby`
- `otel-cicd`
- `otel-collector-builder`
- `otel-profiles`
- `otel-span-events-to-logs-migration`
- `otel-telemetry-emissions`
- `otel-telemetrygen`
- `otel-weaver`
- `otel-browser`

## Notes
The OpenTelemetry project has no official skills repo. OllyGarden is an OTel-focused company and its skills point at upstream sources of truth. Some scripts call api.github.com (open-telemetry/* repos, read-only) and need curl, jq, and git. Several skills ship evals/files/hostile-* fixtures: deliberate prompt-injection TEST FIXTURES using example.invalid, inert, but leave evals/ out when installing. tools/otel-telemetry-emission-scan is a maintainer tool, not included. otel-browser (RUM) is non-core: FRONTEND has no OTel skill, but it is browser-side. Language skills only fire for their own language.

**Downloaded at install time:** `otel-telemetry-emissions` (804 reference files, 6.3 MB, paths too long for Windows checkouts) is not stored in this repo. `install.py` fetches it from the source at the commit above (Apache-2.0) and leaves out its `evals/` folder.
