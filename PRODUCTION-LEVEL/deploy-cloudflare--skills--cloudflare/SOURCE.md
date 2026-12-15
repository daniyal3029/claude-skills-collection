# skills (cloudflare)

**What it does:** Cloudflare's official skills to deploy and operate Workers with the new cf CLI or legacy Wrangler (dry-runs, versions, rollback, secrets), production Workers best practices, framework deploys, and CPU/memory profiling of deployed Workers.

| | |
|---|---|
| Source | https://github.com/cloudflare/skills |
| Commit | `8ebf273daf72906e3f9b2cef5ec3c3e3e3fe7d96` (2026-12-15) |
| License | Apache-2.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `cf-cli`
- `wrangler`
- `workers-best-practices`
- `frameworks-on-cloudflare`
- `workers-profiling`

## Notes
Needs a Cloudflare account plus the cf CLI or wrangler. cf-cli and wrangler don't trigger together: wrangler only fires when a wrangler.toml/json/jsonc exists and there is no cloudflare.config.ts. Each skill has references/skill-feedback.md, which can draft a PUBLIC GitHub issue on cloudflare/skills, but only after the user approves the exact text. Skipped: web-perf (FRONTEND overlap), nextjs-on-cloudflare (framework-specific), agents-sdk/sandbox-* (AGENTS), durable-objects/email/k2/basin/flagship/turnstile/cloudflare-one (BACKEND/SECURITY/platform features). Security check: markdown only.
