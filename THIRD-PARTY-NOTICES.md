# Third-party notices

Every skill pack except the `--custom--this-collection` ones was written by someone else. Each pack folder keeps the upstream `LICENSE` (when the source has one) and a `SOURCE.md` with the exact commit it was copied from. Changes made by this collection are listed in that `SOURCE.md`.

- **re-hosted**: the files are copied here under their license.
- **downloaded at install time**: the license does not allow redistribution (or none is given), so this repo holds only a pointer (`upstream.json`) and `install.py` fetches the files from the original source, pinned to the reviewed version.
- **link only**: install it from the vendor's own marketplace; see the pack's `link.txt`.

Trail of Bits packs are CC-BY-SA-4.0: changes to those files must stay under CC-BY-SA-4.0. Project CodeGuard is CC-BY-4.0.

| Pack | Source | License | How it is included |
|---|---|---|---|
| `AGENTS/agent-architecture--agent-skills-for-context-engineering--muratcankoylan` | https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering | MIT | re-hosted |
| `AGENTS/agent-observability--skills--langfuse` | https://github.com/langfuse/skills | MIT | re-hosted |
| `AGENTS/ai-sdk--ai--vercel` | https://github.com/vercel/ai | Apache-2.0 | re-hosted |
| `AGENTS/claude-api--skills--anthropic` | https://github.com/anthropics/skills | Apache-2.0 (per-skill LICENSE.txt) | re-hosted |
| `AGENTS/crewai--skills--crewaiinc` | https://github.com/crewAIInc/skills | MIT | re-hosted |
| `AGENTS/gemini-api--gemini-skills--google-gemini` | https://github.com/google-gemini/gemini-skills | Apache-2.0 | re-hosted |
| `AGENTS/google-adk--agents-cli--google` | https://github.com/google/agents-cli | Apache-2.0 | re-hosted |
| `AGENTS/langchain-agents--langchain-skills--langchain-ai` | https://github.com/langchain-ai/langchain-skills | MIT | re-hosted |
| `AGENTS/mastra--skills--mastra-ai` | https://github.com/mastra-ai/skills | Apache-2.0 | re-hosted |
| `AGENTS/mcp-servers--claude-plugins-official--anthropic` | https://github.com/anthropics/claude-plugins-official | Apache-2.0 | re-hosted |
| `AGENTS/microsoft-agent-framework--agent-framework--microsoft` | https://github.com/microsoft/agent-framework | MIT | re-hosted |
| `AGENTS/openai-agents-sdk--plugins--openai` | https://github.com/openai/plugins | agents-sdk: none (plugin.json declares Proprietary); build-chatgpt-app: Apache-2.0 (LICENSE.txt) | downloaded at install time |
| `AGENTS/pydantic-ai--skills--pydantic` | https://github.com/pydantic/skills | MIT | re-hosted |
| `AGENTS/rag-retrieval--agents--wshobson` | https://github.com/wshobson/agents | MIT | re-hosted |
| `AGENTS/voice-agents--agent-skills--livekit` | https://github.com/livekit/agent-skills | MIT | re-hosted |
| `AI-OPTIMIZER/claude-code-tuning--claude-plugins-official--anthropics` | https://github.com/anthropics/claude-plugins-official | Apache-2.0 (root and each plugin LICENSE) | re-hosted |
| `AI-OPTIMIZER/context-engineering--agent-skills-for-context-engineering--muratcankoylan` | https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering | MIT | re-hosted |
| `AI-OPTIMIZER/critical-review-context--agent-skills--addyosmani` | https://github.com/addyosmani/agent-skills | MIT | re-hosted |
| `AI-OPTIMIZER/grilling-handoff--skills--mattpocock` | https://github.com/mattpocock/skills | MIT | re-hosted |
| `AI-OPTIMIZER/persistent-planning--planning-with-files--othmanadi` | https://github.com/OthmanAdi/planning-with-files | MIT | re-hosted |
| `AI-OPTIMIZER/skill-authoring--skills--anthropics` | https://github.com/anthropics/skills | Apache-2.0 (skills/skill-creator/LICENSE.txt) | re-hosted |
| `AI-OPTIMIZER/token-saving--caveman--juliusbrussee` | https://github.com/JuliusBrussee/caveman | Apache-2.0 (since v3.0.0; pre-3.0 contributor code also MIT, LICENSE-MIT kept) | re-hosted |
| `AI-OPTIMIZER/workflows--superpowers--obra` | https://github.com/obra/superpowers | MIT | re-hosted |
| `AUTOMATION/browser-automation--browser-use--browser-use` | https://github.com/browser-use/browser-use | MIT | re-hosted |
| `AUTOMATION/durable-functions-inngest--inngest-skills--inngest` | https://github.com/inngest/inngest-skills | Apache-2.0 (GitHub API shows NOASSERTION; LICENSE file is the Apache-2.0 text, Copyright 2026 Inngest, Inc.) | re-hosted |
| `AUTOMATION/durable-tasks-trigger-dev--trigger.dev--triggerdotdev` | https://github.com/triggerdotdev/trigger.dev | MIT (packages/trigger-sdk/LICENSE and packages/cli-v3/LICENSE; repo root LICENSE is Apache-2.0) | re-hosted |
| `AUTOMATION/google-workspace--cli--googleworkspace` | https://github.com/googleworkspace/cli | Apache-2.0 | re-hosted |
| `AUTOMATION/notion-api--skills--makenotion` | https://github.com/makenotion/skills | MIT (LICENSE.md at root and in each skill) | re-hosted |
| `AUTOMATION/office-documents--skills--anthropics` | https://github.com/anthropics/skills | Apache-2.0 (per-skill LICENSE.txt; relicensed from source-available on 2026-11-06) | re-hosted |
| `AUTOMATION/platform-scrapers--agent-skills--apify` | https://github.com/apify/agent-skills | Apache-2.0 (declared in README and .claude-plugin/plugin.json; no LICENSE file committed) | re-hosted |
| `AUTOMATION/scenarios-make--make-skills--integromat` | https://github.com/integromat/make-skills | MIT | re-hosted |
| `AUTOMATION/scripting-automation--awesome-copilot--github` | https://github.com/github/awesome-copilot | MIT | re-hosted |
| `AUTOMATION/web-scraping--cli--firecrawl` | https://github.com/firecrawl/cli | ISC (declared in package.json; repo has no LICENSE file - the identical skills in firecrawl/skills carry an ISC LICENSE) | re-hosted |
| `AUTOMATION/workflows-n8n--skills--n8n-io` | https://github.com/n8n-io/skills | Apache-2.0 | re-hosted |
| `AUTOMATION/workflows-n8n-mcp--n8n-skills--czlonkowski` | https://github.com/czlonkowski/n8n-skills | MIT (plus NOTICES-APACHE-2.0.txt for portions adapted from n8n-io/skills) | re-hosted |
| `AUTOMATION/workflows-zapier--agent-skills--zapier` | https://github.com/zapier/agent-skills | MIT | re-hosted |
| `BACKEND/backend-architecture-api--agents--wshobson` | https://github.com/wshobson/agents | MIT | re-hosted |
| `BACKEND/better-auth--skills--better-auth` | https://github.com/better-auth/skills | NONE (no LICENSE file or README license statement) | downloaded at install time |
| `BACKEND/django-backend--django-ai-plugins--vintasoftware` | https://github.com/vintasoftware/django-ai-plugins | MIT (README statement 'MIT © Vinta Software'; no LICENSE file) | re-hosted |
| `BACKEND/durable-workflows-temporal--agent-skills--temporalio` | https://github.com/temporalio/agent-skills | MIT | re-hosted |
| `BACKEND/fastapi-official--fastapi--fastapi` | https://github.com/fastapi/fastapi | MIT | re-hosted |
| `BACKEND/go-backend--cc-skills-golang--samber` | https://github.com/samber/cc-skills-golang | MIT | re-hosted |
| `BACKEND/graphql-schema-server--skills--apollographql` | https://github.com/apollographql/skills | MIT | re-hosted |
| `BACKEND/mongodb-data-modeling--agent-skills--mongodb` | https://github.com/mongodb/agent-skills | Apache-2.0 | re-hosted |
| `BACKEND/mysql-best-practices--database-skills--planetscale` | https://github.com/planetscale/database-skills | MIT | re-hosted |
| `BACKEND/nestjs-official--agent-skills--nestjs` | https://github.com/nestjs/agent-skills | MIT | re-hosted |
| `BACKEND/openapi-design-assessment--agent-skills--wso2` | https://github.com/wso2/agent-skills | Apache-2.0 | re-hosted |
| `BACKEND/postgres-best-practices--agent-skills--supabase` | https://github.com/supabase/agent-skills | MIT | re-hosted |
| `BACKEND/prisma-orm--skills--prisma` | https://github.com/prisma/skills | MIT | re-hosted |
| `BACKEND/protobuf-grpc--claude-plugins--bufbuild` | https://github.com/bufbuild/claude-plugins | Apache-2.0 | re-hosted |
| `BACKEND/redis-caching-data--agent-skills--redis` | https://github.com/redis/agent-skills | MIT | re-hosted |
| `BACKEND/stripe-payments--ai--stripe` | https://github.com/stripe/ai | MIT | re-hosted |
| `FRONTEND/3d-threejs--threejs-skills--cloudai-x` | https://github.com/CloudAI-X/threejs-skills | MIT | re-hosted |
| `FRONTEND/3d-webgpu-tsl--webgpu-claude-skill--dgreenheck` | https://github.com/dgreenheck/webgpu-claude-skill | MIT (stated in README) | re-hosted |
| `FRONTEND/animation-craft--skills--emilkowalski` | https://github.com/emilkowalski/skills | MIT | re-hosted |
| `FRONTEND/animation-gsap--gsap-skills--greensock` | https://github.com/greensock/gsap-skills | MIT | re-hosted |
| `FRONTEND/art-direction--impeccable--pbakaus` | https://github.com/pbakaus/impeccable (folder `.claude/skills/impeccable`) | Apache-2.0 | re-hosted |
| `FRONTEND/artifacts-and-themes--skills--anthropic` | https://github.com/anthropics/skills (folders `skills/web-artifacts-builder`, `skills/theme-factory`) | Apache-2.0 | re-hosted |
| `FRONTEND/browser-debugging--chrome-devtools-mcp--chromedevtools` | https://github.com/ChromeDevTools/chrome-devtools-mcp (folder `skills/`) | BSD-3-Clause (Chromium Authors) | re-hosted |
| `FRONTEND/browser-testing--playwright-cli--microsoft` | https://github.com/microsoft/playwright-cli (folder `skills/playwright-cli`) | Apache-2.0 | re-hosted |
| `FRONTEND/cinematic-art-direction--designskill-open--webiscorp` | https://github.com/webiscorp/designskill-open (folders `skills/cinematic-ui`, `skills/art-direction`) | MIT | re-hosted |
| `FRONTEND/cinematic-scroll--cinematic-scroll-skill--mustbesimo` | https://github.com/MustBeSimo/cinematic-scroll-skill (folder `skills/`) | MIT | re-hosted |
| `FRONTEND/cinematic-web--cinematic-web-experience--claudskills` | https://claudskills.com/skills/cinematic-web-experience/ (not on GitHub) | Not stated by the source | downloaded at install time |
| `FRONTEND/component-workshop--storybook--storybookjs` | https://github.com/storybookjs/storybook (folder `code/lib/claude-plugin/skills`) | MIT | re-hosted |
| `FRONTEND/components-shadcn--ui--shadcn` | https://github.com/shadcn-ui/ui (folder `skills/`) | MIT | re-hosted |
| `FRONTEND/creative-direction--genjutsu--athevon` | https://github.com/AThevon/genjutsu | MIT | re-hosted |
| `FRONTEND/design-audit--web-design-guidelines--vercel` | https://github.com/vercel-labs/agent-skills (folder `skills/web-design-guidelines`) | No license file in the upstream repo; personal use only, do not redistribute | downloaded at install time |
| `FRONTEND/design-dna--design-dna--zanwei` | https://github.com/zanwei/design-dna | MIT | re-hosted |
| `FRONTEND/design-intelligence--ui-ux-pro-max--nextlevelbuilder` | https://github.com/nextlevelbuilder/ui-ux-pro-max-skill (folder `.claude/skills`) | MIT | re-hosted |
| `FRONTEND/design-systems--awesome-design-md--voltagent` | https://github.com/VoltAgent/awesome-design-md | MIT | re-hosted |
| `FRONTEND/design-taste--taste-skill--leonxlnx` | https://github.com/Leonxlnx/taste-skill | MIT | re-hosted |
| `FRONTEND/figma-to-code--mcp-server-guide--figma` | https://github.com/figma/mcp-server-guide (folder `skills/`) | Figma Developer Terms (no OSS license file) | downloaded at install time |
| `FRONTEND/framework-angular--skills--angular` | https://github.com/angular/skills | No license file in the skills repo (Angular itself is MIT) | downloaded at install time |
| `FRONTEND/framework-svelte--ai-tools--sveltejs` | https://github.com/sveltejs/ai-tools (folder `tools/skills`) | MIT | re-hosted |
| `FRONTEND/framework-vue--skills--vuejs-ai` | https://github.com/vuejs-ai/skills | MIT | re-hosted |
| `FRONTEND/frontend-architecture--feature-sliced-design--feature-sliced` | https://github.com/feature-sliced/skills | MIT (stated in README) | re-hosted |
| `FRONTEND/frontend-design--official--anthropic` | https://github.com/anthropics/skills (folder `skills/frontend-design`) | Apache-2.0 (see LICENSE) | re-hosted |
| `FRONTEND/generative-art--algorithmic-art--anthropic` | https://github.com/anthropics/skills (folder `skills/algorithmic-art`) | Apache-2.0 | re-hosted |
| `FRONTEND/html-prototypes--huashu-design--alchaincyf` | https://github.com/alchaincyf/huashu-design | MIT | re-hosted |
| `FRONTEND/image-to-code--imagegen-skills--leonxlnx` | https://github.com/Leonxlnx/imagegen-skills | MIT | re-hosted |
| `FRONTEND/image-to-code-pixel--agent-skills--simota` | https://github.com/simota/agent-skills (folder `pixel/`) | MIT | re-hosted |
| `FRONTEND/motion-design--motion-design-skill--lottiefiles` | https://github.com/LottieFiles/motion-design-skill | MIT | re-hosted |
| `FRONTEND/nextjs--next.js--vercel` | https://github.com/vercel/next.js (folder `skills/`, branch canary) | MIT | re-hosted |
| `FRONTEND/react-architecture--agent-skills--vercel` | https://github.com/vercel-labs/agent-skills (folder `skills/`) | No license file in the upstream repo; personal use only, do not redistribute | downloaded at install time |
| `FRONTEND/video-animation--skills--remotion` | https://github.com/remotion-dev/skills | No license file. Remotion itself is free for individuals and teams of up to 3 people; larger companies need a license (remotion.dev/license) | downloaded at install time |
| `FRONTEND/web-quality--web-quality-skills--addyosmani` | https://github.com/addyosmani/web-quality-skills | MIT | re-hosted |
| `ML-DL/ai-research-engineering--ai-research-skills--orchestra-research` | https://github.com/Orchestra-Research/AI-Research-SKILLs | MIT | re-hosted |
| `ML-DL/experiment-tracking--skills--wandb` | https://github.com/wandb/skills | Apache-2.0 | re-hosted |
| `ML-DL/gpu-accelerated-ml--skills--nvidia` | https://github.com/NVIDIA/skills | CC-BY-4.0 (docs/skills) AND Apache-2.0 (code); cuml skill card says Apache-2.0 | re-hosted |
| `ML-DL/hyperparameter-tuning--optim-agent--optim-agent` | https://github.com/Optim-Agent/optim-agent | MIT | re-hosted |
| `ML-DL/kaggle-competitions--nvidia-kaggle--nvidia` | https://github.com/NVIDIA/nvidia-kaggle | MIT | re-hosted |
| `ML-DL/ml-data-science-research--scientific-agent-skills--k-dense-ai` | https://github.com/K-Dense-AI/scientific-agent-skills | MIT | re-hosted |
| `ML-DL/ml-training-hub--skills--huggingface` | https://github.com/huggingface/skills | Apache-2.0 (repo); hf-mem frontmatter says MIT | re-hosted |
| `PRODUCTION-LEVEL/ci-release-incident--awesome-copilot--github` | https://github.com/github/awesome-copilot | MIT | re-hosted |
| `PRODUCTION-LEVEL/datadog-observability--agent-skills--datadog-labs` | https://github.com/datadog-labs/agent-skills | MIT | re-hosted |
| `PRODUCTION-LEVEL/deploy-cloudflare--skills--cloudflare` | https://github.com/cloudflare/skills | Apache-2.0 | re-hosted |
| `PRODUCTION-LEVEL/deploy-netlify--context-and-tools--netlify` | https://github.com/netlify/context-and-tools | MIT | re-hosted |
| `PRODUCTION-LEVEL/deploy-vercel--agent-skills--vercel-labs` | https://github.com/vercel-labs/agent-skills | MIT (README License section; no LICENSE file) | re-hosted |
| `PRODUCTION-LEVEL/docker-containers--skills--docker` | https://github.com/docker/skills | Apache-2.0 | re-hosted |
| `PRODUCTION-LEVEL/engineering-discipline--superpowers--obra` | https://github.com/obra/superpowers | MIT | re-hosted |
| `PRODUCTION-LEVEL/error-tracking--plugin-claude--getsentry` | https://github.com/getsentry/plugin-claude | MIT | re-hosted |
| `PRODUCTION-LEVEL/kubernetes--kubernetes-skill--lukasniessen` | https://github.com/LukasNiessen/kubernetes-skill | MIT | re-hosted |
| `PRODUCTION-LEVEL/observability-load-testing--skills--grafana` | https://github.com/grafana/skills | Apache-2.0 | re-hosted |
| `PRODUCTION-LEVEL/opentelemetry--opentelemetry-agent-skills--ollygarden` | https://github.com/ollygarden/opentelemetry-agent-skills | Apache-2.0 | re-hosted (`otel-telemetry-emissions` downloaded at install time, for size) |
| `PRODUCTION-LEVEL/production-engineering--agent-skills--addyosmani` | https://github.com/addyosmani/agent-skills | MIT | re-hosted |
| `PRODUCTION-LEVEL/sre-reliability--agents--wshobson` | https://github.com/wshobson/agents | MIT | re-hosted |
| `PRODUCTION-LEVEL/terraform-iac--agent-skills--hashicorp` | https://github.com/hashicorp/agent-skills | MPL-2.0 | re-hosted |
| `SECURITY/code-audit--skills--trailofbits` | https://github.com/trailofbits/skills | CC-BY-SA-4.0 | re-hosted |
| `SECURITY/code-security-rules--skills--semgrep` | https://github.com/semgrep/skills | Semgrep Rules License v1.0 | downloaded at install time |
| `SECURITY/dependency-security--skills--socketdev` | https://github.com/socketdev/skills | MIT | re-hosted |
| `SECURITY/fuzzing--skills--trailofbits` | https://github.com/trailofbits/skills | CC-BY-SA-4.0 | re-hosted |
| `SECURITY/github-security-config--awesome-copilot--github` | https://github.com/github/awesome-copilot | MIT | re-hosted |
| `SECURITY/owasp-review--claude-code-owasp--agamm` | https://github.com/agamm/claude-code-owasp | MIT | re-hosted |
| `SECURITY/secure-coding-guardrails--project-codeguard--cosai-oasis` | https://github.com/cosai-oasis/project-codeguard | CC-BY-4.0 | re-hosted |
| `SECURITY/security-review--skills--getsentry` | https://github.com/getsentry/skills | Apache-2.0 | re-hosted |
| `SECURITY/security-scan--claude-plugins-official--anthropics` | https://github.com/anthropics/claude-plugins-official | Proprietary (Anthropic Claude Security plugin license) | link only |
| `SECURITY/smart-contract-audit--skills--trailofbits` | https://github.com/trailofbits/skills | CC-BY-SA-4.0 | re-hosted |
| `SECURITY/snyk-remediation--studio-recipes--snyk` | https://github.com/snyk/studio-recipes | Apache-2.0 | re-hosted |
| `SECURITY/threat-model-best-practices--skills--openai` | https://github.com/openai/skills | Apache-2.0 | re-hosted |
