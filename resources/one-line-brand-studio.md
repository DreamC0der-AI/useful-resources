---
title: One Line In, a Whole Brand Out — build a brand with Claude Code (guide)
url: https://x.com/0xclayo/status/2135340908392448453
topic: web-design
tags: [branding, logo, claude-code, multi-agent, blender, product-render, design-feedback, prompting, guide]
summary: Free guide on X to making a full brand from one sentence with Claude Code: name, logo drawn as SVG strokes, 3D product render in Blender, website and posters. Includes the prompts, two scripts and a log of what went wrong.
date_added: 2026-12-26
type: article
author: clayo (@0xclayo)
---

The example is an invented soda named "pshht". The prompts and the two scripts (`logo.py`, `can.py`) are in the article; they are not copied here because it has no license. Needs Python, Blender and Claude Code.

**Key takeaways:**
- **One file holds the brand.** Name, colors, type and motion live in `brand.json`. Every script and page reads it, and no one types a color anywhere else.
- **Six agents, one owner per file**: director (idea and name), letterer (logo), maker (3D product), web, campaign (posters), and a critic that may not edit anything.
- **Start from a reason, not a look.** Ask for five directions, and make the model give the strongest argument against each one.
- **Draw the logo as strokes.** Then a bad letter is a number to fix, such as the gap inside an "s", and not a matter of taste.
- **A 3D render that looks cheap usually has a light problem.** Narrow lights give sharp highlights. Metal shows what is around it, so change the surroundings.
- **Judge pictures, not code.** Open the image after every change and name its weakest part.
- **Measure contrast.** Three of the four color pairs were too weak for small text, so the brand got one dark color just for that.
- **Give feedback with a place and a number**, and one change per message.
- **For quick visuals, ask for four different ideas at once**, pick one, then polish only that one.

**Limits the author names**: poor at people and food, not print-ready, and no check of trademarks or font licenses.

Caveats:
- X may ask you to sign in to read all of it.
- The guide is about a brand, although the author's post on game repos links to it as a game guide.
- The scripts were not run for this index. Read them before running them.
