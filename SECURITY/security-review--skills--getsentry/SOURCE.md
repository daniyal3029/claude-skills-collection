# skills (getsentry)

**What it does:** Sentry security team skills: high-confidence code security review with data-flow verification, GitHub Actions exploitation review, secret leakage via serialization/logs, agent-skill security scanning, Django IDOR/access review and SECURITY_MODEL.md scoping.

| | |
|---|---|
| Source | https://github.com/getsentry/skills |
| Commit | `c6bfe453920f579a497019f3b03e8adbf182c32d` (2026-12-11) |
| License | Apache-2.0 |
| Re-hosted in this repo | yes |
| Added to this collection | 2026-12-16 |

## Skills in this pack
- `security-review`
- `gha-security-review`
- `secret-serialization`
- `skill-scanner`
- `django-access-review`
- `security-model`

## Notes
Prereqs: git; uv+python (skill-scanner scan_skill.py needs pyyaml; security-model resolve_security_model.py stdlib+git). Scripts read local files only, no network. security-review references are based on OWASP Cheat Sheet Series (CC BY-SA 4.0) per in-file notice. security-model (adapted from openai/codex-security define-security-policy, Apache-2.0) is non-core: overlaps threat modeling; pair it with security-review when you want scanner scope policy. Skipped: find-bugs, code-review, review-loop (PRODUCTION-LEVEL), claude-settings-audit, other non-security skills.

**Renamed by this collection:** `security-review` → `sentry-security-review` (renamed to avoid a clash).
