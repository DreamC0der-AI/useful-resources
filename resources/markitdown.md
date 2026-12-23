---
title: MarkItDown — turn almost any file into Markdown for an LLM
url: https://github.com/microsoft/markitdown
topic: documents-data
tags: [pdf, documents, markdown, converter, python, llm, cli, open-source]
summary: MIT-licensed Python tool from Microsoft that converts PDF, Word, PowerPoint, Excel, HTML, EPUB, ZIP, CSV, JSON and Outlook files to Markdown with one command. The quickest choice for digital files; it does not read scanned pages by itself.
date_added: 2026-12-24
type: tool
author: Microsoft
---

**When to use it:** you have ordinary digital files and want text an LLM can read. For scans, photos of pages, or PDFs with complicated tables, use [Docling](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/docling.md), [MinerU](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/mineru.md) or [PaddleOCR](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/paddleocr.md).

Start (Python 3.10 to 3.14, in a virtual environment):

```bash
pip install 'markitdown[all]'
markitdown report.pdf -o report.md
cat report.pdf | markitdown
```

To install less, name the formats: `pip install 'markitdown[pdf, docx, pptx]'`.

In Python: `from markitdown import MarkItDown`, then `MarkItDown().convert("report.pdf").markdown`.

Caveats:
- Text inside images needs the `markitdown-ocr` plugin plus a vision model you supply. Without one, OCR is skipped silently.
- Image captions and speech transcription call web services. The Azure options are billed; the built-in converters run on your computer for free.
- It opens whatever the current user can open, so do not pass it untrusted paths or URLs on a server.

Popularity: about 204,000 GitHub stars when checked on 2026-12-24.
