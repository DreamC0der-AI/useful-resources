---
title: Unlimited-OCR — read a very long document in one go
url: https://github.com/baidu/Unlimited-OCR
topic: documents-data
tags: [ocr, pdf, documents, multilingual, hugging-face, computer-vision, python, open-source]
summary: MIT-licensed OCR model from Baidu that reads dozens or hundreds of pages in a single request, so text and tables that continue across pages stay connected. It needs an NVIDIA graphics card.
date_added: 2026-12-24
type: model
author: Baidu
---

**When to use it:** long scanned books, contracts or reports where page-by-page OCR loses the thread, and you have an NVIDIA GPU. Without one, use [MinerU](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/mineru.md) or [Docling](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/docling.md).

- Try it: [Hugging Face demo](https://huggingface.co/spaces/baidu/Unlimited-OCR-2). Do not upload private files.
- Weights: `baidu/Unlimited-OCR-2`, loaded with Transformers and `trust_remote_code=True`, which runs code from the model repository.
- `model.infer(...)` reads one page image and `model.infer_multi(...)` reads a list of page images in order. Convert a PDF to images first; the README has the code (PyMuPDF, 300 dpi).
- For regular use, the README recommends serving it with its own build of SGLang.

Caveats:
- The project tested it on an 80 GB card and gives memory-saving settings. A smaller page window needs less memory but joins text across pages less well.
- Released in June 2026, version 2 in October, so expect changes. The accuracy claims are the project's own.

Popularity: about 34,000 GitHub stars when checked on 2026-12-24.
