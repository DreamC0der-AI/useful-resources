---
title: Apple Human Interface Guidelines — official design rules for iPhone, iPad, Mac, Watch, TV and Vision apps
url: https://developer.apple.com/design/human-interface-guidelines/
topic: web-design
tags: [design-system, design-guidelines, ui-design, layout, typography, accessibility, ios, macos]
summary: Apple's free official rules for layout, visual hierarchy, spacing, type sizes, color, dark mode, accessibility and every standard component. Use it when designing or reviewing an iOS, iPadOS, macOS, watchOS, tvOS or visionOS app, or to give any interface a clear hierarchy.
date_added: 2026-12-26
type: docs
author: Apple
---

**Reading it with an AI agent:** the pages are drawn by JavaScript, so a plain download has no guidance in it. Use a real browser, or the JSON version of the same page: for the [layout page](https://developer.apple.com/design/human-interface-guidelines/layout) it is https://developer.apple.com/tutorials/data/design/human-interface-guidelines/layout.json.

Start with [layout](https://developer.apple.com/design/human-interface-guidelines/layout), [typography](https://developer.apple.com/design/human-interface-guidelines/typography), [color](https://developer.apple.com/design/human-interface-guidelines/color) and [accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility), then the pages of the components you use.

Layout, in short:
- Put the most important content at the top and on the leading side.
- Align things that belong together, and indent what is subordinate. Group with empty space, shapes or separators.
- Show less at first and reveal the rest on demand. Keep controls visually distinct from content.
- Choose the layout from the space available (compact or regular width and height), never from the device or orientation. Features stay the same at every size.
- Keep content inside the safe areas. Test the smallest and the largest layout first, and with large text.

Default and minimum text sizes:

| Platform | Default | Minimum |
| --- | --- | --- |
| iOS, iPadOS | 17 pt | 11 pt |
| macOS | 13 pt | 10 pt |
| tvOS | 29 pt | 23 pt |
| visionOS | 17 pt | 12 pt |
| watchOS | 16 pt | 12 pt |

Avoid ultralight, thin and light weights, use few typefaces, and let text grow with the user's setting (Dynamic Type).

Limits: free to read without an account. It is about Apple platforms, so on a website borrow the principles, not the look. It gives principles more than a spacing scale; for exact web values use [Fluent 2](https://fluent2.microsoft.design/layout) or [Carbon](https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview). Apple's fonts, symbols and design templates have their own license terms; check them before using any outside an Apple app.

To apply it to a project, use the prompt [Apply an official design system](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/apply-official-design-system.md). Found through [a post by govin.eth](https://x.com/goan999999/status/2136487249760100747).
