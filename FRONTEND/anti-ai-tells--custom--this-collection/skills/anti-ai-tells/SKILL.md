---
name: anti-ai-tells
description: Detect and remove the visual and copywriting "tells" that make a landing page or hero section look AI-generated (eyebrow labels, sparkle icons, blurry glows, one italic word, three icon cards, pill badges, made-up stats, two-word sentences and so on), then rebuild it with intent. Use when the user says a page "looks like ChatGPT/AI made it", "looks vibe-coded", "looks generic", asks to de-slop or humanize a UI, or before shipping any marketing page Claude generated.
---

# Anti AI-Tells

A page reads as AI-made when it stacks default moves that no designer chose on purpose. Remove them one by one, as in the video. You will see that removing them is not enough: the page still looks AI-made until it is rebuilt around one real idea. So this skill has two phases: **audit**, then **rebuild**.

## Phase 1: Audit

Check the page against every tell below. For each tell found, report `file:line`, the tell, and the fix. A tell is acceptable only when it is clearly a deliberate brand choice. If you keep one, say why.

### Layout and decoration
| # | Tell | What to do instead |
|---|------|--------------------|
| 1 | **Eyebrow labels**: a small, uppercase, letter-spaced label above every headline ("FEATURES", "HOW IT WORKS") | Delete them. The headline should carry the section. |
| 2 | **Pill or badge above the headline** ("✨ New: Introducing v2 →") | Delete it, or move real news into the nav or a dated banner. |
| 3 | **Sparkle icons** (✨, the "magic" or "AI" glyph) used as decoration | Remove them. Use an icon only when it labels an action. |
| 4 | **Blurry gradient glows or orbs** behind the hero | Use a real image, product UI, a solid field, or nothing. |
| 5 | **Generic gradient or tinted backgrounds** (purple-blue, mint-green wash) on every section | Use one deliberate surface color. Change the background only to mark a real change of section. |
| 6 | **Everything in a card**: rounded, bordered, shadowed boxes around every piece of content | Lay content directly on the page. Use cards only for repeated, comparable items. |
| 7 | **Three icon cards in a row** (icon + title + 2 lines, ×3) | Show the actual product, one strong feature at a time, or an asymmetric layout. |
| 8 | **Colored left borders** on callouts and quotes | Remove them, or use spacing and type weight instead. |
| 9 | **Numbered sections** ("01 / 02 / 03") with no real sequence | Number only real steps the user goes through in order. |
| 10 | **Pulsing green "live" dots** with nothing live behind them | Delete them. Use a status dot only for real, live status. |
| 11 | **Arrows on every button** ("Get started →", "Learn more →") | Leave arrows off. Use at most one on the main CTA, and only if it means "go somewhere". |
| 12 | **Dot-separated word strings** ("Fast · Simple · Secure") | Write one concrete sentence, or show it. |

### Typography
| # | Tell | What to do instead |
|---|------|--------------------|
| 13 | **One italic (often serif) word** inside a sans headline ("Build *beautiful* apps") | Use one typeface voice for the headline. Add emphasis through layout, not a font switch. |
| 14 | **Instrument Serif, or the current default "tasteful" display font**, picked by default | Choose type for this brand's personality, and state the reason. |
| 15 | **Gradient text** on the last line or a key word of the headline | Use a solid color with strong contrast. |

### Copy
| # | Tell | What to do instead |
|---|------|--------------------|
| 16 | **Two-word sentences for drama** ("No fluff. Just results.") | Write full sentences that make a specific claim. |
| 17 | **AI vocabulary** such as "quiet", "real", "seamless", "effortless", "elevate", "unlock", "supercharge", "game-changer" | Name the concrete outcome: what changes, for whom, and by how much. |
| 18 | **Made-up stats and logos** ("10,000+ teams", "99.9% faster", placeholder logos) | Use real numbers the user supplies. If there are none, leave the slot out and tell the user. |
| 19 | **Fake testimonials** with stock names and headshots | Use real quotes only. If there are none, leave the section out. |
| 20 | **Template section order** (hero, logos, 3 features, testimonials, pricing, FAQ, CTA) used without question | Order sections by what this user needs to believe, and when. |

Report the audit as a short table with the counts first, for example "14 of 20 tells present". Then list the fixes.

## Phase 2: Rebuild

Removing the tells leaves a page that is cleaner but still generic. Rebuild the hero around one idea:

1. **One-sentence promise.** Write what the product does for whom, with no adjectives. Everything on the page should support it.
2. **One visual idea.** Pick the single thing the hero shows: the real product UI, a striking photo, a bold typographic statement, or an interactive demo. Pick one, not several.
3. **Committed type.** Use one display face and one text face, a clear size jump (at least 2.5×), and tight, intentional line-height on the headline.
4. **Restrained color.** Use a neutral base, one accent used sparingly, and contrast that passes WCAG AA.
5. **Composition.** Use an asymmetric layout or an off-grid element so the page doesn't default to centered-everything. Use generous whitespace with an intended rhythm.
6. **Proof, then action.** Put one real proof point (a number, a customer, a screenshot) next to one primary CTA, with an optional secondary text link.

## Final check: would a designer on a top product team ship this?

Before you call the page done, check each point:
- [ ] Each tell above is either gone or kept with a stated reason.
- [ ] The hero contains a specific claim that a competitor's page could not use word for word.
- [ ] There are no invented numbers, logos, or quotes.
- [ ] Take a screenshot (use `playwright-cli` if it is available) and look at it once, as a stranger would. If it still reads as "AI template", find what does, fix it, and check again.

## Pairs well with

- `impeccable` and `design-taste-frontend` for deeper art direction.
- `web-design-guidelines` for an accessibility and UX audit after the rebuild.
