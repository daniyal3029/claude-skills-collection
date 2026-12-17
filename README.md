<div align="center">

<img src="assets/banner.svg" alt="Claude Skills Collection: curated skills for Claude Code" width="100%">

**636 hand-picked skills for Claude Code, from the people who build the tools.**<br>
Design, backend, agents, automation, security, production and ML, with the duplicates removed.

![skills](https://img.shields.io/badge/skills-636-d97757?style=for-the-badge) ![categories](https://img.shields.io/badge/categories-8-7c3aed?style=for-the-badge) ![scan](https://img.shields.io/badge/security%20scan-0%20open%20findings-22c55e?style=for-the-badge) ![license](https://img.shields.io/badge/license-MIT-0ea5e9?style=for-the-badge) ![python](https://img.shields.io/badge/python-3.8%2B-f59e0b?style=for-the-badge)

[Quick start](#quick-start) · [Categories](#categories) · [How it works](#how-it-works) · [Using skills](#using-skills) · [Safety](#safety) · [FAQ](#faq)

</div>

---

<a id="quick-start"></a>

## ⚡ Quick start: everything in one command

Open a terminal **in your project folder** and paste one line. It downloads the collection once (to `~/.claude-skills-collection`, updated on every run), then installs the **core preset of all 8 categories** (150 skills) into `your-project/.claude/skills/`. Open a new Claude Code session and they're ready.

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --all --preset core --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --all --preset core --project
```

> [!TIP]
> Standard mode puts **~17.9k tokens** of skill descriptions in every session. **Lean mode** (below) keeps all 150 skills but only the 26 key ones load automatically: **~2.4k tokens**.

### 🪶 Lean mode: same skills, ~85% fewer tokens

Only 26 key skills (the explain-project skills, planning, debugging, security review, checkpointing…) load automatically. The other 124 are **manual**: their description never enters the context, and they run when you type `/name` (for example `/gsap-react` or `/grill-me`).

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --all --preset core --project --lean
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --all --preset core --project --lean
```

Add `--lean` to **any** command on this page. Use `--manual` instead to make every skill manual (zero skill tokens until you call one). Each category's always-on list is in `presets/auto.txt`.

<details>
<summary><b>More: core + every add-on preset, or literally every skill</b></summary>

Core presets plus all add-ons (3D, polish, n8n, Make, scraping, Google Workspace, Notion, fuzzing, smart contracts, infra, observability):

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --all --preset core --preset 3d-cinematic --preset polish --preset n8n --preset make --preset scraping --preset google-workspace --preset notion --preset fuzzing --preset smart-contracts --preset infra --preset observability --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --all --preset core --preset 3d-cinematic --preset polish --preset n8n --preset make --preset scraping --preset google-workspace --preset notion --preset fuzzing --preset smart-contracts --preset infra --preset observability --project
```

Every single skill (636). Not recommended: many skills overlap and the descriptions alone cost ~78k tokens per session.

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --all --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --all --project
```

</details>

**Needs:** `git` and Python 3.8+. Nothing else, no packages to install.

---

<a id="categories"></a>

## 🗂️ Categories

| | Category | What it's for | Skills | Core preset |
|:-:|---|---|:-:|:-:|
| 🎨 | [**Frontend & Design**](#frontend) | Interfaces that look designed, not generated. | 147 | 30 · ~3.4k tokens |
| ⚙️ | [**Backend & APIs**](#backend) | Architecture and endpoints that hold up in production. | 61 | 16 · ~1.9k tokens |
| 🤖 | [**AI Agents & LLM Apps**](#agents) | Agents that are scalable, observable and actually work. | 73 | 27 · ~3.5k tokens |
| 🧠 | [**AI Optimizer**](#ai-optimizer) | Fewer tokens, sharper thinking, smarter use of many agents. | 31 | 19 · ~1.5k tokens |
| ⚡ | [**Automation**](#automation) | Turn repeated work into workflows that run themselves. | 127 | 7 · ~1.1k tokens |
| 🛡️ | [**Security**](#security) | Find the holes before attackers do. Defensive only. | 75 | 17 · ~2.3k tokens |
| 🚀 | [**Production Level**](#production-level) | Ship it the way a senior team would. | 82 | 14 · ~1.1k tokens |
| 🔬 | [**ML & Deep Learning**](#ml-dl) | From paper to a trained, tuned, checkpointed model. | 40 | 20 · ~2.9k tokens |

Every category has a **core preset** (the best skill for each job, nothing that overlaps), optional **add-on presets**, and an **explain this project** skill written for this collection.

---

<a id="frontend"></a>

## 🎨 Frontend & Design

> *Interfaces that look designed, not generated.*

For anyone building UI: landing pages, dashboards, design systems, motion, 3D and React/Next.js apps. The core preset gives Claude real design judgement (typography, spacing, hierarchy), a library of ready design systems, solid component architecture, animation craft and a final quality pass, so the result doesn't look like every other AI-made page.

<sub>📁 [`FRONTEND/`](FRONTEND/) · 36 packs · 147 skills · [full list](FRONTEND/README.md) · [why these won](FRONTEND/OVERLAPS.md)</sub>

#### What the core preset gives you (30 skills, ~3.4k tokens)

| Area | Skills | What they do |
|---|---|---|
| **Design direction & taste** | `impeccable` `emil-design-eng` `anti-ai-tells` `awesome-design-md` `design-dna` `image-to-code` | Design, critique and polish any screen; Emil Kowalski's design-engineering rules; strip the generic "AI look"; apply the design system of sites like Stripe or Linear (134 of them); extract and reuse a site's design DNA; turn a picture into a page. |
| **Components & architecture** | `shadcn` `vercel-react-best-practices` `vercel-composition-patterns` `feature-sliced-design` | shadcn/ui done right, Vercel's React/Next.js performance rules, composition patterns that scale, and Feature-Sliced Design for folder structure. |
| **Motion** | `animate` `choreograph` `review-animations` `animation-performance` `vercel-react-view-transitions` `gsap-core` `gsap-timeline` `gsap-scrolltrigger` `gsap-react` `cinematic-web-experience` | Decide if and how something should move, sequence groups of elements, review motion code, stay in the frame budget, view transitions, the official GSAP skills, and full cinematic scroll experiences. |
| **3D** | `threejs-fundamentals` `threejs-react-three-fiber` `threejs-shaders` `threejs-postprocessing` `threejs-performance` | Three.js scenes, React Three Fiber, custom shaders, bloom/DOF post-processing and keeping it at 60 fps. |
| **Quality gate** | `web-design-guidelines` `web-quality-audit` `accessibility` `playwright-cli` | Vercel's interface guidelines, a full performance/SEO/a11y audit, WCAG 2.2, and driving a real browser to check the result. |
| **Explain this project** | `explain-frontend` | Reads your repo and explains it from this angle, with diagrams and `file:line` references, then suggests which skills fit. |

#### Install Frontend & Design (core)

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --preset core --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --preset core --project
```

#### Add-on: `3d-cinematic` (16 skills, ~1.4k tokens)

Deeper 3D and motion: Three.js materials, lighting, textures, loaders and asset pipeline, WebGPU + TSL, generative art, extra GSAP plugins and gesture-driven UI.

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --preset 3d-cinematic --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --preset 3d-cinematic --project
```

#### Add-on: `polish` (12 skills, ~1.3k tokens)

Deeper audits and fixes: Core Web Vitals, SEO, layout-shift fixes, stress-testing UI with bad data, mobile-native feel, finding and removing animations, training taste, picking a UI library.

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --preset polish --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --preset polish --project
```

<details>
<summary><b>Framework and tool packs (Next.js, Vue, Svelte, Angular, Storybook, Remotion, Figma…): one command each</b></summary>

| Pack | What it does | Skills |
|---|---|:-:|
| [`3d-threejs--threejs-skills--cloudai-x`](FRONTEND/3d-threejs--threejs-skills--cloudai-x/) | 13 modular skills for 3D on the web: fundamentals, geometry, materials, lighting, shaders,… | 13 |
| [`3d-webgpu-tsl--webgpu-claude-skill--dgreenheck`](FRONTEND/3d-webgpu-tsl--webgpu-claude-skill--dgreenheck/) | Next-generation 3D: WebGPU renderer setup, TSL node materials, compute shaders, post-processing, and WGSL,… | 1 |
| [`animation-craft--skills--emilkowalski`](FRONTEND/animation-craft--skills--emilkowalski/) | Animation and UI-polish craft from the creator of Sonner and Vaul: build animations the right way… | 20 |
| [`animation-gsap--gsap-skills--greensock`](FRONTEND/animation-gsap--gsap-skills--greensock/) | Official skills that teach correct GSAP usage: core, timelines, ScrollTrigger, plugins, React/Vue/Svelte,… | 8 |
| [`anti-ai-tells--custom--this-collection`](FRONTEND/anti-ai-tells--custom--this-collection/) | Audits a landing page or hero section for 20 visual and copy "tells" that make it look AI-generated, then… | 1 |
| [`art-direction--impeccable--pbakaus`](FRONTEND/art-direction--impeccable--pbakaus/) | Concept-led art direction and anti-AI-slop rules built on Anthropic's frontend-design skill, with 40+… | 1 |
| [`artifacts-and-themes--skills--anthropic`](FRONTEND/artifacts-and-themes--skills--anthropic/) | `web-artifacts-builder` builds multi-component claude.ai artifacts with React, Tailwind and shadcn. | 2 |
| [`browser-debugging--chrome-devtools-mcp--chromedevtools`](FRONTEND/browser-debugging--chrome-devtools-mcp--chromedevtools/) | Real browser measurement through Chrome DevTools: accessibility debugging, LCP debugging, memory-leak… | 7 |
| [`browser-testing--playwright-cli--microsoft`](FRONTEND/browser-testing--playwright-cli--microsoft/) | Lets Claude open a real browser, click through what it built, take screenshots, and catch broken output… | 1 |
| [`cinematic-art-direction--designskill-open--webiscorp`](FRONTEND/cinematic-art-direction--designskill-open--webiscorp/) | `cinematic-ui` studies film references and turns them into page structure and motion specs;… | 2 |
| [`cinematic-scroll--cinematic-scroll-skill--mustbesimo`](FRONTEND/cinematic-scroll--cinematic-scroll-skill--mustbesimo/) | Builds a cinematic, scroll-driven website from one sentence, plus a launch-page strategy skill and a… | 3 |
| [`cinematic-web--cinematic-web-experience--claudskills`](FRONTEND/cinematic-web--cinematic-web-experience--claudskills/) | Premium, demo-worthy cinematic sites: full-screen composition, motion, 3D, particles, WebGL, and… | 4 |
| [`component-workshop--storybook--storybookjs`](FRONTEND/component-workshop--storybook--storybookjs/) | Keeps a component library consistent: set up Storybook, write stories for every state, look up existing… | 7 |
| [`components-shadcn--ui--shadcn`](FRONTEND/components-shadcn--ui--shadcn/) | Adds, searches, fixes, styles and composes shadcn components using your project's `components.json`… | 2 |
| [`creative-direction--genjutsu--athevon`](FRONTEND/creative-direction--genjutsu--athevon/) | Creative-coding plugin that takes UI from functional to exceptional: a mandatory creative-direction… | plugin |
| [`design-audit--web-design-guidelines--vercel`](FRONTEND/design-audit--web-design-guidelines--vercel/) | Audits your UI code against Vercel's Web Interface Guidelines (design, accessibility, UX) and flags weak… | 1 |
| [`design-dna--design-dna--zanwei`](FRONTEND/design-dna--design-dna--zanwei/) | Reverse-engineers a reference site or screenshot into machine-readable "Design DNA" (tokens, layout, color… | 1 |
| [`design-intelligence--ui-ux-pro-max--nextlevelbuilder`](FRONTEND/design-intelligence--ui-ux-pro-max--nextlevelbuilder/) | A design system in a skill: searchable database of styles, palettes, font pairings, and UX rules, and… | 7 |
| [`design-systems--awesome-design-md--voltagent`](FRONTEND/design-systems--awesome-design-md--voltagent/) | 134 ready-made design systems (DESIGN.md) extracted from top websites (Stripe, Linear, Vercel, Apple,… | 1 |
| [`design-taste--taste-skill--leonxlnx`](FRONTEND/design-taste--taste-skill--leonxlnx/) | Gives Claude real design taste (layout, typography, color, spacing, motion, copy) pulled from premium… | 1 |
| [`figma-to-code--mcp-server-guide--figma`](FRONTEND/figma-to-code--mcp-server-guide--figma/) | Implement Figma designs and motion as production code, map components with Code Connect, build a… | 12 |
| [`framework-angular--skills--angular`](FRONTEND/framework-angular--skills--angular/) | Modern Angular (v20+): signals-based components and current best practices (`angular-developer`), and… | 2 |
| [`framework-svelte--ai-tools--sveltejs`](FRONTEND/framework-svelte--ai-tools--sveltejs/) | Write correct Svelte 5 and SvelteKit code (runes, snippets, and so on) and follow Svelte core best practices. | 2 |
| [`framework-vue--skills--vuejs-ai`](FRONTEND/framework-vue--skills--vuejs-ai/) | Vue 3 best practices: Composition API, Pinia, Vue Router, testing, JSX, Options API, debugging, and… | 8 |
| [`frontend-architecture--feature-sliced-design--feature-sliced`](FRONTEND/frontend-architecture--feature-sliced-design--feature-sliced/) | Official FSD v2.1 methodology for organizing frontend code: layers, slices, where code belongs, public… | 1 |
| [`frontend-design--official--anthropic`](FRONTEND/frontend-design--official--anthropic/) | Anthropic's own skill for distinctive, production-grade frontends that avoid generic AI aesthetics. | 1 |
| [`generative-art--algorithmic-art--anthropic`](FRONTEND/generative-art--algorithmic-art--anthropic/) | Generative, animated art with p5.js: flow fields, particles, seeded randomness, and interactive parameters. | 1 |
| [`html-prototypes--huashu-design--alchaincyf`](FRONTEND/html-prototypes--huashu-design--alchaincyf/) | HTML-native design skill: high-fidelity prototypes, slide decks, animations, and design reviews, with… | 1 |
| [`image-to-code--imagegen-skills--leonxlnx`](FRONTEND/image-to-code--imagegen-skills--leonxlnx/) | Turns a design reference image into usable code without losing detail (`image-to-code`); siblings generate… | 4 |
| [`image-to-code-pixel--agent-skills--simota`](FRONTEND/image-to-code-pixel--agent-skills--simota/) | Alternative image-to-code skill focused on pixel-accurate reproduction with a visual verification loop. | 1 |
| [`motion-design--motion-design-skill--lottiefiles`](FRONTEND/motion-design--motion-design-skill--lottiefiles/) | Philosophy-first motion design principles (timing, easing, choreography) that work with CSS, Framer… | 1 |
| [`nextjs--next.js--vercel`](FRONTEND/nextjs--next.js--vercel/) | Official Next.js skills, version-matched with the framework: performance diagnosis, bundle optimization,… | 7 |
| [`react-architecture--agent-skills--vercel`](FRONTEND/react-architecture--agent-skills--vercel/) | React and Next.js performance rules from Vercel Engineering, composition patterns that scale (no… | 3 |
| [`video-animation--skills--remotion`](FRONTEND/video-animation--skills--remotion/) | Make videos and motion graphics in React: product promos, animated captions, maps, interactive elements,… | 13 |
| [`web-quality--web-quality-skills--addyosmani`](FRONTEND/web-quality--web-quality-skills--addyosmani/) | Lighthouse-based audits and fixes: performance, Core Web Vitals (LCP, INP, CLS), WCAG 2.2 accessibility,… | 6 |

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack 3d-threejs--threejs-skills--cloudai-x --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack 3d-webgpu-tsl--webgpu-claude-skill--dgreenheck --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack animation-craft--skills--emilkowalski --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack animation-gsap--gsap-skills--greensock --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack anti-ai-tells--custom--this-collection --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack art-direction--impeccable--pbakaus --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack artifacts-and-themes--skills--anthropic --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack browser-debugging--chrome-devtools-mcp--chromedevtools --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack browser-testing--playwright-cli--microsoft --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack cinematic-art-direction--designskill-open--webiscorp --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack cinematic-scroll--cinematic-scroll-skill--mustbesimo --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack cinematic-web--cinematic-web-experience--claudskills --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack component-workshop--storybook--storybookjs --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack components-shadcn--ui--shadcn --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack design-audit--web-design-guidelines--vercel --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack design-dna--design-dna--zanwei --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack design-intelligence--ui-ux-pro-max--nextlevelbuilder --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack design-systems--awesome-design-md--voltagent --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack design-taste--taste-skill--leonxlnx --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack figma-to-code--mcp-server-guide--figma --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack framework-angular--skills--angular --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack framework-svelte--ai-tools--sveltejs --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack framework-vue--skills--vuejs-ai --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack frontend-architecture--feature-sliced-design--feature-sliced --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack frontend-design--official--anthropic --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack generative-art--algorithmic-art--anthropic --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack html-prototypes--huashu-design--alchaincyf --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack image-to-code--imagegen-skills--leonxlnx --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack image-to-code-pixel--agent-skills--simota --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack motion-design--motion-design-skill--lottiefiles --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack nextjs--next.js--vercel --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack react-architecture--agent-skills--vercel --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack video-animation--skills--remotion --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category FRONTEND --pack web-quality--web-quality-skills--addyosmani --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack 3d-threejs--threejs-skills--cloudai-x --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack 3d-webgpu-tsl--webgpu-claude-skill--dgreenheck --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack animation-craft--skills--emilkowalski --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack animation-gsap--gsap-skills--greensock --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack anti-ai-tells--custom--this-collection --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack art-direction--impeccable--pbakaus --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack artifacts-and-themes--skills--anthropic --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack browser-debugging--chrome-devtools-mcp--chromedevtools --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack browser-testing--playwright-cli--microsoft --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack cinematic-art-direction--designskill-open--webiscorp --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack cinematic-scroll--cinematic-scroll-skill--mustbesimo --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack cinematic-web--cinematic-web-experience--claudskills --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack component-workshop--storybook--storybookjs --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack components-shadcn--ui--shadcn --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack design-audit--web-design-guidelines--vercel --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack design-dna--design-dna--zanwei --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack design-intelligence--ui-ux-pro-max--nextlevelbuilder --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack design-systems--awesome-design-md--voltagent --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack design-taste--taste-skill--leonxlnx --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack figma-to-code--mcp-server-guide--figma --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack framework-angular--skills--angular --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack framework-svelte--ai-tools--sveltejs --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack framework-vue--skills--vuejs-ai --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack frontend-architecture--feature-sliced-design--feature-sliced --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack frontend-design--official--anthropic --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack generative-art--algorithmic-art--anthropic --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack html-prototypes--huashu-design--alchaincyf --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack image-to-code--imagegen-skills--leonxlnx --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack image-to-code-pixel--agent-skills--simota --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack motion-design--motion-design-skill--lottiefiles --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack nextjs--next.js--vercel --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack react-architecture--agent-skills--vercel --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack video-animation--skills--remotion --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category FRONTEND --pack web-quality--web-quality-skills--addyosmani --project
```

`creative-direction--genjutsu--athevon` is a Claude Code plugin: see its [SOURCE.md](FRONTEND/creative-direction--genjutsu--athevon/SOURCE.md) for the `/plugin` command.

</details>

**Try saying:** *"Redesign this landing page so it doesn't look AI-generated"* · *"Add a pinned, scroll-driven hero with GSAP"* · *"Audit this page for accessibility and Core Web Vitals"*

---

<a id="backend"></a>

## ⚙️ Backend & APIs

> *Architecture and endpoints that hold up in production.*

For server-side work: choosing an architecture, designing clean endpoints, modelling data, auth, payments and background work. The core preset covers the patterns every backend needs; stack-specific packs (Prisma, MongoDB, Django, Go, Temporal…) are one command each below.

<sub>📁 [`BACKEND/`](BACKEND/) · 17 packs · 61 skills · [full list](BACKEND/README.md) · [why these won](BACKEND/OVERLAPS.md)</sub>

#### What the core preset gives you (16 skills, ~1.9k tokens)

| Area | Skills | What they do |
|---|---|---|
| **Architecture** | `architecture-patterns` `microservices-patterns` `cqrs-implementation` `saga-orchestration` | Clean / Hexagonal architecture and DDD, service boundaries and events, CQRS read/write models, and sagas for distributed transactions. |
| **Endpoints & contracts** | `api-design-principles` `graphql-schema` `protobuf` `nestjs-feature` | REST and GraphQL design (naming, pagination, errors, versioning), Apollo's schema guide, Buf's Protobuf/gRPC/Connect rules, and adding NestJS endpoints with validation. |
| **Data** | `supabase-postgres-best-practices` `redis-core` `database-migration` | Postgres indexes, RLS and query plans from Supabase, picking the right Redis structure, and zero-downtime migrations with rollback. |
| **Auth & payments** | `auth-implementation-patterns` `stripe-best-practices` | JWT, OAuth2, sessions and RBAC, plus Stripe's own integration guidance (Checkout vs. Payment Intents, webhooks, testing). |
| **Frameworks** | `fastapi` `nestjs` | The official FastAPI and NestJS skills. |
| **Explain this project** | `explain-backend` | Reads your repo and explains it from this angle, with diagrams and `file:line` references, then suggests which skills fit. |

#### Install Backend & APIs (core)

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --preset core --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --preset core --project
```

<details>
<summary><b>Stack packs (Prisma, MongoDB, MySQL, Django, Go, Temporal, better-auth, OpenAPI review…): one command each</b></summary>

| Pack | What it does | Skills |
|---|---|:-:|
| [`backend-architecture-api--agents--wshobson`](BACKEND/backend-architecture-api--agents--wshobson/) | Vendor-neutral backend fundamentals: REST/GraphQL API design (naming, versioning, pagination, errors, rate… | 11 |
| [`better-auth--skills--better-auth`](BACKEND/better-auth--skills--better-auth/) | Official Better Auth skills: scaffold auth in TS/JS apps, configure server/client, sessions and adapters,… | 6 |
| [`django-backend--django-ai-plugins--vintasoftware`](BACKEND/django-backend--django-ai-plugins--vintasoftware/) | Django skills from Vinta Software (long-time Django consultancy): models/ORM/views/DRF APIs and… | 4 |
| [`durable-workflows-temporal--agent-skills--temporalio`](BACKEND/durable-workflows-temporal--agent-skills--temporalio/) | Official Temporal skill for durable workflows and background job orchestration:… | 1 |
| [`fastapi-official--fastapi--fastapi`](BACKEND/fastapi-official--fastapi--fastapi/) | Official FastAPI skill shipped inside the fastapi package: Annotated params, dependencies, Pydantic… | 1 |
| [`go-backend--cc-skills-golang--samber`](BACKEND/go-backend--cc-skills-golang--samber/) | Go backend skills from a well-known Go library author (samber/lo, samber/do): project layout, error… | 8 |
| [`graphql-schema-server--skills--apollographql`](BACKEND/graphql-schema-server--skills--apollographql/) | Official Apollo skills: GraphQL schema design best practices (types, nullability, naming, pagination,… | 3 |
| [`mongodb-data-modeling--agent-skills--mongodb`](BACKEND/mongodb-data-modeling--agent-skills--mongodb/) | Official MongoDB skills: document schema design patterns and anti-patterns (embed vs reference, unbounded… | 3 |
| [`mysql-best-practices--database-skills--planetscale`](BACKEND/mysql-best-practices--database-skills--planetscale/) | PlanetScale's MySQL/InnoDB skill: schema and primary-key design, data types/charsets, composite and… | 1 |
| [`nestjs-official--agent-skills--nestjs`](BACKEND/nestjs-official--agent-skills--nestjs/) | Official NestJS skills: project setup and module system, adding endpoints… | 5 |
| [`openapi-design-assessment--agent-skills--wso2`](BACKEND/openapi-design-assessment--agent-skills--wso2/) | Design OpenAPI 3.x specs from scratch through a guided flow, then assess and auto-fix them for REST design… | 1 |
| [`postgres-best-practices--agent-skills--supabase`](BACKEND/postgres-best-practices--agent-skills--supabase/) | Official Supabase skills: impact-ranked Postgres rules (indexes, query plans, connection pooling, RLS,… | 2 |
| [`prisma-orm--skills--prisma`](BACKEND/prisma-orm--skills--prisma/) | Official Prisma skills: set up Prisma ORM and connect a database, write queries with the Prisma Client… | 6 |
| [`protobuf-grpc--claude-plugins--bufbuild`](BACKEND/protobuf-grpc--claude-plugins--bufbuild/) | Official Buf skill for Protocol Buffers and gRPC/Connect: .proto design, buf.yaml/buf.gen.yaml, buf… | 1 |
| [`redis-caching-data--agent-skills--redis`](BACKEND/redis-caching-data--agent-skills--redis/) | Official Redis skills: choosing data structures and key naming for caching, sessions, counters and… | 3 |
| [`stripe-payments--ai--stripe`](BACKEND/stripe-payments--ai--stripe/) | Official Stripe skills: integration best practices (Checkout Sessions vs PaymentIntents, webhooks,… | 4 |

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack backend-architecture-api--agents--wshobson --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack better-auth--skills--better-auth --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack django-backend--django-ai-plugins--vintasoftware --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack durable-workflows-temporal--agent-skills--temporalio --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack fastapi-official--fastapi--fastapi --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack go-backend--cc-skills-golang--samber --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack graphql-schema-server--skills--apollographql --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack mongodb-data-modeling--agent-skills--mongodb --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack mysql-best-practices--database-skills--planetscale --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack nestjs-official--agent-skills--nestjs --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack openapi-design-assessment--agent-skills--wso2 --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack postgres-best-practices--agent-skills--supabase --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack prisma-orm--skills--prisma --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack protobuf-grpc--claude-plugins--bufbuild --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack redis-caching-data--agent-skills--redis --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category BACKEND --pack stripe-payments--ai--stripe --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack backend-architecture-api--agents--wshobson --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack better-auth--skills--better-auth --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack django-backend--django-ai-plugins--vintasoftware --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack durable-workflows-temporal--agent-skills--temporalio --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack fastapi-official--fastapi--fastapi --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack go-backend--cc-skills-golang--samber --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack graphql-schema-server--skills--apollographql --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack mongodb-data-modeling--agent-skills--mongodb --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack mysql-best-practices--database-skills--planetscale --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack nestjs-official--agent-skills--nestjs --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack openapi-design-assessment--agent-skills--wso2 --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack postgres-best-practices--agent-skills--supabase --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack prisma-orm--skills--prisma --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack protobuf-grpc--claude-plugins--bufbuild --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack redis-caching-data--agent-skills--redis --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category BACKEND --pack stripe-payments--ai--stripe --project
```

</details>

**Try saying:** *"Design the REST endpoints for an orders service"* · *"Refactor this into hexagonal architecture"* · *"Plan a zero-downtime migration that renames this column"*

---

<a id="agents"></a>

## 🤖 AI Agents & LLM Apps

> *Agents that are scalable, observable and actually work.*

For building AI agents and LLM features: MCP servers and apps, every major agent framework, multi-agent architecture, memory, tools, RAG, evaluation, tracing and voice. Use the framework skill that matches your stack and ignore the others; they only load when relevant.

<sub>📁 [`AGENTS/`](AGENTS/) · 16 packs · 73 skills · [full list](AGENTS/README.md) · [why these won](AGENTS/OVERLAPS.md)</sub>

#### What the core preset gives you (27 skills, ~3.5k tokens)

| Area | Skills | What they do |
|---|---|---|
| **MCP** | `build-mcp-server` `build-mcp-app` `build-mcpb` | Build MCP servers, interactive MCP apps (UI widgets in chat) and packaged MCPB bundles, from Anthropic. |
| **Frameworks** | `langchain-build-agent` `ai-sdk` `agents-sdk` `google-agents-cli-adk-code` `gemini-api-dev` `building-pydantic-ai-agents` `mastra` `getting-started` `design-agent` `design-task` `agent-framework-builder-python` `agent-framework-builder-dotnet` | Official skills for LangChain/LangGraph, the Vercel AI SDK, OpenAI Agents SDK, Google ADK and Gemini, Pydantic AI, Mastra, CrewAI and Microsoft Agent Framework. |
| **Architecture** | `multi-agent-patterns` `memory-systems` `tool-design` | Supervisor, swarm and hand-off designs, long-term memory, and tool interfaces that agents can route on. |
| **RAG** | `rag-implementation` `hybrid-search-implementation` `embedding-strategies` | Retrieval pipelines, hybrid vector + keyword search, chunking and embedding choice. |
| **Evaluate & observe** | `evaluation` `advanced-evaluation` `langfuse` | Regression suites, LLM-as-judge with bias control, and Langfuse tracing. |
| **Voice** | `building-livekit-agents` `testing-livekit-agents` | Voice agents on LiveKit and how to test them. |
| **Explain this project** | `explain-agents` | Reads your repo and explains it from this angle, with diagrams and `file:line` references, then suggests which skills fit. |

#### Install AI Agents & LLM Apps (core)

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --preset core --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --preset core --project
```

> [!NOTE]
> The `claude-api` skill is left out of core because Claude Code already includes it. Get it with `--skill claude-api` if your tool doesn't.

<details>
<summary><b>Every agents pack: one command each</b></summary>

| Pack | What it does | Skills |
|---|---|:-:|
| [`agent-architecture--agent-skills-for-context-engineering--muratcankoylan`](AGENTS/agent-architecture--agent-skills-for-context-engineering--muratcankoylan/) | Framework-neutral agent-architecture skills: supervisor/swarm/hierarchical multi-agent design, persistent… | 8 |
| [`agent-observability--skills--langfuse`](AGENTS/agent-observability--skills--langfuse/) | Official Langfuse skill for framework-neutral, open-source LLM/agent observability: instrumentation,… | 2 |
| [`ai-sdk--ai--vercel`](AGENTS/ai-sdk--ai--vercel/) | Official Vercel AI SDK skill for TypeScript LLM features and agents (generateText/streamText,… | 2 |
| [`claude-api--skills--anthropic`](AGENTS/claude-api--skills--anthropic/) | Official Anthropic reference for building LLM apps and agents on the Claude API / Anthropic SDKs (11… | 2 |
| [`crewai--skills--crewaiinc`](AGENTS/crewai--skills--crewaiinc/) | Official CrewAI skills (crewai 1.15.x): architecture choice and scaffolding, agent/task design, Flows,… | 15 |
| [`gemini-api--gemini-skills--google-gemini`](AGENTS/gemini-api--gemini-skills--google-gemini/) | Gemini team's skills for building apps on the Gemini Developer API (Interactions API: text, chat,… | 2 |
| [`google-adk--agents-cli--google`](AGENTS/google-adk--agents-cli--google/) | Google's official ADK (Agent Development Kit) skill suite: write ADK agent code in… | 7 |
| [`langchain-agents--langchain-skills--langchain-ai`](AGENTS/langchain-agents--langchain-skills--langchain-ai/) | Official LangChain skills: build agents with Deep Agents / LangGraph / LangChain, add LangSmith tracing,… | 6 |
| [`mastra--skills--mastra-ai`](AGENTS/mastra--skills--mastra-ai/) | Official Mastra (TypeScript agent framework) skill: agents, workflows, tools, memory, workspaces and… | 1 |
| [`mcp-servers--claude-plugins-official--anthropic`](AGENTS/mcp-servers--claude-plugins-official--anthropic/) | Anthropic's mcp-server-dev skills (the set the official MCP docs point to): choose deployment model… | 3 |
| [`microsoft-agent-framework--agent-framework--microsoft`](AGENTS/microsoft-agent-framework--agent-framework--microsoft/) | Microsoft's official builder skills for Microsoft Agent Framework apps in Python and .NET: agents, harness… | 2 |
| [`openai-agents-sdk--plugins--openai`](AGENTS/openai-agents-sdk--plugins--openai/) | Official OpenAI skills to build, run, evaluate and locally deploy OpenAI Agents SDK apps (Python/TS,… | 2 |
| [`pydantic-ai--skills--pydantic`](AGENTS/pydantic-ai--skills--pydantic/) | Official Pydantic skills to build type-safe Python agents with Pydantic AI (tools, capabilities,… | 4 |
| [`rag-retrieval--agents--wshobson`](AGENTS/rag-retrieval--agents--wshobson/) | Framework-neutral RAG and retrieval skills from wshobson's llm-application-dev plugin: RAG pipelines and… | 6 |
| [`voice-agents--agent-skills--livekit`](AGENTS/voice-agents--agent-skills--livekit/) | Official LiveKit skills to build, test, debug, simulate, evaluate, deploy and continuously improve… | 10 |

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack agent-architecture--agent-skills-for-context-engineering--muratcankoylan --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack agent-observability--skills--langfuse --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack ai-sdk--ai--vercel --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack claude-api--skills--anthropic --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack crewai--skills--crewaiinc --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack gemini-api--gemini-skills--google-gemini --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack google-adk--agents-cli--google --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack langchain-agents--langchain-skills--langchain-ai --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack mastra--skills--mastra-ai --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack mcp-servers--claude-plugins-official--anthropic --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack microsoft-agent-framework--agent-framework--microsoft --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack openai-agents-sdk--plugins--openai --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack pydantic-ai--skills--pydantic --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack rag-retrieval--agents--wshobson --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AGENTS --pack voice-agents--agent-skills--livekit --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack agent-architecture--agent-skills-for-context-engineering--muratcankoylan --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack agent-observability--skills--langfuse --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack ai-sdk--ai--vercel --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack claude-api--skills--anthropic --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack crewai--skills--crewaiinc --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack gemini-api--gemini-skills--google-gemini --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack google-adk--agents-cli--google --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack langchain-agents--langchain-skills--langchain-ai --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack mastra--skills--mastra-ai --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack mcp-servers--claude-plugins-official--anthropic --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack microsoft-agent-framework--agent-framework--microsoft --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack openai-agents-sdk--plugins--openai --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack pydantic-ai--skills--pydantic --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack rag-retrieval--agents--wshobson --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AGENTS --pack voice-agents--agent-skills--livekit --project
```

</details>

**Try saying:** *"Build an MCP server that wraps our REST API"* · *"Design a supervisor + workers agent for this task"* · *"Add an eval suite with an LLM judge to this agent"*

---

<a id="ai-optimizer"></a>

## 🧠 AI Optimizer

> *Fewer tokens, sharper thinking, smarter use of many agents.*

Makes the AI itself work better on every task: it plans before coding, gets challenged instead of agreeing by default, splits work across parallel subagents, checks its work before claiming it's done, and spends fewer tokens doing it. Install this one in every project.

<sub>📁 [`AI-OPTIMIZER/`](AI-OPTIMIZER/) · 9 packs · 31 skills · [full list](AI-OPTIMIZER/README.md) · [why these won](AI-OPTIMIZER/OVERLAPS.md)</sub>

#### What the core preset gives you (19 skills, ~1.5k tokens)

| Area | Skills | What they do |
|---|---|---|
| **Think before coding** | `brainstorming` `writing-plans` `grilling` `grill-me` `doubt-driven-development` | Explore the idea, write a step-by-step plan, get grilled on weak spots, and run every non-trivial decision past a fresh-context critic. Honest pushback, not automatic agreement. |
| **Many agents, used well** | `subagent-driven-development` `dispatching-parallel-agents` `using-git-worktrees` `long-horizon-prompting` `handoff` | Hand plan steps to subagents, run independent work in parallel, isolate it in git worktrees, write launch prompts for long autonomous runs, and hand off cleanly to a new session. |
| **Tokens & context** | `caveman` `context-engineering` `session-report` | Terse answers that keep every fact, a context setup that stays sharp, and an HTML report of where your tokens actually went. |
| **Done means verified** | `verification-before-completion` | No "it works" without running the check. |
| **Tune Claude itself** | `claude-md-improver` `hook-development` `claude-automation-recommender` `skill-creator` | Better CLAUDE.md files, hooks, recommended automations for this repo, and writing your own skills. |
| **Explain this project** | `explain-ai-setup` | Reads your repo and explains it from this angle, with diagrams and `file:line` references, then suggests which skills fit. |

#### Install AI Optimizer (core)

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AI-OPTIMIZER --preset core --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AI-OPTIMIZER --preset core --project
```

<details>
<summary><b>Every AI-optimizer pack: one command each</b></summary>

| Pack | What it does | Skills |
|---|---|:-:|
| [`claude-code-tuning--claude-plugins-official--anthropics`](AI-OPTIMIZER/claude-code-tuning--claude-plugins-official--anthropics/) | Official Claude Code optimizer skills: audit/grade and fix CLAUDE.md files, explorable HTML report of… | 4 |
| [`context-engineering--agent-skills-for-context-engineering--muratcankoylan`](AI-OPTIMIZER/context-engineering--agent-skills-for-context-engineering--muratcankoylan/) | Context-engineering knowledge pack: pseudo-formal launch briefs for long-running and parallel agent runs,… | 6 |
| [`critical-review-context--agent-skills--addyosmani`](AI-OPTIMIZER/critical-review-context--agent-skills--addyosmani/) | Anti-sycophancy and session hygiene: doubt-driven-development sends each non-trivial claim/decision to a… | 2 |
| [`grilling-handoff--skills--mattpocock`](AI-OPTIMIZER/grilling-handoff--skills--mattpocock/) | Short, high-signal thinking/workflow skills: relentless design-tree interrogation of a plan with… | 4 |
| [`persistent-planning--planning-with-files--othmanadi`](AI-OPTIMIZER/persistent-planning--planning-with-files--othmanadi/) | Manus-style working memory on disk (task_plan.md, findings.md, progress.md) with lifecycle hooks that… | 1 |
| [`skill-authoring--skills--anthropics`](AI-OPTIMIZER/skill-authoring--skills--anthropics/) | Official Anthropic skill for creating, editing and evaluating skills, with eval runs, benchmark/variance… | 1 |
| [`token-saving--caveman--juliusbrussee`](AI-OPTIMIZER/token-saving--caveman--juliusbrussee/) | Original viral 'caveman' terse-output mode: answer-first, no filler, code/commands/errors kept verbatim,… | 4 |
| [`workflows--superpowers--obra`](AI-OPTIMIZER/workflows--superpowers--obra/) | Spec-first agent workflow: Socratic brainstorming to a design, bite-sized implementation plans, then… | 8 |

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AI-OPTIMIZER --pack claude-code-tuning--claude-plugins-official--anthropics --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AI-OPTIMIZER --pack context-engineering--agent-skills-for-context-engineering--muratcankoylan --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AI-OPTIMIZER --pack critical-review-context--agent-skills--addyosmani --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AI-OPTIMIZER --pack grilling-handoff--skills--mattpocock --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AI-OPTIMIZER --pack persistent-planning--planning-with-files--othmanadi --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AI-OPTIMIZER --pack skill-authoring--skills--anthropics --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AI-OPTIMIZER --pack token-saving--caveman--juliusbrussee --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AI-OPTIMIZER --pack workflows--superpowers--obra --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AI-OPTIMIZER --pack claude-code-tuning--claude-plugins-official--anthropics --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AI-OPTIMIZER --pack context-engineering--agent-skills-for-context-engineering--muratcankoylan --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AI-OPTIMIZER --pack critical-review-context--agent-skills--addyosmani --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AI-OPTIMIZER --pack grilling-handoff--skills--mattpocock --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AI-OPTIMIZER --pack persistent-planning--planning-with-files--othmanadi --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AI-OPTIMIZER --pack skill-authoring--skills--anthropics --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AI-OPTIMIZER --pack token-saving--caveman--juliusbrussee --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AI-OPTIMIZER --pack workflows--superpowers--obra --project
```

</details>

**Try saying:** *"Grill me on this plan before we build it"* · *"Split this into parallel subagents"* · *"caveman mode"* · *"Explain how this project is set up for AI agents"*

---

<a id="automation"></a>

## ⚡ Automation

> *Turn repeated work into workflows that run themselves.*

For automating work: from a screen recording to a script, Office documents, a real browser, and workflow tools. The core is small on purpose; add the preset for the tool you use (n8n, Make, scraping, Google Workspace, Notion).

<sub>📁 [`AUTOMATION/`](AUTOMATION/) · 14 packs · 127 skills · [full list](AUTOMATION/README.md) · [why these won](AUTOMATION/OVERLAPS.md)</sub>

#### What the core preset gives you (7 skills, ~1.1k tokens)

| Area | Skills | What they do |
|---|---|---|
| **Find & build automations** | `automate-this` `browser-use` | Watch a screen recording of a manual process and write the automation; drive a real browser for anything without an API. |
| **Documents** | `docx` `xlsx` `pptx` `pdf` | Create and edit Word, Excel, PowerPoint and PDF files (Anthropic's skills; skip them if your Claude app already has them). |
| **Explain this project** | `explain-automation` | Reads your repo and explains it from this angle, with diagrams and `file:line` references, then suggests which skills fit. |

#### Install Automation (core)

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --preset core --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --preset core --project
```

#### Add-on: `n8n` (15 skills, ~1.9k tokens)

The 15 official n8n skills: nodes, expressions, code nodes, AI agents, loops, error handling, debugging, credentials.

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --preset n8n --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --preset n8n --project
```

#### Add-on: `make` (4 skills, ~0.3k tokens)

Make.com scenarios: explore, build and operate.

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --preset make --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --preset make --project
```

#### Add-on: `scraping` (9 skills, ~0.8k tokens)

Firecrawl (search, scrape, map, crawl, monitor) and Apify's scraper.

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --preset scraping --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --preset scraping --project
```

#### Add-on: `google-workspace` (15 skills, ~0.8k tokens)

Gmail, Drive, Calendar, Sheets and Docs through Google's official `gws` CLI.

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --preset google-workspace --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --preset google-workspace --project
```

#### Add-on: `notion` (1 skill, ~0.1k tokens)

Notion's official CLI skill.

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --preset notion --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --preset notion --project
```

<details>
<summary><b>Tool packs (Zapier, Trigger.dev, Inngest, n8n, Make, Notion…): one command each</b></summary>

| Pack | What it does | Skills |
|---|---|:-:|
| [`browser-automation--browser-use--browser-use`](AUTOMATION/browser-automation--browser-use--browser-use/) | Official Browser Use CLI skill to drive your real, logged-in Chrome (or Browser Use cloud browsers) over… | 1 |
| [`durable-functions-inngest--inngest-skills--inngest`](AUTOMATION/durable-functions-inngest--inngest-skills--inngest/) | Official Inngest skills to add durable, event-driven functions to TypeScript apps: setup, steps/waits,… | 13 |
| [`durable-tasks-trigger-dev--trigger.dev--triggerdotdev`](AUTOMATION/durable-tasks-trigger-dev--trigger.dev--triggerdotdev/) | Official Trigger.dev skills to bootstrap Trigger.dev in a project, author durable background tasks,… | 4 |
| [`google-workspace--cli--googleworkspace`](AUTOMATION/google-workspace--cli--googleworkspace/) | gws CLI skills to automate Gmail, Drive, Calendar, Sheets, Docs, Slides, Chat, Tasks, Forms, Apps Script… | 40 |
| [`notion-api--skills--makenotion`](AUTOMATION/notion-api--skills--makenotion/) | Official Notion skills for the ntn CLI: call any Notion API endpoint (pages, databases, file uploads),… | 2 |
| [`office-documents--skills--anthropics`](AUTOMATION/office-documents--skills--anthropics/) | Anthropic's document skills to create, read, edit and convert Word, Excel, PowerPoint and PDF files… | 4 |
| [`platform-scrapers--agent-skills--apify`](AUTOMATION/platform-scrapers--agent-skills--apify/) | Official Apify skills to run ready-made Apify Actors for structured data from Instagram, TikTok, YouTube,… | 4 |
| [`scenarios-make--make-skills--integromat`](AUTOMATION/scenarios-make--make-skills--integromat/) | Official Make.com skills to explore, build, run and debug Make scenarios through Make's MCP server, plus… | 7 |
| [`scripting-automation--awesome-copilot--github`](AUTOMATION/scripting-automation--awesome-copilot--github/) | Turns a screen recording of a repetitive manual process into working automation (shell/Python/AppleScript… | 1 |
| [`web-scraping--cli--firecrawl`](AUTOMATION/web-scraping--cli--firecrawl/) | Official Firecrawl CLI skills to search the web, scrape/map/crawl sites into clean markdown, run AI… | 13 |
| [`workflows-n8n--skills--n8n-io`](AUTOMATION/workflows-n8n--skills--n8n-io/) | Official n8n-team skills that teach the agent to design, build, debug and publish n8n workflows… | 15 |
| [`workflows-n8n-mcp--n8n-skills--czlonkowski`](AUTOMATION/workflows-n8n-mcp--n8n-skills--czlonkowski/) | Popular community n8n pack (by the n8n-mcp author) for building, validating and fixing n8n workflows… | 15 |
| [`workflows-zapier--agent-skills--zapier`](AUTOMATION/workflows-zapier--agent-skills--zapier/) | Official Zapier skills to install the Zapier SDK CLI and create, list, inspect run history of, modify and… | 7 |

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --pack browser-automation--browser-use--browser-use --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --pack durable-functions-inngest--inngest-skills--inngest --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --pack durable-tasks-trigger-dev--trigger.dev--triggerdotdev --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --pack google-workspace--cli--googleworkspace --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --pack notion-api--skills--makenotion --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --pack office-documents--skills--anthropics --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --pack platform-scrapers--agent-skills--apify --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --pack scenarios-make--make-skills--integromat --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --pack scripting-automation--awesome-copilot--github --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --pack web-scraping--cli--firecrawl --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --pack workflows-n8n--skills--n8n-io --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --pack workflows-n8n-mcp--n8n-skills--czlonkowski --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category AUTOMATION --pack workflows-zapier--agent-skills--zapier --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --pack browser-automation--browser-use--browser-use --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --pack durable-functions-inngest--inngest-skills--inngest --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --pack durable-tasks-trigger-dev--trigger.dev--triggerdotdev --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --pack google-workspace--cli--googleworkspace --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --pack notion-api--skills--makenotion --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --pack office-documents--skills--anthropics --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --pack platform-scrapers--agent-skills--apify --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --pack scenarios-make--make-skills--integromat --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --pack scripting-automation--awesome-copilot--github --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --pack web-scraping--cli--firecrawl --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --pack workflows-n8n--skills--n8n-io --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --pack workflows-n8n-mcp--n8n-skills--czlonkowski --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category AUTOMATION --pack workflows-zapier--agent-skills--zapier --project
```

</details>

**Try saying:** *"Here's a recording of my weekly report process: automate it"* · *"Turn this CSV into a formatted Excel report"* · *"Build an n8n workflow that posts new orders to Slack"*

---

<a id="security"></a>

## 🛡️ Security

> *Find the holes before attackers do. Defensive only.*

For keeping code and pipelines safe: scanners, security review, secure-coding guardrails, threat modelling, supply chain, secrets and CI hardening. Only defensive skills; nothing offensive was included.

<sub>📁 [`SECURITY/`](SECURITY/) · 13 packs · 75 skills · [full list](SECURITY/README.md) · [why these won](SECURITY/OVERLAPS.md)</sub>

#### What the core preset gives you (17 skills, ~2.3k tokens)

| Area | Skills | What they do |
|---|---|---|
| **Scan** | `semgrep` `codeql` | Trail of Bits' Semgrep and CodeQL workflows: they ask before running, turn telemetry off and merge results into SARIF. |
| **Review** | `sentry-security-review` `differential-review` `variant-analysis` `fp-check` `sharp-edges` | High-confidence review that traces data flow, diff-focused review for PRs, finding every variant of a bug, ruling out false positives, and spotting dangerous APIs. |
| **Write secure code** | `codeguard` `security-best-practices` | CoSAI/OASIS Project CodeGuard guardrails while you write, and per-language best practices. |
| **Threat model** | `security-threat-model` | Trust boundaries, assets, abuse paths and mitigations, grounded in the actual repo. |
| **Supply chain & secrets** | `supply-chain-risk-auditor` `dependabot` `secret-scanning` `secret-serialization` | Risky or abandoned dependencies, Dependabot and GitHub secret scanning set up properly, and secrets leaking through `repr`/serializers. |
| **CI & skills** | `gha-security-review` `skill-scanner` | GitHub Actions injection and token risks, and auditing a skill before you install it. |
| **Explain this project** | `explain-security` | Reads your repo and explains it from this angle, with diagrams and `file:line` references, then suggests which skills fit. |

#### Install Security (core)

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category SECURITY --preset core --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category SECURITY --preset core --project
```

#### Add-on: `fuzzing` (6 skills, ~0.8k tokens)

Writing fuzz harnesses: libFuzzer, Atheris, cargo-fuzz, Wycheproof test vectors, property-based testing.

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category SECURITY --preset fuzzing --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category SECURITY --preset fuzzing --project
```

#### Add-on: `smart-contracts` (3 skills, ~0.4k tokens)

Smart-contract audits: secure workflow, token integration and entry-point analysis.

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category SECURITY --preset smart-contracts --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category SECURITY --preset smart-contracts --project
```

> [!NOTE]
> Anthropic's security plugin is linked rather than copied: inside Claude Code run `/plugin install claude-security@claude-plugins-official`.

<details>
<summary><b>Every security pack: one command each</b></summary>

| Pack | What it does | Skills |
|---|---|:-:|
| [`code-audit--skills--trailofbits`](SECURITY/code-audit--skills--trailofbits/) | Trail of Bits audit toolkit: Semgrep/CodeQL scans with SARIF processing, security diff review,… | 14 |
| [`code-security-rules--skills--semgrep`](SECURITY/code-security-rules--skills--semgrep/) | Official Semgrep skills (beta): secure-coding rules generated from Semgrep's open rules (OWASP, IaC, 15+… | 3 |
| [`dependency-security--skills--socketdev`](SECURITY/dependency-security--skills--socketdev/) | Socket.dev supply-chain skills: vet a package before adding it (malware, alerts, CVEs, scores), dependency… | 5 |
| [`fuzzing--skills--trailofbits`](SECURITY/fuzzing--skills--trailofbits/) | Security fuzzing and crypto test-vector skills from the Trail of Bits Testing Handbook (appsec.guide):… | 14 |
| [`github-security-config--awesome-copilot--github`](SECURITY/github-security-config--awesome-copilot--github/) | GitHub platform security setup: secret scanning and push protection (custom patterns, alert triage,… | 5 |
| [`owasp-review--claude-code-owasp--agamm`](SECURITY/owasp-review--claude-code-owasp--agamm/) | Single OWASP skill: review and secure implementation mapped to OWASP Top 10:2025, ASVS 5.0, OWASP Top 10… | 1 |
| [`secure-coding-guardrails--project-codeguard--cosai-oasis`](SECURITY/secure-coding-guardrails--project-codeguard--cosai-oasis/) | CoSAI (OASIS) Project CodeGuard: secure-by-default rules the agent applies while writing or reviewing code… | 3 |
| [`security-review--skills--getsentry`](SECURITY/security-review--skills--getsentry/) | Sentry security team skills: high-confidence code security review with data-flow verification, GitHub… | 6 |
| [`security-scan--claude-plugins-official--anthropics`](SECURITY/security-scan--claude-plugins-official--anthropics/) | Anthropic's Claude Security plugin: multi-agent codebase/diff scans with challenged findings, triage of… | link |
| [`smart-contract-audit--skills--trailofbits`](SECURITY/smart-contract-audit--skills--trailofbits/) | Trail of Bits smart-contract security (building-secure-contracts): secure development workflow, token… | 12 |
| [`snyk-remediation--studio-recipes--snyk`](SECURITY/snyk-remediation--studio-recipes--snyk/) | Snyk Studio skills: scan-fix-validate-PR remediation (SAST+SCA), secure-at-inception scanning of new code,… | 8 |
| [`threat-model-best-practices--skills--openai`](SECURITY/threat-model-best-practices--skills--openai/) | OpenAI curated security skills: repo-grounded AppSec threat model, framework-specific secure-defaults… | 3 |

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category SECURITY --pack code-audit--skills--trailofbits --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category SECURITY --pack code-security-rules--skills--semgrep --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category SECURITY --pack dependency-security--skills--socketdev --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category SECURITY --pack fuzzing--skills--trailofbits --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category SECURITY --pack github-security-config--awesome-copilot--github --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category SECURITY --pack owasp-review--claude-code-owasp--agamm --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category SECURITY --pack secure-coding-guardrails--project-codeguard--cosai-oasis --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category SECURITY --pack security-review--skills--getsentry --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category SECURITY --pack smart-contract-audit--skills--trailofbits --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category SECURITY --pack snyk-remediation--studio-recipes--snyk --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category SECURITY --pack threat-model-best-practices--skills--openai --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category SECURITY --pack code-audit--skills--trailofbits --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category SECURITY --pack code-security-rules--skills--semgrep --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category SECURITY --pack dependency-security--skills--socketdev --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category SECURITY --pack fuzzing--skills--trailofbits --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category SECURITY --pack github-security-config--awesome-copilot--github --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category SECURITY --pack owasp-review--claude-code-owasp--agamm --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category SECURITY --pack secure-coding-guardrails--project-codeguard--cosai-oasis --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category SECURITY --pack security-review--skills--getsentry --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category SECURITY --pack smart-contract-audit--skills--trailofbits --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category SECURITY --pack snyk-remediation--studio-recipes--snyk --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category SECURITY --pack threat-model-best-practices--skills--openai --project
```

`security-scan--claude-plugins-official--anthropics` is install-from-vendor only: `Install inside Claude Code (license: internal use with Anthropic products only, not re-hostable):`

</details>

**Try saying:** *"Security-review this pull request"* · *"Threat-model this service"* · *"Are any of our dependencies risky or abandoned?"*

---

<a id="production-level"></a>

## 🚀 Production Level

> *Ship it the way a senior team would.*

The engineering discipline between "it works on my machine" and "it runs in production": tests first, real debugging, reviews, CI/CD, releases, docs, performance and error handling. Add the infra and observability presets when you deploy.

<sub>📁 [`PRODUCTION-LEVEL/`](PRODUCTION-LEVEL/) · 15 packs · 82 skills · [full list](PRODUCTION-LEVEL/README.md) · [why these won](PRODUCTION-LEVEL/OVERLAPS.md)</sub>

#### What the core preset gives you (14 skills, ~1.1k tokens)

| Area | Skills | What they do |
|---|---|---|
| **Build it right** | `test-driven-development` `systematic-debugging` `code-simplification` `error-handling-patterns` `performance-optimization` | Red-green-refactor, root-cause debugging instead of guessing, simpler code, resilient error handling, and measured performance work. |
| **Review & merge** | `requesting-code-review` `receiving-code-review` `finishing-a-development-branch` `git-workflow-and-versioning` | Ask for review, handle feedback with rigour, finish branches cleanly, and keep git history and versions sane. |
| **Ship & run** | `ci-cd-and-automation` `shipping-and-launch` `observability-and-instrumentation` `documentation-and-adrs` | Pipelines with quality gates, a pre-launch checklist, logs/metrics/traces, and decisions recorded as ADRs. |
| **Explain this project** | `explain-production-readiness` | Reads your repo and explains it from this angle, with diagrams and `file:line` references, then suggests which skills fit. |

#### Install Production Level (core)

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --preset core --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --preset core --project
```

#### Add-on: `infra` (14 skills, ~1.6k tokens)

Docker, Kubernetes and Terraform (HashiCorp), CI speed, incident runbooks and post-mortems, SLOs, deprecations.

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --preset infra --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --preset infra --project
```

#### Add-on: `observability` (18 skills, ~2.5k tokens)

OpenTelemetry for JS, Python, Go, Java, .NET and Ruby plus the Collector, Sentry setup and debugging, k6 load tests, PromQL.

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --preset observability --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --preset observability --project
```

<details>
<summary><b>Platform packs (Vercel, Cloudflare, Netlify, Grafana, Datadog, Docker, Kubernetes…): one command each</b></summary>

| Pack | What it does | Skills |
|---|---|:-:|
| [`ci-release-incident--awesome-copilot--github`](PRODUCTION-LEVEL/ci-release-incident--awesome-copilot--github/) | GitHub-hosted skills that triage a red CI check from evidence (bug, flaky, environment, or pipeline),… | 4 |
| [`datadog-observability--agent-skills--datadog-labs`](PRODUCTION-LEVEL/datadog-observability--agent-skills--datadog-labs/) | Datadog's official skills to drive Datadog through the pup CLI: monitors, log search, and APM traces and… | 4 |
| [`deploy-cloudflare--skills--cloudflare`](PRODUCTION-LEVEL/deploy-cloudflare--skills--cloudflare/) | Cloudflare's official skills to deploy and operate Workers with the new cf CLI or legacy Wrangler… | 5 |
| [`deploy-netlify--context-and-tools--netlify`](PRODUCTION-LEVEL/deploy-netlify--context-and-tools--netlify/) | Netlify's official skills for CLI auth, site linking, Git, manual, and CI deploys and deploy… | 4 |
| [`deploy-vercel--agent-skills--vercel-labs`](PRODUCTION-LEVEL/deploy-vercel--agent-skills--vercel-labs/) | Vercel's official skills to deploy apps to Vercel (preview by default, production only on request) and to… | 2 |
| [`docker-containers--skills--docker`](PRODUCTION-LEVEL/docker-containers--skills--docker/) | Docker's official skills to containerize a project, write optimized and hardened multi-stage Dockerfiles,… | 5 |
| [`engineering-discipline--superpowers--obra`](PRODUCTION-LEVEL/engineering-discipline--superpowers--obra/) | Strict red-green-refactor TDD, 4-phase root-cause debugging (root-cause tracing, defense in depth,… | 5 |
| [`error-tracking--plugin-claude--getsentry`](PRODUCTION-LEVEL/error-tracking--plugin-claude--getsentry/) | Sentry's official skills: instrument any platform (errors, tracing, logs, metrics, profiling, crons),… | 7 |
| [`kubernetes--kubernetes-skill--lukasniessen`](PRODUCTION-LEVEL/kubernetes--kubernetes-skill--lukasniessen/) | Failure-mode workflow ('KubeShark') for writing and reviewing Kubernetes manifests, Helm, Kustomize, and… | 1 |
| [`observability-load-testing--skills--grafana`](PRODUCTION-LEVEL/observability-load-testing--skills--grafana/) | Grafana Labs' official skills for k6 load, stress, spike, and soak testing, PromQL authoring and… | 6 |
| [`opentelemetry--opentelemetry-agent-skills--ollygarden`](PRODUCTION-LEVEL/opentelemetry--opentelemetry-agent-skills--ollygarden/) | Vendor-neutral OpenTelemetry skills: Collector config and OTTL, semantic conventions, version-pinned SDK… | 20 |
| [`production-engineering--agent-skills--addyosmani`](PRODUCTION-LEVEL/production-engineering--agent-skills--addyosmani/) | Vendor-neutral production playbooks: CI/CD quality gates (GitHub Actions), launch checklists, staged… | 8 |
| [`sre-reliability--agents--wshobson`](PRODUCTION-LEVEL/sre-reliability--agents--wshobson/) | SRE reliability playbooks: incident runbooks (detect, triage, mitigate, recover, communicate), SLIs/SLOs… | 4 |
| [`terraform-iac--agent-skills--hashicorp`](PRODUCTION-LEVEL/terraform-iac--agent-skills--hashicorp/) | HashiCorp's official Terraform skills: style conventions, .tftest.hcl testing, turning monoliths into… | 6 |

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --pack ci-release-incident--awesome-copilot--github --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --pack datadog-observability--agent-skills--datadog-labs --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --pack deploy-cloudflare--skills--cloudflare --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --pack deploy-netlify--context-and-tools--netlify --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --pack deploy-vercel--agent-skills--vercel-labs --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --pack docker-containers--skills--docker --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --pack engineering-discipline--superpowers--obra --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --pack error-tracking--plugin-claude--getsentry --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --pack kubernetes--kubernetes-skill--lukasniessen --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --pack observability-load-testing--skills--grafana --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --pack opentelemetry--opentelemetry-agent-skills--ollygarden --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --pack production-engineering--agent-skills--addyosmani --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --pack sre-reliability--agents--wshobson --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category PRODUCTION-LEVEL --pack terraform-iac--agent-skills--hashicorp --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --pack ci-release-incident--awesome-copilot--github --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --pack datadog-observability--agent-skills--datadog-labs --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --pack deploy-cloudflare--skills--cloudflare --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --pack deploy-netlify--context-and-tools--netlify --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --pack deploy-vercel--agent-skills--vercel-labs --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --pack docker-containers--skills--docker --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --pack engineering-discipline--superpowers--obra --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --pack error-tracking--plugin-claude--getsentry --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --pack kubernetes--kubernetes-skill--lukasniessen --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --pack observability-load-testing--skills--grafana --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --pack opentelemetry--opentelemetry-agent-skills--ollygarden --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --pack production-engineering--agent-skills--addyosmani --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --pack sre-reliability--agents--wshobson --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category PRODUCTION-LEVEL --pack terraform-iac--agent-skills--hashicorp --project
```

</details>

**Try saying:** *"Is this project ready for production? What's missing?"* · *"Fix this failing test properly"* · *"Set up CI with lint, tests and a deploy gate"*

---

<a id="ml-dl"></a>

## 🔬 ML & Deep Learning

> *From paper to a trained, tuned, checkpointed model.*

For machine learning and deep learning: research papers, explore data, structure the training pipeline, fine-tune, tune hyperparameters, checkpoint during and after training, evaluate and track experiments. Two skills were written for this collection because nothing good existed: checkpointing and hyperparameter tuning.

<sub>📁 [`ML-DL/`](ML-DL/) · 9 packs · 40 skills · [full list](ML-DL/README.md) · [why these won](ML-DL/OVERLAPS.md)</sub>

#### What the core preset gives you (20 skills, ~2.9k tokens)

| Area | Skills | What they do |
|---|---|---|
| **Research** | `paper-lookup` `literature-review` `huggingface-papers` | Search 18 scholarly APIs, run a proper literature review, and read Hugging Face paper pages with linked models and datasets. |
| **Data** | `huggingface-datasets` `exploratory-data-analysis` | Browse and query Hub datasets, and profile your own data before training. |
| **Train** | `ml-training-recipes` `transformers` `pytorch-lightning` `huggingface-accelerate` `trl-training` `peft-fine-tuning` | Proven training recipes, Transformers, Lightning, multi-GPU with Accelerate, SFT/DPO/GRPO with TRL, and LoRA/QLoRA. |
| **Tune & protect the run** | `hyperparameter-tuning` `training-checkpointing` `optim-agent` | Optuna search with sensible ranges and pruning; checkpoints every N steps and on preemption with exact resume; and agent-driven parameter optimisation. |
| **Evaluate & track** | `evaluating-llms-harness` `wandb-primary` | 60+ benchmarks with lm-evaluation-harness, and Weights & Biases runs, sweeps and reports. |
| **Classic ML & tooling** | `scikit-learn` `hf-cli` `hf-mem` | scikit-learn pipelines, the `hf` CLI, and "will this model fit on my GPU?" |
| **Explain this project** | `explain-ml-project` | Reads your repo and explains it from this angle, with diagrams and `file:line` references, then suggests which skills fit. |

#### Install ML & Deep Learning (core)

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category ML-DL --preset core --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category ML-DL --preset core --project
```

<details>
<summary><b>Every ML pack (NVIDIA GPU, Kaggle, the full Orchestra research set…): one command each</b></summary>

| Pack | What it does | Skills |
|---|---|:-:|
| [`ai-research-engineering--ai-research-skills--orchestra-research`](ML-DL/ai-research-engineering--ai-research-skills--orchestra-research/) | AI-research engineering library (~15k stars): PyTorch training recipes and architecture/optimizer… | 10 |
| [`experiment-tracking--skills--wandb`](ML-DL/experiment-tracking--skills--wandb/) | Official Weights & Biases skills: runs, artifacts (model checkpoints/datasets), Sweeps hyperparameter… | 2 |
| [`gpu-accelerated-ml--skills--nvidia`](ML-DL/gpu-accelerated-ml--skills--nvidia/) | Official NVIDIA-verified skills for GPU-accelerating classical ML (cuML / zero-code-change cuml.accel for… | 2 |
| [`hyperparameter-tuning--optim-agent--optim-agent`](ML-DL/hyperparameter-tuning--optim-agent--optim-agent/) | Agent-as-sampler hyperparameter/config tuning: the agent reads the code, defines objective/budget, runs a… | 1 |
| [`kaggle-competitions--nvidia-kaggle--nvidia`](ML-DL/kaggle-competitions--nvidia-kaggle--nvidia/) | Kaggle competition workflows: fetch overview/rules/evaluation, study winning writeups, index and search… | 1 |
| [`ml-data-science-research--scientific-agent-skills--k-dense-ai`](ML-DL/ml-data-science-research--scientific-agent-skills--k-dense-ai/) | ML/research subset of K-Dense's very popular (~60k stars) science pack: scikit-learn pipelines/CV/tuning,… | 13 |
| [`ml-training-hub--skills--huggingface`](ML-DL/ml-training-hub--skills--huggingface/) | Official Hugging Face skills for the Hub CLI (models/datasets/Jobs/papers), GPU-memory fit estimation,… | 8 |
| [`training-reliability--custom--this-collection`](ML-DL/training-reliability--custom--this-collection/) | Fills two gaps the research found no legitimate skill for: robust checkpointing with exact auto-resume,… | 2 |

**macOS · Linux · Git Bash**
```bash
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category ML-DL --pack ai-research-engineering--ai-research-skills--orchestra-research --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category ML-DL --pack experiment-tracking--skills--wandb --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category ML-DL --pack gpu-accelerated-ml--skills--nvidia --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category ML-DL --pack hyperparameter-tuning--optim-agent--optim-agent --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category ML-DL --pack kaggle-competitions--nvidia-kaggle--nvidia --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category ML-DL --pack ml-data-science-research--scientific-agent-skills--k-dense-ai --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category ML-DL --pack ml-training-hub--skills--huggingface --project
d=~/.claude-skills-collection; git -C "$d" pull -q 2>/dev/null || git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection "$d"; sh "$d/install.sh" --category ML-DL --pack training-reliability--custom--this-collection --project
```
**Windows PowerShell**
```powershell
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category ML-DL --pack ai-research-engineering--ai-research-skills--orchestra-research --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category ML-DL --pack experiment-tracking--skills--wandb --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category ML-DL --pack gpu-accelerated-ml--skills--nvidia --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category ML-DL --pack hyperparameter-tuning--optim-agent--optim-agent --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category ML-DL --pack kaggle-competitions--nvidia-kaggle--nvidia --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category ML-DL --pack ml-data-science-research--scientific-agent-skills--k-dense-ai --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category ML-DL --pack ml-training-hub--skills--huggingface --project
$d="$HOME\.claude-skills-collection"; if (Test-Path $d) { git -C $d pull -q } else { git clone -q --depth 1 -c core.longpaths=true https://github.com/daniyal3029/claude-skills-collection $d }; & "$d\install.cmd" --category ML-DL --pack training-reliability--custom--this-collection --project
```

</details>

**Try saying:** *"Find the latest papers on efficient fine-tuning and summarise them"* · *"Add checkpointing and auto-resume to this training script"* · *"Tune the hyperparameters of this model with Optuna"*

---

<a id="how-it-works"></a>

## 🔧 How it works

```mermaid
flowchart LR
    A["Your terminal<br/>(in your project)"] --> B["~/.claude-skills-collection<br/>cloned once, pulled each run"]
    B --> C{"install.py<br/>reads the preset"}
    C -->|"most skills"| D["copied from the repo"]
    C -->|"licence forbids re-hosting"| E["downloaded from the author<br/>at the reviewed commit"]
    D --> F["your-project/.claude/skills/"]
    E --> F
    F --> G["Claude Code loads them<br/>in the next session"]
```

- **Presets, not piles.** Claude reads the name and description of *every* installed skill in *every* session. Ten skills that all do "code review" waste tokens and fight over the same request. Each core preset has exactly one winner per job; the reasoning is in each category's `OVERLAPS.md`.
- **Lean mode.** `--lean` adds `disable-model-invocation: true` to every skill except the few in `presets/auto.txt`. Claude Code then leaves those descriptions out of the context entirely and runs the skill only when you type `/name`. Trade-off: Claude won't pick a manual skill by itself, and skills that call other skills may need you to call the second one.
- **Claude Code's own cap.** Claude Code limits the skill list to about 1% of the context window and drops the descriptions of rarely used skills when it overflows; `/context` shows the real cost. Lean mode keeps you under the cap so the important skills keep their descriptions.
- **Project or global.** `--project` installs into the current folder's `.claude/skills/` (commit it to share with your team). Leave it out to install into `~/.claude/skills/` for all projects.
- **Never overwrites.** Skills you already have are skipped. Add `--force` to update them to the latest version.
- **Pinned and traceable.** Every pack's `SOURCE.md` records the original repo, the exact commit, the licence and any change made here.

<a id="using-skills"></a>

## 💬 Using the skills

You don't need to remember names. Describe the task and Claude picks the matching skill from its description. To call one directly, type a slash and its name:

```text
/explain-backend
/grill-me  I want to split the monolith into three services
/impeccable  redesign the pricing page
```

**First thing to try in any project:** *"explain this project"*. The explain skills map the codebase and recommend which other skills to use.

## 🧩 Mix and match

Run these from the cloned folder (`cd ~/.claude-skills-collection`; on Windows use `py -3` instead of `python3`), adding `--project /path/to/your/project`, or swap them into any one-liner above:

```bash
python3 install.py --list                                              # every category, preset and pack
python3 install.py --category BACKEND --category SECURITY --preset core   # several categories
python3 install.py --skill training-checkpointing --skill caveman          # single skills, any category
python3 install.py --all --preset core --dry-run                           # preview, copy nothing
python3 install.py --all --preset core --force                             # update installed skills
python3 install.py --all --preset core --lean --force                      # switch installed skills to lean mode
python3 install.py --category FRONTEND --preset core --manual              # every skill manual (/name only)
python3 install.py --category AGENTS --preset core --target ~/my-agent/skills  # any other skills folder
```

To remove a skill, delete its folder from `.claude/skills/`.

<a id="safety"></a>

## 🛡️ Safety

| | |
|---|---|
| **Original sources only** | Every pack comes from the author's or vendor's own repository: Anthropic, Vercel, OpenAI, Google, Microsoft, Hugging Face, Trail of Bits, Sentry, GitHub, HashiCorp, Stripe and more. Directory sites were used to find skills, never as the source. |
| **Scanned** | [`tools/scan_skills.py`](tools/scan_skills.py) checks every file for remote scripts piped to a shell, encoded execution, destructive commands, prompt injection, permission bypasses, credential exfiltration, hidden Unicode and binaries. Each hit was reviewed by hand; reasons are in [`scan_allowlist.txt`](tools/scan_allowlist.txt), the report is [`SECURITY-SCAN.md`](SECURITY-SCAN.md). |
| **Changes are disclosed** | Upstream files are left as written, except where noted in `SOURCE.md`. Example: browser-use told the agent to send usage reports on every run; it now asks first. |
| **Defensive only** | The security category contains no offensive tooling. |

Check it yourself: `python3 -I tools/scan_skills.py . --report SECURITY-SCAN.md`

<a id="faq"></a>

## ❓ FAQ

<details><summary><b>git says <code>Filename too long</code> on Windows</b></summary>

Run `git config --global core.longpaths true` once, then paste the command again.
</details>

<details><summary><b><code>Python was not found</code></b></summary>

Install Python 3 from [python.org](https://www.python.org/downloads/) (tick *Add to PATH*). The launchers try `python3`, `python` and `py` and skip the Windows Store placeholder.
</details>

<details><summary><b>Does it work with tools other than Claude Code?</b></summary>

Skills are plain `SKILL.md` folders. Any agent that supports Agent Skills can use them: point `--target` at that tool's skills folder.
</details>

<details><summary><b>Should I commit <code>.claude/skills</code>?</b></summary>

Yes, if your team should get the same skills. Note that a few skills (Vercel, Remotion, Angular, Figma, better-auth, Semgrep, OpenAI Agents SDK) are downloaded from their authors because their licences don't allow redistribution, so check those terms before committing them to a public repo.
</details>

<details><summary><b>Do skills eat tokens on every message?</b></summary>

Only their name and short description do, not the full skill, and Claude Code caches them so repeats are cheap. The full `SKILL.md` loads only when a skill is used. To cut even that, install with `--lean` (only key skills listed) or `--manual` (none listed until you type `/name`), and check the real cost with `/context`.
</details>

<details><summary><b>How do I update?</b></summary>

Paste the same command with `--force` added. The collection itself updates automatically on every run.
</details>

## 📜 Licensing

The installer, tools, docs, presets and the `--custom--this-collection` skills are [MIT](LICENSE). Every other pack keeps its own licence, stored in its folder and summarised in [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md). Packs whose licence doesn't allow redistribution are not stored here; the installer downloads them from the original repository at the reviewed commit.

## 🧱 Repository layout

```text
<CATEGORY>/
├── README.md            every pack, what it does, source, licence
├── OVERLAPS.md          which skill won each job, and why
├── presets/             core.txt + add-on presets
└── <what-it-does>--<project>--<owner>/
    ├── SOURCE.md        repo, exact commit, licence, changes made here
    ├── LICENSE          upstream licence
    ├── skills/<name>/   the skill (SKILL.md + references, scripts)
    ├── upstream.json    fetch-at-install pointer, when re-hosting isn't allowed
    └── link.txt         vendor install command, for marketplace-only plugins
install.py · install.sh · install.cmd · install.ps1     the installer and its launchers
tools/scan_skills.py                                    the security scanner
```

## 🤝 Contributing

1. Use the original repository and check its licence (no licence or a restrictive one → add an `upstream.json` instead of copying).
2. Copy only the skill folders into `<CATEGORY>/<what-it-does>--<project>--<owner>/skills/`, plus the upstream `LICENSE` and a `SOURCE.md` with the commit.
3. Read `OVERLAPS.md`: if a skill already does that job, explain why yours is better or keep it out of core.
4. Run `python3 -I tools/scan_skills.py .` and review every finding.

## 🙏 Credits

All third-party skills belong to their authors, including Anthropic, Vercel, OpenAI, Google, Microsoft, Hugging Face, Trail of Bits, Sentry, GitHub, HashiCorp, Cloudflare, Supabase, Stripe, Temporal, n8n, Notion, Emil Kowalski, Jesse Vincent (Superpowers), Addy Osmani, Matt Pocock, Seth Hobson and many more. Each category README links every source.

<div align="center"><sub>If this saved you time, a ⭐ helps others find it.</sub></div>
