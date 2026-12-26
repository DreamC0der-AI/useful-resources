---
title: IBM Carbon — design system for dashboards and data-heavy enterprise apps
url: https://www.carbondesignsystem.com/
topic: web-design
tags: [design-system, design-guidelines, ui-design, layout, dashboard, data-visualization, design-tokens, react, web-components, open-source]
summary: IBM's free, open-source (Apache 2.0) design system with exact spacing tokens, a responsive grid, data visualization guidance, UI patterns, and React and web components. Use it for dashboards, tables, admin panels and other dense enterprise screens.
date_added: 2026-12-26
type: docs
author: IBM
---

**Reading it with an AI agent:** start at https://www.carbondesignsystem.com/llms.txt, which links to Markdown versions of the pages.

Start with [spacing](https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview), the [2x Grid](https://www.carbondesignsystem.com/building-blocks/foundations/2x-grid/overview), and the patterns for the screen you are building (forms, filtering, empty states, loading, login, notifications and more).

Spacing tokens (px), `$spacing-01` to `$spacing-13`: 2, 4, 8, 12, 16, 24, 32, 40, 48, 64, 80, 96, 160.

Grid, built on an 8px unit:

| Breakpoint | From | Columns | Outer margin |
| --- | --- | --- | --- |
| Small | 320px | 4 | 0 |
| Medium | 672px | 8 | 16px |
| Large | 1056px | 16 | 16px |
| X-Large | 1312px | 16 | 16px |
| Max | 1584px | 16 | 24px |

Padding is 16px at every breakpoint, which makes 32px gutters.

Layout, in short:
- If people want to see **more items**, keep the box size and add columns. If they want to see **more in each item**, keep the columns and let the boxes grow.
- Side panels have a fixed width and full height; headers have a fixed height and full width; tables are as wide as the grid and as tall as their content.
- Parts of a screen may be dense, but not the whole page. Group with space before you add lines.
- Let the parent set the gaps between components, instead of giving each component a margin.
- Stay on the scale. To adapt to a small screen, move a step down it.

Code: `npm install @carbon/react` for React, `@carbon/styles` for the Sass styles and tokens. Repository: https://github.com/carbon-design-system/carbon.

Optional: [Carbon MCP](https://www.carbondesignsystem.com/getting-started/carbon-mcp/overview) lets an AI client look up current components, tokens and code. It needs an IBMid account; everything above works without one.

To apply it to a project, use the prompt [Apply an official design system](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/apply-official-design-system.md). Found through [a post by govin.eth](https://x.com/goan999999/status/2136487249760100747).
