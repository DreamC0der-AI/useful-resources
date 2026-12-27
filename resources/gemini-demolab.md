---
title: Gemini DemoLab — Google's skills for web design and research
url: https://github.com/google-gemini/demolab
topic: web-design
tags: [ai-agents, claude-code, codex, agent-skills, web-design, frontend, animation, typography, research, data-visualization, open-source]
summary: Four free (Apache 2.0) agent skills from Google's Gemini team. They design bold websites, build scroll-driven parallax story sites from layered AI images, write cited research reports with parallel agents, and make report charts and diagrams.
date_added: 2026-12-28
type: skill
author: Google Gemini team
---

All four are in this index as prompts for any LLM:
- [bold-web-page-design](https://github.com/DreamC0der-AI/useful-resources/blob/main/prompts/bold-web-page-design.md): the full `gemini-frontend-design` skill.
- [parallax-story-website](https://github.com/DreamC0der-AI/useful-resources/blob/main/prompts/parallax-story-website.md): a shorter version of `nano-banana-parallax`.
- [deep-research-report](https://github.com/DreamC0der-AI/useful-resources/blob/main/prompts/deep-research-report.md): `deep-research`.
- [research-report-visuals](https://github.com/DreamC0der-AI/useful-resources/blob/main/prompts/research-report-visuals.md): `research-visuals`.

Key takeaways:
- News pages, dashboards, docs and tools should open straight into their content. Only brands, products, events and stories earn a big opening screen, and it should not be a half-text, half-image split.
- Keep to 2 font families and 3 body text sizes. Skip small labels above headings, decorative badges and rows of buttons.
- For parallax, plan three depth planes and the space for text before making any image, then check contrast on real screenshots.
- Charts and exact data belong in HTML and SVG, never in an AI-generated image.

Install one skill: `npx skills add google-gemini/demolab --skill gemini-frontend-design`
(or `deep-research`, `nano-banana-parallax`, `research-visuals`). In Claude Code: `/plugin marketplace add google-gemini/demolab`, then `/plugin install demolab@demolab`.

Limits:
- The skills are free, but generating images with Gemini's Nano Banana 3 needs an API key and probably costs money: Google's price page listed no free API tier for its Gemini 3.1 Flash Image model (checked December 2026). The web design and research skills work without it, and the prompts here accept any image generator.
- The design skill is tuned for Gemini 4 models. The README's claims about how often people prefer its results are Google's own tests.
- Not an officially supported Google product.
