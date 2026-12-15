---
name: awesome-design-md
description: Apply a complete, ready-made design system (colors, typography, spacing, radii, shadows, buttons, components) taken from a top-quality website such as Stripe, Linear, Vercel, Apple, Notion, Figma, Airbnb or Spotify. Use when the user asks for a UI "like <brand>", "in the style of <site>", wants a premium look without designing tokens from scratch, or needs a DESIGN.md for a project.
---

# Awesome DESIGN.md

`design-md/` next to this file holds 134 design systems. Each folder contains a `DESIGN.md` file (the system) and a `README.md` file (its source and preview). Folders are named after the brand, for example `stripe`, `linear.app`, `vercel`, `apple`, `notion`, `figma`, `airbnb`, `spotify`, `framer`, `raycast`, and `supabase`.

## Workflow

1. **Pick the system.**
   - If the user names a brand or site, find its folder: list `design-md/`, then match loosely (for example, "Linear" is `linear.app`).
   - If they name none, recommend 2–3 that fit the product's audience and tone, each with one line on why, then let them choose. If they want you to just proceed, pick the best fit and say which one you used.
2. **Read the whole `DESIGN.md`** for that system before writing UI code. Do not work from memory of the brand.
3. **Turn it into tokens first.** Write the colors, type scale, spacing, radii, shadows and motion values as CSS custom properties or a Tailwind theme. Do this before building any component.
4. **Build with the tokens only.** Use no hard-coded colors or sizes outside the token set. Use the system's own component recipes (buttons, inputs, cards, nav) where it gives them.
5. **Adapt, don't clone.** Use the system's *language*: palette logic, type pairing, density, and corner and shadow style. Do not copy the brand's logo, product names, wording, or imagery. The result should look like it belongs to the same design family, not like an imitation of the brand's site.
6. **Save the system with the project.** Copy the chosen `DESIGN.md` into the project root as `DESIGN.md`, so later sessions and other agents keep using the same system.

## Mixing systems

When the user asks for a mix, such as "Linear's density with Stripe's colors", take each dimension from one system only: color from one, type from one, spacing from one. Write down which dimension came from where at the top of the project's `DESIGN.md`.

## Pairs well with

- `design-taste-frontend` or `impeccable` for layout and art direction on top of the tokens.
- `web-design-guidelines` to audit the result.
- `playwright-cli` to screenshot the result and compare it with the brand reference.
