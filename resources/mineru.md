---
title: MinerU — document parsing and OCR with a skill for coding agents
url: https://github.com/opendatalab/MinerU
topic: documents-data
tags: [ocr, pdf, documents, markdown, converter, tables, agent-skills, python, local-first, open-source]
summary: Free document reader that turns PDFs, scans, images and Office files into Markdown or structured data, including tables and formulas. It works on a normal CPU, and its agent skill lets a coding agent read a long document page by page and cite the exact spot.
date_added: 2026-12-24
type: tool
author: OpenDataLab
---

**When to use it:** an agent has to read, search and cite long or scanned documents, or you want good tables and formulas without a graphics card.

Teach a coding agent to use it: `npx skills add opendatalab/MinerU --skill mineru`

Or install it yourself (Python 3.11 to 3.14, in a virtual environment):

```bash
uv pip install -U "mineru>=4.0,<5"
mineru-kit parse document.pdf -o document.md --tier standard
mineru-kit webui
```

- Quality levels, fastest to best: `flash`, `basic`, `standard`, `advanced`. Office, HTML and EPUB files always use `flash`.
- `mineru parse document.pdf --json` is the agent version: the first 10 pages, then links to continue from.
- `mineru-kit parse` does all pages at once.
- NVIDIA, AMD, Intel and Apple graphics speed it up. Models are downloaded when first needed.
- [Try it in the browser](https://opendatalab.github.io/MinerU/demo/) first. Do not upload private files there.

License: Apache 2.0 with extra terms. An online service built on it must say that it uses MinerU, and companies above 100 million monthly users or 20 million USD monthly revenue need a separate license.

Popularity: about 86,000 GitHub stars when checked on 2026-12-24.
