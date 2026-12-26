---
title: Fluent 2 — Microsoft's design system for productivity apps
url: https://fluent2.microsoft.design/
topic: web-design
tags: [design-system, design-guidelines, ui-design, layout, responsive-design, typography, design-tokens, react, open-source]
summary: Microsoft's free official design system, with an exact 4px spacing scale, type sizes, grid, breakpoints, component guidance and open-source React components (MIT). Use it for productivity tools, admin screens, and Windows or Microsoft 365 style apps.
date_added: 2026-12-26
type: docs
author: Microsoft
---

**Reading it with an AI agent:** a plain download of the [layout page](https://fluent2.microsoft.design/layout) contains the full text.

Start with [layout](https://fluent2.microsoft.design/layout), [typography](https://fluent2.microsoft.design/typography), [color](https://fluent2.microsoft.design/color), [elevation](https://fluent2.microsoft.design/elevation) and [design tokens](https://fluent2.microsoft.design/design-tokens).

Exact values:
- **Spacing (px):** 0, 2, 4, 6, 8, 10, 12, 16, 20, 24, 28, 32, 36, 40, 48, 52, 56. The base unit is 4; 2, 6 and 10 exist to align icons. A token is named after ten times its value, except zero: `size160` is 16px.
- **Breakpoints (px):** small 320–479, medium 480–639, large 640–1023, x-large 1024–1365, xx-large 1366–1919, xxx-large 1920 and up.
- **Web type, size/line height (px):** caption 12/16, body 14/20, subtitle 16/22 and 20/26, titles 24/32, 28/36 and 32/40, large title 40/52, display 68/92. Titles are semibold.
- **Touch targets:** at least 44 x 44 on iOS and web, 48 x 48 on Android.
- **Contrast:** 4.5:1 for normal text, 3:1 for large text.

Layout, in short: closeness means things are related; extra space around something makes it look important. Use a 12-column grid for apps and a single column for long text. As the window changes, reposition, resize, reflow, show or hide, or restructure. Write in sentence case and align text left.

Code: `npm install @fluentui/react-components` (React, MIT). Docs: https://react.fluentui.dev/. The fonts and icons it refers to have separate terms (https://aka.ms/fluentui-assets-license).

Free to read without an account; the sign-in on the site is for Microsoft employees. To apply it to a project, use the prompt [Apply an official design system](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/apply-official-design-system.md). Found through [a post by govin.eth](https://x.com/goan999999/status/2136487249760100747).
