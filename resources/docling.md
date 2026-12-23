---
title: Docling — read PDFs, scans and office files with layout and tables intact
url: https://github.com/docling-project/docling
topic: documents-data
tags: [ocr, pdf, documents, markdown, converter, tables, python, mcp, rag, local-first, open-source]
summary: MIT-licensed Python tool and CLI that turns PDFs, scanned pages, images, Office files, email, EPUB, audio and video into Markdown, HTML or JSON. It keeps reading order, tables, formulas and code, and runs fully on your own computer.
date_added: 2026-12-24
type: tool
author: Docling project (LF AI & Data, started at IBM Research)
---

**When to use it:** scanned PDFs or images, documents where tables and reading order matter, or private files that must not leave the computer.

Start (Python 3.10+, macOS, Linux or Windows):

```bash
pip install docling
docling https://arxiv.org/pdf/2206.01062
```

That writes a `.md` file in the current folder. For harder pages, use a vision model: `docling --vlm-model granite_docling file.pdf`.

```python
from docling.document_converter import DocumentConverter
result = DocumentConverter().convert("file.pdf")
print(result.document.export_to_markdown())
```

Also useful:
- Give an agent document reading through its [MCP server](https://docling-project.github.io/docling/usage/mcp/), or run it as a service with docling-serve.
- Ready integrations for LangChain, LlamaIndex, Crew AI and Haystack.
- Turns bar, pie and line charts into tables, and reads XBRL financial reports.
- [Examples](https://docling-project.github.io/docling/examples/) for common jobs.

Caveat: the code is MIT, but each model it uses has its own license.

Popularity: about 72,000 GitHub stars when checked on 2026-12-24.
