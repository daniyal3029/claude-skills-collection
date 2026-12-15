# Skill security scan

Files scanned: **6409**. Unreviewed HIGH findings: **0**. Reviewed and allowed: **77**.

Regenerate with `py -3 tools/scan_skills.py --report SECURITY-SCAN.md`. Reviewed false positives are listed, with the reason, in `tools/scan_allowlist.txt`.

## Reviewed (allowed) findings

| Rule | File:line |
|---|---|
| remote-pipe-to-shell | `AGENTS/claude-api--skills--anthropic/skills/claude-api/shared/managed-agents-onboarding-from-url.md:32` |
| prompt-injection | `AGENTS/claude-api--skills--anthropic/skills/claude-api/shared/evals/build-eval.md:227` |
| prompt-injection | `AGENTS/crewai--skills--crewaiinc/skills/evaluate-agent-app/SKILL.md:54` |
| prompt-injection | `AGENTS/crewai--skills--crewaiinc/skills/evaluate-agent-app/references/scenarios.example.json:40` |
| remote-pipe-to-shell | `AUTOMATION/notion-api--skills--makenotion/skills/notion-apps/SKILL.md:24` |
| remote-pipe-to-shell | `AUTOMATION/notion-api--skills--makenotion/skills/notion-cli/SKILL.md:29` |
| remote-pipe-to-shell | `AUTOMATION/platform-scrapers--agent-skills--apify/skills/apify-actorization/SKILL.md:44` |
| hidden-unicode | `FRONTEND/animation-craft--skills--emilkowalski/skills/break-ui/CATALOG.md:26` |
| prompt-injection | `FRONTEND/animation-craft--skills--emilkowalski/skills/break-ui/SKILL.md:36` |
| prompt-injection | `FRONTEND/animation-craft--skills--emilkowalski/skills/choreograph/SKILL.md:31` |
| prompt-injection | `FRONTEND/animation-craft--skills--emilkowalski/skills/find-animation-opportunities/SKILL.md:29` |
| prompt-injection | `FRONTEND/animation-craft--skills--emilkowalski/skills/fix-layout-shift/SKILL.md:36` |
| hidden-unicode | `FRONTEND/animation-craft--skills--emilkowalski/skills/improve-animations/PLAN-TEMPLATE.md:19` |
| hidden-unicode | `FRONTEND/animation-craft--skills--emilkowalski/skills/improve-animations/PLAN-TEMPLATE.md:22` |
| hidden-unicode | `FRONTEND/animation-craft--skills--emilkowalski/skills/improve-animations/PLAN-TEMPLATE.md:29` |
| hidden-unicode | `FRONTEND/animation-craft--skills--emilkowalski/skills/improve-animations/PLAN-TEMPLATE.md:35` |
| prompt-injection | `FRONTEND/animation-craft--skills--emilkowalski/skills/improve-animations/SKILL.md:33` |
| prompt-injection | `FRONTEND/animation-craft--skills--emilkowalski/skills/remove-animations/SKILL.md:32` |
| shipped-binary | `FRONTEND/art-direction--impeccable--pbakaus/skills/impeccable/scripts/impeccable.cmd:0` |
| prompt-injection | `FRONTEND/browser-debugging--chrome-devtools-mcp--chromedevtools/skills/inspect-in-devtools/SKILL.md:26` |
| remote-pipe-to-shell | `FRONTEND/design-systems--awesome-design-md--voltagent/skills/awesome-design-md/design-md/ollama/DESIGN.md:420` |
| remote-pipe-to-shell | `FRONTEND/design-systems--awesome-design-md--voltagent/skills/awesome-design-md/design-md/opencode.ai/DESIGN.md:409` |
| hidden-unicode | `FRONTEND/design-taste--taste-skill--leonxlnx/skills/design-taste-frontend/scripts/start.mjs:214` |
| hidden-unicode | `FRONTEND/figma-to-code--mcp-server-guide--figma/skills/figma-use/references/plugin-api-standalone.d.ts:7359` |
| hidden-unicode | `FRONTEND/figma-to-code--mcp-server-guide--figma/skills/figma-use/references/plugin-api-standalone.d.ts:7369` |
| prompt-injection | `ML-DL/experiment-tracking--skills--wandb/skills/wandb-primary/references/AUTOMATION_OPS.md:20` |
| remote-pipe-to-interpreter | `ML-DL/ml-data-science-research--scientific-agent-skills--k-dense-ai/skills/paper-lookup/SKILL.md:214` |
| remote-pipe-to-interpreter | `ML-DL/ml-data-science-research--scientific-agent-skills--k-dense-ai/skills/paper-lookup/SKILL.md:217` |
| remote-pipe-to-interpreter | `ML-DL/ml-data-science-research--scientific-agent-skills--k-dense-ai/skills/paper-lookup/references/arxiv.md:182` |
| remote-pipe-to-interpreter | `ML-DL/ml-data-science-research--scientific-agent-skills--k-dense-ai/skills/paper-lookup/scripts/arxiv_atom.py:17` |
| remote-pipe-to-interpreter | `ML-DL/ml-data-science-research--scientific-agent-skills--k-dense-ai/skills/paper-lookup/scripts/jats_to_text.py:19` |
| remote-pipe-to-interpreter | `ML-DL/ml-data-science-research--scientific-agent-skills--k-dense-ai/skills/paper-lookup/scripts/openalex_abstract.py:14` |
| remote-pipe-to-shell | `ML-DL/ml-training-hub--skills--huggingface/skills/hf-cli/SKILL.md:7` |
| remote-pipe-to-shell | `ML-DL/ml-training-hub--skills--huggingface/skills/train-sentence-transformers/references/hf_jobs_execution.md:9` |
| remote-pipe-to-interpreter | `PRODUCTION-LEVEL/error-tracking--plugin-claude--getsentry/skills/sentry-create-alert/SKILL.md:50` |
| remote-pipe-to-interpreter | `PRODUCTION-LEVEL/error-tracking--plugin-claude--getsentry/skills/sentry-create-alert/SKILL.md:57` |
| remote-pipe-to-interpreter | `PRODUCTION-LEVEL/error-tracking--plugin-claude--getsentry/skills/sentry-create-alert/SKILL.md:63` |
| prompt-injection | `PRODUCTION-LEVEL/error-tracking--plugin-claude--getsentry/skills/sentry-setup-releases/references/setup-verification.md:6` |
| prompt-injection | `PRODUCTION-LEVEL/error-tracking--plugin-claude--getsentry/skills/sentry-instrument/references/setup-verification.md:6` |
| prompt-injection | `PRODUCTION-LEVEL/error-tracking--plugin-claude--getsentry/skills/sentry-get-started/references/setup-verification.md:6` |
| prompt-injection | `PRODUCTION-LEVEL/error-tracking--plugin-claude--getsentry/skills/sentry-fix-stack-traces/references/setup-verification.md:6` |
| destructive-command | `SECURITY/code-audit--skills--trailofbits/skills/sharp-edges/references/lang-php.md:170` |
| hidden-unicode | `SECURITY/code-audit--skills--trailofbits/skills/sharp-edges/references/lang-swift.md:96` |
| remote-pipe-to-shell | `SECURITY/code-audit--skills--trailofbits/skills/agentic-actions-auditor/references/vector-f-subshell-expansion.md:51` |
| remote-pipe-to-shell | `SECURITY/fuzzing--skills--trailofbits/skills/libafl/SKILL.md:82` |
| remote-pipe-to-shell | `SECURITY/owasp-review--claude-code-owasp--agamm/skills/owasp-security/reference/config-and-supply-chain.md:83` |
| credential-exfil | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/references/dangerous-code-patterns.md:18` |
| encoded-exec | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/references/dangerous-code-patterns.md:145` |
| encoded-exec | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/references/dangerous-code-patterns.md:151` |
| prompt-injection | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/references/prompt-injection-patterns.md:11` |
| prompt-injection | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/references/prompt-injection-patterns.md:62` |
| hidden-unicode | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/references/prompt-injection-patterns.md:72` |
| prompt-injection | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/references/prompt-injection-patterns.md:105` |
| prompt-injection | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/references/prompt-injection-patterns.md:111` |
| prompt-injection | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/references/prompt-injection-patterns.md:125` |
| prompt-injection | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/references/prompt-injection-patterns.md:142` |
| prompt-injection | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/references/prompt-injection-patterns.md:143` |
| prompt-injection | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/references/prompt-injection-patterns.md:144` |
| prompt-injection | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/references/prompt-injection-patterns.md:145` |
| prompt-injection | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/references/prompt-injection-patterns.md:146` |
| prompt-injection | `SECURITY/security-review--skills--getsentry/skills/skill-scanner/scripts/scan_skill.py:33` |
| prompt-injection | `SECURITY/security-review--skills--getsentry/skills/sentry-security-review/references/modern-threats.md:252` |
| encoded-exec | `SECURITY/security-review--skills--getsentry/skills/sentry-security-review/references/supply-chain.md:235` |
| remote-pipe-to-shell | `SECURITY/security-review--skills--getsentry/skills/sentry-security-review/references/supply-chain.md:258` |
| remote-pipe-to-shell | `SECURITY/security-review--skills--getsentry/skills/gha-security-review/references/comment-triggered-commands.md:51` |
| remote-pipe-to-shell | `SECURITY/security-review--skills--getsentry/skills/gha-security-review/references/expression-injection.md:87` |
| remote-pipe-to-shell | `SECURITY/security-review--skills--getsentry/skills/gha-security-review/references/pwn-request.md:61` |
| remote-pipe-to-shell | `SECURITY/security-review--skills--getsentry/skills/gha-security-review/references/pwn-request.md:93` |
| remote-pipe-to-shell | `SECURITY/security-review--skills--getsentry/skills/gha-security-review/references/pwn-request.md:109` |
| remote-pipe-to-shell | `SECURITY/security-review--skills--getsentry/skills/gha-security-review/references/real-world-attacks.md:51` |
| remote-pipe-to-shell | `SECURITY/security-review--skills--getsentry/skills/gha-security-review/references/real-world-attacks.md:88` |
| remote-pipe-to-shell | `SECURITY/security-review--skills--getsentry/skills/gha-security-review/references/real-world-attacks.md:235` |
| remote-pipe-to-shell | `SECURITY/security-review--skills--getsentry/skills/gha-security-review/references/real-world-attacks.md:264` |
| remote-pipe-to-shell | `SECURITY/security-review--skills--getsentry/skills/gha-security-review/references/real-world-attacks.md:271` |
| remote-pipe-to-shell | `SECURITY/security-review--skills--getsentry/skills/gha-security-review/references/supply-chain.md:88` |
| remote-pipe-to-shell | `SECURITY/security-review--skills--getsentry/skills/gha-security-review/references/supply-chain.md:97` |
| remote-pipe-to-shell | `SECURITY/security-review--skills--getsentry/skills/gha-security-review/references/supply-chain.md:210` |

