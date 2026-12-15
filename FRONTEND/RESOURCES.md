# Frontend resources (not skills)

These are component libraries and sites to copy from or hand to Claude. They are not Claude skills. Most are shadcn registries, so Claude can add a component with `npx shadcn@latest add …`.

| Name (as said in the video) | What it is | Link | Notes |
|---|---|---|---|
| Motion Primitives | Animated React components (Motion + Tailwind) to copy into a site | https://motion-primitives.com · https://github.com/ibelick/motion-primitives | MIT. `npx motion-primitives list` |
| Watermelon UI | Free landing-page sections, components and templates (React, Tailwind, Radix) | https://ui.watermelon.sh | Free, open source. Component counts differ between listings; check the site. |
| "Coconut UI" = **Kokonut UI** | 100+ ready-made cards, buttons and interactive components | https://kokonutui.com · https://github.com/kokonut-labs/kokonutui | `npx shadcn@latest add @kokonutui/<component>` |
| "Backlit UI" = **Bklit UI** | Animated, interactive chart components (Visx + Motion) | https://github.com/bklit/bklit-ui | MIT. `npx shadcn@latest add @bklit/line-chart` |
| "Animate.js" = **anime.js** | Lightweight JS animation library for animating anything on the page | https://animejs.com · https://github.com/juliangarnier/anime | Use GSAP (see `animation-gsap--gsap-skills--greensock`) for scroll-heavy or complex timelines. |

## Skills that come with their library

These libraries ship agent skills inside their npm packages, so there's nothing to copy into this collection. They load automatically once the package is installed in your project:

| Library | How |
|---|---|
| TanStack (Query, Router, Table…) | TanStack Intent: `npx @tanstack/intent@latest list`, then `load <package>#<skill>`. See https://tanstack.com/intent/latest/docs/overview |
| Next.js 16.3+ | `next dev` generates `AGENTS.md` and `CLAUDE.md` docs in your project |
| Storybook 11+ | `npm create storybook` adds its agent skills to the project (the same ones as `component-workshop--storybook--storybookjs`) |

## Tip

Pair a library with a skill. For example: "Use `design-taste-frontend` for the layout, and pull the pricing cards from Kokonut UI."
