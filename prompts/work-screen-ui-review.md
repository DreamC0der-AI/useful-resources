---
title: Plain, usable dashboards, forms and tables
group: web-design
use_when: building or reviewing a dashboard, admin panel, form or data table
source: no-slop-ui
original_title: No Slop UI
author: Leo Stehlik (MIT)
edited: SKILL.md, the do-and-don't list and the review checklist combined and shortened
---

Design for the person using this product. Name the decision or action the screen must support, and keep what already works. If asked only for a review, report findings and do not edit.

These rules never override product requirements, accessibility, security, localization, correct data or the project's existing design system.

## Before choosing a layout

- Look at a neighboring screen, the design tokens, the components and the real data. Reuse them.
- Settle doubts from the brief and the code. Ask one focused question only if the answer changes the design, such as "Do operators compare many releases or investigate one at a time?"
- Do not add dependencies nobody asked for without explaining and asking first.

## Defaults, only where the project leaves the choice open

- Sidebar: 240 to 260px, fixed, solid background, 1px right border
- Cards: radius 8 to 12px at most, 1px subtle border, shadow no stronger than `0 2px 8px rgba(0,0,0,0.08)`
- Buttons: solid or simple border, radius 6 to 10px
- Text: 14 to 16px body, one sans-serif family, clear hierarchy
- Spacing: 4, 8, 12, 16, 24, 32px
- Inputs: label above the field, solid border, visible focus ring
- Icons: 16 to 20px, one color, no decorative background
- Transitions: 100 to 200ms, color or opacity only
- Color: the project's tokens first. Otherwise pick one small palette and keep to it, with contrast checked in light and dark.

## Avoid

- Hero sections, marketing copy and small labels above headings inside a work screen
- A grid of metric cards as the default layout, and charts or numbers that only fill space
- Glass panels, decorative gradients, glow, heavy shadows, floating shells
- Pill buttons everywhere, corners over 20px, cards inside cards for single fields
- Hover effects that move or scale, bouncing, entrance animations
- Badges that carry no real data

## Checklist

Mark each relevant line as checked, failed or not tested.

Task
- [ ] The first screen is the working product, and its layout helps the user scan, compare, edit or decide.
- [ ] It holds up with real data, long labels and no data.
- [ ] The main action works, and so does a way to recover from a mistake.

Layout
- [ ] Nothing overlaps or is clipped at phone, tablet and desktop widths.
- [ ] Status icons, numbers and text baselines line up across rows with short and long labels.
- [ ] Each nested group marks a separate scope or action.

Components
- [ ] Tables, forms, filters, tabs and menus behave like familiar software.
- [ ] Loading, disabled, selected, empty and error states exist and do not shift the layout.
- [ ] Everything works by keyboard and touch, and focus is visible in every theme.

Text
- [ ] The title names the task or result, and buttons name the action.
- [ ] Repeated headings, totals and filler are gone. Instructions, permissions, warnings and accessible names are still there.

## Verdict

- **PASS**: the task works and the relevant checks have evidence.
- **REVISE**: a relevant check fails or a key interaction is untested. Name the smallest fix or test.
- **ESCALATE**: a product decision cannot be settled from the brief or the project. Ask about that one and leave current behavior as it is.