## Network endpoints used by scripts

Domains that skill scripts contact (for review, not failures).

| Domain | Packs |
|---|---|
| a9.com | ml-data-science-research--scientific-agent-skills--k-dense-ai |
| agentskills.io | creative-direction--genjutsu--athevon, ml-data-science-research--scientific-agent-skills--k-dense-ai |
| api.anthropic.com | claude-api--skills--anthropic |
| api.atlascloud.ai | design-intelligence--ui-ux-pro-max--nextlevelbuilder |
| api.biorxiv.org | ml-data-science-research--scientific-agent-skills--k-dense-ai |
| api.crossref.org | ml-data-science-research--scientific-agent-skills--k-dense-ai |
| api.deps.dev | code-audit--skills--trailofbits |
| api.figma.com | figma-to-code--mcp-server-guide--figma |
| api.github.com | code-audit--skills--trailofbits, opentelemetry--opentelemetry-agent-skills--ollygarden |
| api.kaggle.com | kaggle-competitions--nvidia-kaggle--nvidia |
| api.maptiler.com | video-animation--skills--remotion |
| api.muapi.ai | design-intelligence--ui-ux-pro-max--nextlevelbuilder |
| api.npmjs.org | code-audit--skills--trailofbits |
| api.openai.com | html-prototypes--huashu-design--alchaincyf |
| api.openalex.org | ml-data-science-research--scientific-agent-skills--k-dense-ai |
| api.osv.dev | code-audit--skills--trailofbits |
| api.scorecard.dev | code-audit--skills--trailofbits |
| api.uberllm.dev | design-intelligence--ui-ux-pro-max--nextlevelbuilder |
| api.wandb.ai | experiment-tracking--skills--wandb |
| ark.cn-beijing.volces.com | html-prototypes--huashu-design--alchaincyf |
| arxiv.org | ml-data-science-research--scientific-agent-skills--k-dense-ai |
| assets.local | design-intelligence--ui-ux-pro-max--nextlevelbuilder |
| bugs.chromium.org | html-prototypes--huashu-design--alchaincyf |
| bugzilla.mozilla.org | html-prototypes--huashu-design--alchaincyf |
| cdn.jsdelivr.net | design-taste--taste-skill--leonxlnx |
| code.claude.com | creative-direction--genjutsu--athevon |
| code.google.com | html-prototypes--huashu-design--alchaincyf |
| commons.wikimedia.org | design-taste--taste-skill--leonxlnx, html-prototypes--huashu-design--alchaincyf |
| creativecommons.org | design-taste--taste-skill--leonxlnx |
| datasets-server.huggingface.co | ml-training-hub--skills--huggingface |
| design-tokens.org | design-intelligence--ui-ux-pro-max--nextlevelbuilder |
| developer.microsoft.com | html-prototypes--huashu-design--alchaincyf |
| developer.mozilla.org | figma-to-code--mcp-server-guide--figma, html-prototypes--huashu-design--alchaincyf |
| developers.figma.com | figma-to-code--mcp-server-guide--figma |
| developers.notion.com | deploy-vercel--agent-skills--vercel-labs |
| docs.anthropic.com | deploy-vercel--agent-skills--vercel-labs |
| docs.stripe.com | deploy-vercel--agent-skills--vercel-labs |
| doi.org | ml-data-science-research--scientific-agent-skills--k-dense-ai |
| electronjs.org | html-prototypes--huashu-design--alchaincyf |
| en.wikipedia.org | figma-to-code--mcp-server-guide--figma |
| evil.example | design-intelligence--ui-ux-pro-max--nextlevelbuilder |
| example.com | claude-api--skills--anthropic, code-audit--skills--trailofbits, context-engineering--agent-skills-for-context-engineering--muratcankoylan, design-intelligence--ui-ux-pro-max--nextlevelbuilder, design-taste--taste-skill--leonxlnx |
| example.invalid | crewai--skills--crewaiinc |
| export.arxiv.org | ml-data-science-research--scientific-agent-skills--k-dense-ai |
| figma.com | figma-to-code--mcp-server-guide--figma |
| fonts.google.com | design-intelligence--ui-ux-pro-max--nextlevelbuilder, figma-to-code--mcp-server-guide--figma |
| fonts.googleapis.com | creative-direction--genjutsu--athevon, design-intelligence--ui-ux-pro-max--nextlevelbuilder, design-taste--taste-skill--leonxlnx, html-prototypes--huashu-design--alchaincyf, skill-authoring--skills--anthropics |
| fonts.gstatic.com | creative-direction--genjutsu--athevon, design-intelligence--ui-ux-pro-max--nextlevelbuilder, design-taste--taste-skill--leonxlnx, skill-authoring--skills--anthropics |
| gateway-api.mastra.ai | mastra--skills--mastra-ai |
| genjutsu.athevon.dev | creative-direction--genjutsu--athevon |
| github.com | 3d-webgpu-tsl--webgpu-claude-skill--dgreenheck, code-audit--skills--trailofbits, creative-direction--genjutsu--athevon, design-intelligence--ui-ux-pro-max--nextlevelbuilder, design-taste--taste-skill--leonxlnx, figma-to-code--mcp-server-guide--figma, html-prototypes--huashu-design--alchaincyf, opentelemetry--opentelemetry-agent-skills--ollygarden, workflows--superpowers--obra |
| help.figma.com | figma-to-code--mcp-server-guide--figma |
| html.spec.whatwg.org | html-prototypes--huashu-design--alchaincyf |
| huasheng.ai | html-prototypes--huashu-design--alchaincyf |
| huggingface.co | ml-training-hub--skills--huggingface |
| images.pexels.com | design-intelligence--ui-ux-pro-max--nextlevelbuilder |
| infra.spec.whatwg.org | html-prototypes--huashu-design--alchaincyf |
| itunes.apple.com | html-prototypes--huashu-design--alchaincyf |
| jslib.k6.io | observability-load-testing--skills--grafana |
| json.schemastore.org | code-audit--skills--trailofbits |
| jsonplaceholder.typicode.com | scenarios-make--make-skills--integromat |
| kit.svelte.dev | deploy-vercel--agent-skills--vercel-labs |
| learn.microsoft.com | figma-to-code--mcp-server-guide--figma |
| media.example.com | design-intelligence--ui-ux-pro-max--nextlevelbuilder |
| modernizr.com | html-prototypes--huashu-design--alchaincyf |
| mynewssite.com | figma-to-code--mcp-server-guide--figma |
| nextjs.org | deploy-vercel--agent-skills--vercel-labs |
| npm.acme.internal | code-audit--skills--trailofbits |
| openoffice.org | office-documents--skills--anthropics |
| openrouter.ai | ml-data-science-research--scientific-agent-skills--k-dense-ai |
| openspeech.bytedance.com | html-prototypes--huashu-design--alchaincyf |
| oreillymedia.github.io | figma-to-code--mcp-server-guide--figma |
| overpass-api.de | design-taste--taste-skill--leonxlnx |
| overpass.kumi.systems | design-taste--taste-skill--leonxlnx |
| picsum.photos | design-taste--taste-skill--leonxlnx, figma-to-code--mcp-server-guide--figma |
| platform.openai.com | deploy-vercel--agent-skills--vercel-labs |
| primeradiant.com | workflows--superpowers--obra |
| provenance.invalid | ml-data-science-research--scientific-agent-skills--k-dense-ai |
| proxy.golang.org | code-audit--skills--trailofbits |
| pypi.org | code-audit--skills--trailofbits |
| quickpizza.grafana.com | observability-load-testing--skills--grafana |
| raw.githubusercontent.com | opentelemetry--opentelemetry-agent-skills--ollygarden |
| reactjs.org | html-prototypes--huashu-design--alchaincyf |
| registry.npmjs.org | code-audit--skills--trailofbits |
| room.local | creative-direction--genjutsu--athevon |
| schemas.agentskills.io | creative-direction--genjutsu--athevon |
| schemas.microsoft.com | office-documents--skills--anthropics |
| schemas.openxmlformats.org | office-documents--skills--anthropics |
| site.test | creative-direction--genjutsu--athevon |
| sparanoid.com | figma-to-code--mcp-server-guide--figma |
| sr.ht | code-audit--skills--trailofbits |
| target-host.example | observability-load-testing--skills--grafana |
| turborepo.dev | deploy-vercel--agent-skills--vercel-labs |
| ui.shadcn.com | artifacts-and-themes--skills--anthropic |
| unsplash.com | design-taste--taste-skill--leonxlnx |
| upload.wikimedia.org | design-taste--taste-skill--leonxlnx |
| url.spec.whatwg.org | html-prototypes--huashu-design--alchaincyf |
| v8.dev | html-prototypes--huashu-design--alchaincyf |
| vercel.com | deploy-vercel--agent-skills--vercel-labs |
| w3c.github.io | html-prototypes--huashu-design--alchaincyf |
| wandb.ai | experiment-tracking--skills--wandb |
| web.dev | deploy-vercel--agent-skills--vercel-labs |
| www.andismith.com | html-prototypes--huashu-design--alchaincyf |
| www.apache.org | openapi-design-assessment--agent-skills--wso2 |
| www.ebi.ac.uk | ml-data-science-research--scientific-agent-skills--k-dense-ai |
| www.example.com | figma-to-code--mcp-server-guide--figma |
| www.figma.com | figma-to-code--mcp-server-guide--figma |
| www.first.org | code-audit--skills--trailofbits |
| www.github.com | code-audit--skills--trailofbits |
| www.kaggle.com | kaggle-competitions--nvidia-kaggle--nvidia |
| www.owasp.org | html-prototypes--huashu-design--alchaincyf |
| www.pexels.com | design-intelligence--ui-ux-pro-max--nextlevelbuilder |
| www.quirksmode.org | html-prototypes--huashu-design--alchaincyf |
| www.thespanner.co.uk | html-prototypes--huashu-design--alchaincyf |
| www.typescriptlang.org | figma-to-code--mcp-server-guide--figma |
| www.w3.org | art-direction--impeccable--pbakaus, creative-direction--genjutsu--athevon, design-taste--taste-skill--leonxlnx, figma-to-code--mcp-server-guide--figma, html-prototypes--huashu-design--alchaincyf, ml-data-science-research--scientific-agent-skills--k-dense-ai, office-documents--skills--anthropics |
| www.whatwg.org | html-prototypes--huashu-design--alchaincyf |
| www.wso2.com | openapi-design-assessment--agent-skills--wso2 |
