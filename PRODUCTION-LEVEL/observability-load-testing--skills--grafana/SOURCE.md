# skills (grafana)

**What it does:** Grafana Labs' official skills for k6 load, stress, spike, and soak testing, PromQL authoring and optimization, Grafana alerting/IRM/SLOs, LogQL/Loki, and dashboards-as-code.

| | |
|---|---|
| Source | https://github.com/grafana/skills |
| Commit | `8fb72a527961f05e708f53d2a0500709e12d7970` (2026-10-27) |
| License | Apache-2.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `k6`
- `promql`
- `alerting-irm`
- `loki`
- `dashboarding`
- `k6-perf-test-website`

## Notes
Needs the k6 CLI (and optionally Grafana Cloud k6), plus a Prometheus/Grafana/Loki stack for the query skills. Folder names are generic (k6, promql, loki, dashboarding): they are unique in this category, but check for clashes across categories. alerting-irm overlaps wshobson slo-implementation on SLOs (vendor-neutral slo-implementation is core). Skipped: grafana-core/opentelemetry (ollygarden wins, and it was flagged MEDIUM risk by a third-party scanner for external downloads), grafana-lgtm/prometheus (overlaps promql), tempo/pyroscope/mimir, performance-rca (needs gcx), and grafana-cloud/* admin and cost skills. Security check: k6 examples and the k6-perf-test-website shell tools (run-all.sh, lg-monitor.sh) only run k6 locally and read local system stats.
