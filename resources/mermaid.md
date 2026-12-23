---
title: Mermaid — draw diagrams by writing text
url: https://github.com/mermaid-js/mermaid
topic: images-diagrams
tags: [diagram, flowchart, documentation, markdown, javascript, charts, open-source]
summary: MIT-licensed tool that turns short text into flowcharts, sequence, class, state, ER, Gantt, mindmap, timeline and other diagrams. LLMs can write it directly, and GitHub shows it inside Markdown files.
date_added: 2026-12-24
type: tool
author: Mermaid project
---

**When to use it:** diagrams in documentation, a README or a chat answer, especially ones that change with the code. For a hand-drawn look, use [Excalidraw](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/excalidraw.md).

In a Markdown file on GitHub, use a code block marked `mermaid`:

```mermaid
flowchart LR
  A[Order] --> B{In stock?}
  B -->|Yes| C[Ship]
  B -->|No| D[Tell the customer]
```

- Try and export: https://mermaid.live
- Syntax of every type: https://mermaid.js.org/intro/syntax-reference.html
- In a web page: `npm install mermaid`.

| To show | Use |
| --- | --- |
| Steps and decisions | `flowchart` |
| Who calls whom, in order | `sequenceDiagram` |
| Database tables | `erDiagram` |
| Status changes | `stateDiagram-v2` |
| A schedule | `gantt` |
| Ideas around a topic | `mindmap` |

Tips for LLMs: put labels with brackets or punctuation in quotes (`A["Save (draft)"]`), do not use the bare word `end` as a node name, keep one diagram under about 20 nodes, and check that it renders.

Caveat: v13 is a new rewrite. The project says it accepts the same diagram text as v12.

Popularity: about 92,000 GitHub stars when checked on 2026-12-24.
