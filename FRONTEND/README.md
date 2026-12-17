# FRONTEND skills

Skills for UI design, consistent design systems, animation, 3D, frontend architecture, and checking work before it ships. **36 packs: 147 skills + 1 plugin**, all taken from the original author or official org.

**Folder name = `<what-it-does>--<project-name>--<github-owner>`**. Each folder has `SOURCE.md` (repo, exact commit, license, prerequisites), `LICENSE`, and `skills/<name>/SKILL.md` (or `plugin/`).

## Install

```bash
python3 install.py --category FRONTEND --preset core --project            # 30 best skills, no overlaps (recommended)
python3 install.py --category FRONTEND --preset core --project --lean     # same, but only 3 load automatically; the rest run with /name
python3 install.py --category FRONTEND --preset 3d-cinematic --project    # + deeper 3D and motion
python3 install.py --category FRONTEND --preset polish --project          # + deeper audits and fixes
python3 install.py --category FRONTEND --pack nextjs--next.js--vercel --project   # per framework or tool
```

Don't install everything. Several skills do the same job; [OVERLAPS.md](OVERLAPS.md) explains which one wins and why. Skills in **bold** below are in the core preset.

## Start here
| Pack | Skills | Source |
|---|---|---|
| [project-explainer--custom--this-collection](project-explainer--custom--this-collection/) | **`explain-frontend`**: reads the repo and explains its UI architecture with diagrams | Written for this collection |

