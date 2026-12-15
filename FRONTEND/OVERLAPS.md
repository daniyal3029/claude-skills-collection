# Overlaps: which skill to use when several do the same job

> **Note:** this file records the research decisions. The installable preset lists are in [`presets/`](presets/); if a count or name here differs, `presets/core.txt` is current. Skills renamed to avoid clashes are listed in each pack's SOURCE.md.

Every pack is kept in this folder, but **don't install everything**. Each installed skill adds its description to Claude's context in every session. Skills that do the same job also compete to trigger and can give conflicting instructions.

| What you install | Skills | Context cost per session (approx.) |
|---|---|---|
| Everything | 146 | ~14,000 tokens, with conflicting skills |
| `-Preset core` | 29 | ~3,200 tokens, no overlaps |

The **core** preset (`presets/core.txt`) picks one winner per job. The groups below show what overlaps and why each winner was chosen. Swap a winner if you prefer a different one: edit `presets/core.txt`.

## 1. Primary design direction ("make it look premium")
| Skill | Verdict |
|---|---|
| **`impeccable`** | **Core.** S-tier in the comparison video, built on Anthropic's frontend-design, with 40+ sub-commands (audit, polish, layout, typeset…) |
| `design-taste-frontend` | Alternative. Very strong, but use it *instead of* impeccable, not alongside it |
| `frontend-design` (Anthropic) | Alternative. Lightweight; impeccable already extends it |
| `beautiful-ui`, `art-direction`, `/genjutsu:paint` | Alternatives. Same job with a different flavor |
| `ui-ux-pro-max` | Alternative. A database-driven design system (B-tier in the video); needs Python |
| **`emil-design-eng`** | **Core.** Not a duplicate: it covers interaction feel and polish, not visual style |

## 2. Slop and quality audits
| Skill | Verdict |
|---|---|
| **`anti-ai-tells`** | **Core.** Visual and copy "AI tells" |
| **`web-design-guidelines`** | **Core.** Vercel's UI and UX rules |
| **`web-quality-audit`** + **`accessibility`** | **Core.** Lighthouse, Core Web Vitals, WCAG |
| `ui-verification`, `scroll-audit`, `review-animations`* | Specialized; `review-animations` is in core for motion only |
| `core-web-vitals`, `performance`, `seo`, `best-practices` | Add-on (`polish`). Go deeper than web-quality-audit |
| `debug-optimize-lcp`, `a11y-debugging` (Chrome DevTools) | Extra. The same areas, but *measured* in a real browser; needs the DevTools MCP |

## 3. Design systems and consistency
| Skill | Verdict |
|---|---|
| **`awesome-design-md`** | **Core.** 134 ready-made systems from top sites |
| **`design-dna`** | **Core.** Extract a system from *your* reference site |
| **`shadcn`** | **Core.** Keeps components consistent with your project config |
| `theme-factory` | Extra. 10 preset themes, mainly for claude.ai artifacts |
| `design-system`, `ui-styling`, `brand`, `banner-design`, `design`, `slides` (ui-ux-pro-max pack) | Extras. `ui-styling` overlaps `shadcn` |
| `brandkit` (imagegen pack) | Extra. Overlaps `brand` |
| `figma-generate-library` | Extra. Only if Figma is your source of truth |
| `learn-taste` | Add-on (`polish`). Saves your design corrections as rules |

## 4. Reference image or design to code
| Skill | Verdict |
|---|---|
| **`image-to-code`** | **Core** |
| `pixel` (simota) | Alternative. Stricter pixel matching; use it instead of image-to-code when you need exact copies |
| `figma-design-to-code` | Extra. Use when the source is a Figma file, not an image (needs Figma MCP) |

## 5. Animation
| Skill | Verdict |
|---|---|
| **`animate`**, **`choreograph`**, **`review-animations`**, **`animation-performance`** | **Core.** Emil Kowalski: when and how to animate, for any library |
| **`gsap-core`**, **`gsap-timeline`**, **`gsap-scrolltrigger`**, **`gsap-react`** | **Core.** Correct GSAP API usage |
| **`vercel-react-view-transitions`** | **Core.** Native page and route transitions in React |
| `motion-design` (LottieFiles) | Alternative. A principles-first philosophy that overlaps Emil's `animate` |
| `gsap-plugins`, `gsap-utils`, `gsap-performance`, `gestures`, `interrupt-ui` | Add-on (`3d-cinematic`) |
| genjutsu's internal `gsap` and `framer-motion` sub-skills | Only load inside `/genjutsu:cast`; not a conflict |

## 6. Cinematic and scroll-driven sites
| Skill | Verdict |
|---|---|
| **`cinematic-web-experience`** | **Core.** Wants `beautiful-ui` for direction, but impeccable fills that role in core. `platform-web-ui` is in the `3d-cinematic` add-on |
| `cinematic-scroll`, `launch-page-strategy` | Alternative. Scroll-story pages specifically |
| `cinematic-ui` | Alternative. Film-reference art direction |

## 7. 3D
| Skill | Verdict |
|---|---|
| **`threejs-fundamentals`, `-react-three-fiber`, `-shaders`, `-postprocessing`, `-performance`** | **Core** |
| other 8 `threejs-*`, `webgpu-threejs-tsl`, `algorithmic-art` | Add-on (`3d-cinematic`). Not duplicates, just more depth |
| genjutsu's internal `threejs-r3f` | Only inside `/genjutsu:cast` |

## 8. Browser testing
| Skill | Verdict |
|---|---|
| **`playwright-cli`** | **Core.** Screenshots, flows, console errors |
| `chrome-devtools`, `chrome-devtools-cli` | Extra. Performance and memory profiling. **Do not** also install the Chrome DevTools plugin, which bundles the same skills |
| Anthropic `webapp-testing` | **Not added.** It duplicates playwright-cli |

## 9. Architecture
| Skill | Verdict |
|---|---|
| **`vercel-react-best-practices`**, **`vercel-composition-patterns`**, **`feature-sliced-design`** | **Core.** Different levels (performance rules, component APIs, project structure), so no overlap |
| `nextjs`, `svelte`, `vue`, `angular` packs | Install **per project**, only for the framework you use: `-Pack nextjs--next.js--vercel` |

## Known internal duplicate
`ui-ux-pro-max` exists twice: as its own pack, and as a private copy inside the genjutsu plugin (`plugin/skills/_jutsu/`). The plugin only uses its copy during `/genjutsu:cast`, so installing both doesn't double-load it.

## Considered and left out
| Source | Why it was left out |
|---|---|
| Google `stitch-skills` | Needs the Stitch MCP; its `taste-design` is a port of Taste Skill and its `shadcn-ui` duplicates the official one |
| Storybook `.agents/skills` | Internal tools for Storybook's own contributors. The user-facing ones were added |
| Primer `modular-ds-*` and others | Tied to GitHub's Primer codebase. The generic ones were Chrome DevTools and Storybook copies, which were added from their original sources instead |
| Anthropic `webapp-testing`, `canvas-design` | Duplicates playwright-cli; static poster art |
| Emil `write-swift`, `animate-expo` | iOS and React Native, not web |
| Official Motion, Tailwind, R3F/pmndrs, Rive, Spline skills | None exist yet; only community copies |
| TanStack | Skills ship inside the npm packages (TanStack Intent), so there are no folders to copy. See RESOURCES.md |
