---
title: Material Design 3 — Google's design system for Android and web apps
url: https://m3.material.io/
topic: web-design
tags: [design-system, design-guidelines, ui-design, layout, responsive-design, design-tokens, android, web-components]
summary: Google's free official design system, with rules for responsive layout and breakpoints, color roles, type, components and design tokens. Use it for Android apps, and for web apps that must adapt from phone to tablet to desktop.
date_added: 2026-12-26
type: docs
author: Google
---

**Reading it with an AI agent:** the pages are drawn by JavaScript, so a plain download has no guidance in it. Use a real browser. For the web components and their tokens, the [Material Web docs](https://github.com/material-components/material-web/tree/main/docs) on GitHub are plain Markdown.

Start with [breakpoints](https://m3.material.io/foundations/layout/breakpoints/overview), [layout examples](https://m3.material.io/foundations/layout/canonical-examples/overview), [grids and spacing](https://m3.material.io/foundations/layout/grids-spacing/overview) and [design tokens](https://m3.material.io/foundations/design-tokens/overview).

Breakpoints, by window width and not by device:

| Breakpoint | Width | Panes | Navigation |
| --- | --- | --- | --- |
| Compact | under 600dp | 1 | bottom navigation bar |
| Medium | 600–839dp | 1, or 2 if the content is sparse | navigation bar or rail |
| Expanded | 840–1199dp | 2 recommended | navigation rail |
| Large | 1200–1599dp | 2 recommended | navigation rail |
| Extra-large | 1600dp and up | up to 3 | navigation rail |

Three proven page layouts to start from:
- **Feed:** cards in a grid, for browsing a lot of content.
- **List-detail:** a list beside the selected item, such as mail or settings.
- **Supporting pane:** main content on about two thirds, helper content on the rest.

When a layout moves to the next size, ask what should be revealed, divided, resized, repositioned or swapped. Only swap components that do the same job. Keep text at about 40 to 60 characters per line.

Code: `npm install @material/web` gives web components (Apache 2.0), but that library is in maintenance mode, so for a new project consider another implementation, such as Angular Material. On Android use Jetpack Compose. [Material Color Utilities](https://github.com/material-foundation/material-color-utilities) (Apache 2.0) builds color schemes in code.

Free to read without an account. To apply it to a project, use the prompt [Apply an official design system](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/apply-official-design-system.md). Found through [a post by govin.eth](https://x.com/goan999999/status/2136487249760100747).