## Design direction
| Pack | Skills | Source |
|---|---|---|
| [art-direction--impeccable--pbakaus](art-direction--impeccable--pbakaus/) | **`impeccable`** | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) |
| [design-taste--taste-skill--leonxlnx](design-taste--taste-skill--leonxlnx/) | `design-taste-frontend` | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) |
| [frontend-design--official--anthropic](frontend-design--official--anthropic/) | `frontend-design` | [anthropics/skills](https://github.com/anthropics/skills) |
| [anti-ai-tells--custom--this-collection](anti-ai-tells--custom--this-collection/) | **`anti-ai-tells`** | Written for this collection |
| [creative-direction--genjutsu--athevon](creative-direction--genjutsu--athevon/) | plugin: `/genjutsu:cast`, `/genjutsu:paint` | [AThevon/genjutsu](https://github.com/AThevon/genjutsu) |
| [cinematic-art-direction--designskill-open--webiscorp](cinematic-art-direction--designskill-open--webiscorp/) | `cinematic-ui`, `art-direction` | [webiscorp/designskill-open](https://github.com/webiscorp/designskill-open) |

## Design systems and consistency
| Pack | Skills | Source |
|---|---|---|
| [design-systems--awesome-design-md--voltagent](design-systems--awesome-design-md--voltagent/) | **`awesome-design-md`** (134 systems) | [VoltAgent/awesome-design-md](https://github.com/VoltAgent/awesome-design-md) |
| [design-dna--design-dna--zanwei](design-dna--design-dna--zanwei/) | **`design-dna`** | [zanwei/design-dna](https://github.com/zanwei/design-dna) |
| [components-shadcn--ui--shadcn](components-shadcn--ui--shadcn/) | **`shadcn`**, `migrate-radix-to-base` | [shadcn-ui/ui](https://github.com/shadcn-ui/ui) (official) |
| [component-workshop--storybook--storybookjs](component-workshop--storybook--storybookjs/) | `storybook-init`, `storybook-setup`, `write-stories`, `test-stories`, `component-docs`, `ui-review`, `storybook-upgrade` | [storybookjs/storybook](https://github.com/storybookjs/storybook) (official) |
| [design-intelligence--ui-ux-pro-max--nextlevelbuilder](design-intelligence--ui-ux-pro-max--nextlevelbuilder/) | `ui-ux-pro-max` + 6 companions | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) |
| [artifacts-and-themes--skills--anthropic](artifacts-and-themes--skills--anthropic/) | `theme-factory`, `web-artifacts-builder` | [anthropics/skills](https://github.com/anthropics/skills) (official) |

## Design or image to code
| Pack | Skills | Source |
|---|---|---|
| [image-to-code--imagegen-skills--leonxlnx](image-to-code--imagegen-skills--leonxlnx/) | **`image-to-code`**, `imagegen-frontend-web`, `imagegen-frontend-mobile`, `brandkit` | [Leonxlnx/imagegen-skills](https://github.com/Leonxlnx/imagegen-skills) |
| [image-to-code-pixel--agent-skills--simota](image-to-code-pixel--agent-skills--simota/) | `pixel` | [simota/agent-skills](https://github.com/simota/agent-skills) |
| [figma-to-code--mcp-server-guide--figma](figma-to-code--mcp-server-guide--figma/) | `figma-design-to-code`, `figma-implement-motion`, `figma-code-connect`, `figma-generate-library` + 8 more | [figma/mcp-server-guide](https://github.com/figma/mcp-server-guide) (official, needs Figma MCP) |
| [html-prototypes--huashu-design--alchaincyf](html-prototypes--huashu-design--alchaincyf/) | `huashu-design` | [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design) |

## Frontend architecture
| Pack | Skills | Source |
|---|---|---|
| [react-architecture--agent-skills--vercel](react-architecture--agent-skills--vercel/) | **`vercel-react-best-practices`**, **`vercel-composition-patterns`**, **`vercel-react-view-transitions`** | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) (official) |
| [frontend-architecture--feature-sliced-design--feature-sliced](frontend-architecture--feature-sliced-design--feature-sliced/) | **`feature-sliced-design`** | [feature-sliced/skills](https://github.com/feature-sliced/skills) (official) |
| [nextjs--next.js--vercel](nextjs--next.js--vercel/) | 7 `next-*` skills | [vercel/next.js](https://github.com/vercel/next.js) (official) |
| [framework-svelte--ai-tools--sveltejs](framework-svelte--ai-tools--sveltejs/) | `svelte-code-writer`, `svelte-core-bestpractices` | [sveltejs/ai-tools](https://github.com/sveltejs/ai-tools) (official) |
| [framework-vue--skills--vuejs-ai](framework-vue--skills--vuejs-ai/) | 8 `vue-*` skills | [vuejs-ai/skills](https://github.com/vuejs-ai/skills) (with Vue core team members) |
| [framework-angular--skills--angular](framework-angular--skills--angular/) | `angular-developer`, `angular-new-app` | [angular/skills](https://github.com/angular/skills) (official) |

## Animation
| Pack | Skills | Source |
|---|---|---|
| [animation-craft--skills--emilkowalski](animation-craft--skills--emilkowalski/) | **`animate`**, **`choreograph`**, **`review-animations`**, **`animation-performance`**, **`emil-design-eng`** + 15 more | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [animation-gsap--gsap-skills--greensock](animation-gsap--gsap-skills--greensock/) | **`gsap-core`**, **`gsap-timeline`**, **`gsap-scrolltrigger`**, **`gsap-react`** + 4 more | [greensock/gsap-skills](https://github.com/greensock/gsap-skills) (official) |
| [motion-design--motion-design-skill--lottiefiles](motion-design--motion-design-skill--lottiefiles/) | `motion-design` | [LottieFiles/motion-design-skill](https://github.com/lottiefiles/motion-design-skill) |
| [video-animation--skills--remotion](video-animation--skills--remotion/) | `remotion-best-practices` + 12 more | [remotion-dev/skills](https://github.com/remotion-dev/skills) (official) |
| [generative-art--algorithmic-art--anthropic](generative-art--algorithmic-art--anthropic/) | `algorithmic-art` | [anthropics/skills](https://github.com/anthropics/skills) (official) |

## Cinematic and 3D
| Pack | Skills | Source |
|---|---|---|
| [cinematic-web--cinematic-web-experience--claudskills](cinematic-web--cinematic-web-experience--claudskills/) | **`cinematic-web-experience`**, `beautiful-ui`, `platform-web-ui`, `ui-verification` | [claudskills.com](https://claudskills.com/skills/cinematic-web-experience/) |
| [cinematic-scroll--cinematic-scroll-skill--mustbesimo](cinematic-scroll--cinematic-scroll-skill--mustbesimo/) | `cinematic-scroll`, `launch-page-strategy`, `scroll-audit` | [MustBeSimo/cinematic-scroll-skill](https://github.com/MustBeSimo/cinematic-scroll-skill) |
| [3d-threejs--threejs-skills--cloudai-x](3d-threejs--threejs-skills--cloudai-x/) | **5 core** of 13 `threejs-*` | [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) |
| [3d-webgpu-tsl--webgpu-claude-skill--dgreenheck](3d-webgpu-tsl--webgpu-claude-skill--dgreenheck/) | `webgpu-threejs-tsl` | [dgreenheck/webgpu-claude-skill](https://github.com/dgreenheck/webgpu-claude-skill) |

## Check before shipping
| Pack | Skills | Source |
|---|---|---|
| [design-audit--web-design-guidelines--vercel](design-audit--web-design-guidelines--vercel/) | **`web-design-guidelines`** | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) (official) |
| [web-quality--web-quality-skills--addyosmani](web-quality--web-quality-skills--addyosmani/) | **`web-quality-audit`**, **`accessibility`**, `core-web-vitals`, `performance`, `seo`, `best-practices` | [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) |
| [browser-testing--playwright-cli--microsoft](browser-testing--playwright-cli--microsoft/) | **`playwright-cli`** | [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) (official) |
| [browser-debugging--chrome-devtools-mcp--chromedevtools](browser-debugging--chrome-devtools-mcp--chromedevtools/) | `a11y-debugging`, `debug-optimize-lcp`, `memory-leak-debugging` + 4 more | [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) (official) |

## Suggested workflows
- **Premium landing page:** `awesome-design-md` (pick a system), then `impeccable` (build), then `anti-ai-tells`, `web-design-guidelines`, `web-quality-audit`, and `playwright-cli` (check).
- **Copy a reference design:** `design-dna` or `image-to-code`, then `playwright-cli` to compare screenshots.
- **3D animated site:** `cinematic-web-experience` with the `threejs-*`, `gsap-*`, and `choreograph` skills. Add the `3d-cinematic` preset for WebGPU and generative art.
- **Clean, scalable codebase:** `feature-sliced-design` (structure), `vercel-composition-patterns` (component APIs), `shadcn` and Storybook (consistent components), `vercel-react-best-practices` (performance).

Component libraries such as Motion Primitives, Kokonut UI and Bklit UI are listed in [RESOURCES.md](RESOURCES.md).
