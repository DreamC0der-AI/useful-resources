---
title: Apply an official design system
group: web-design
use_when: building or fixing a UI that looks cramped, misaligned or inconsistent, by following Apple, Google, Microsoft or IBM design rules and checking real screenshots
source: ibm-carbon
author: written for this index; the workflow idea is from a post by govin.eth (@goan999999)
---

Give this project one consistent design system, based on official guidelines instead of taste, and check the result in rendered screenshots.

My project (work out from the code whatever I leave empty, and tell me what you assumed):
- What it is and who uses it: [fill in]
- Pages to build or fix: [fill in]
- Brand colors, fonts or look to keep: [fill in]

## Step 1: Choose one system

Look at the product, its users, the framework and the components it already has. Then choose **one** main system. Do not blend several: their scales and breakpoints differ.

- **Apple Human Interface Guidelines** (https://developer.apple.com/design/human-interface-guidelines/): native apps for Apple devices.
- **Material Design 3** (https://m3.material.io/): Android, and apps that must adapt from phone to desktop.
- **Fluent 2** (https://fluent2.microsoft.design/): productivity tools, Windows and Microsoft 365 style apps.
- **IBM Carbon** (https://www.carbondesignsystem.com/): dashboards, tables, admin and other data-heavy screens.

For a marketing page or a strongly branded site, take only the spacing, type and accessibility rules, and keep the brand's own look. If the project already uses a component library, keep it and set its theme; do not replace it without asking me.

Open the official pages on layout, spacing, typography, color and accessibility, and the pages for the components you will use. Take values from the pages, not from memory. Some of these sites need a real browser to show their text. If you cannot open a page, say so and mark every value you could not confirm.

Tell me your choice and the reason in two or three sentences, then continue.

## Step 2: Write DESIGN.md

Create DESIGN.md in the project root, or update the existing one. Keep it short enough to read before every UI change:
- The system chosen, why, and links to the pages used.
- Tokens as a table of name and value: colors by role (with dark mode if the project has it), font families, type sizes with line heights and weights, spacing, corner radius, shadows, control heights, breakpoints, columns and page margins.
- Rules for hierarchy, alignment, density, and the states every control needs: hover, focus, active, disabled, loading, error, empty.
- Any place where the project differs from the official system on purpose, and why.

## Step 3: Put the tokens in code

Define the tokens once, in the way this project already does it: CSS variables, a Tailwind theme, a theme object or native resources. Then replace hard-coded values in the pages in scope with them. Do not change what the product does, and leave other pages alone.

## Step 4: Render and look

Run the app and take screenshots of every page in scope at about 390, 820 and 1440 pixels wide, or on the matching devices for a native app. Look at the images; do not judge from the code. Include dark mode, long text, and empty and error states where they exist.

For each screenshot, check:
- **Alignment:** do edges and baselines line up?
- **Spacing:** is every gap on the scale, and are related things closer together than unrelated ones?
- **Hierarchy:** is the most important thing the first one you notice?
- **Overflow:** is anything cut off, overlapping, or scrolling sideways?
- **Text:** are the sizes from the type scale, and lines of reading text no longer than about 75 characters?
- **Access:** contrast of at least 4.5:1 for normal text and 3:1 for large text, visible keyboard focus, touch targets of at least 44 x 44.

Fix what you find and take the screenshots again. Stop when the checks pass, or after three rounds, and then list what is left. If you cannot run the app or take screenshots, say so plainly and do not claim that the result was checked.

## Step 5: Make it stick

If your tool supports skills or project instructions, save a short one that says: before any UI change, read DESIGN.md and use its tokens; afterwards, repeat step 4 for the pages that changed.

Finish with: the system chosen, the files changed, what you fixed (with before and after screenshots if you can show them), and anything that needs my decision.
