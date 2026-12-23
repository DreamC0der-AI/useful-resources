---
title: Excalidraw — free whiteboard with a hand-drawn look
url: https://github.com/excalidraw/excalidraw
topic: images-diagrams
tags: [diagram, whiteboard, wireframe, collaboration, react, cli, mermaid, local-first, open-source]
summary: MIT-licensed online whiteboard for sketching diagrams, flowcharts and wireframes, with live collaboration and end-to-end encryption, no account needed. It is also a React component and has a command-line tool that turns drawings and Mermaid text into images.
date_added: 2026-12-24
type: tool
author: Excalidraw
---

**When to use it:** explaining an idea, an architecture or a screen layout by hand, or adding a drawing board to an app. If an agent should write the diagram as text, use [Mermaid](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/mermaid.md), and paste it into Excalidraw to edit it.

- Draw now: https://excalidraw.com. Export to PNG, SVG or an `.excalidraw` file (open JSON).
- Ready-made shapes: https://libraries.excalidraw.com
- Paste Mermaid text to get editable shapes, or spreadsheet cells to get a chart.

For agents and scripts, free and without an account:

```bash
npx @excalidraw/cli render drawing.excalidraw --out drawing.png
npx @excalidraw/cli mermaid flow.mmd --out flow.excalidraw
```

In a React app: `npm install react react-dom @excalidraw/excalidraw`, import its `index.css`, and give the parent element a height, or nothing shows.

Caveats:
- Drawings are saved in the browser. Export anything you want to keep.
- Excalidraw+ (team workspaces, cloud storage, MCP server) is paid and not needed for the above.

Popularity: about 138,000 GitHub stars when checked on 2026-12-24.
