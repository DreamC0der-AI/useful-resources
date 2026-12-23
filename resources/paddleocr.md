---
title: PaddleOCR — text recognition in 100+ languages
url: https://github.com/PaddlePaddle/PaddleOCR
topic: documents-data
tags: [ocr, pdf, documents, multilingual, chinese, computer-vision, tables, python, open-source]
summary: Apache-2.0 OCR toolkit that reads text from photos, scans and PDFs in 100+ languages, with strong Chinese, English and Japanese. Small models run on a CPU, phone or in the browser, and larger ones turn whole documents into Markdown or JSON.
date_added: 2026-12-24
type: tool
author: PaddlePaddle (Baidu)
---

**When to use it:** text in photos, signs, screens, receipts or labels, documents in Chinese or mixed languages, or OCR built into an app.

Pick a part:
- **PP-OCRv6:** finds and reads lines of text. One model covers 50 languages. Sizes from 1.5M to 34.5M parameters.
- **PP-StructureV3:** converts a document to Markdown or JSON with the position of each part.
- **PaddleOCR-VL-1.8 (0.9B):** a small vision model for tables, formulas, seals, and bent or skewed pages.
- **PaddleOCR.js:** runs in the browser.

Start: install PaddlePaddle or Transformers as the engine first ([quick start](https://github.com/PaddlePaddle/PaddleOCR/blob/main/docs/quick_start.en.md)), then:

```bash
python -m pip install "paddleocr[all]"
paddleocr ocr -i photo.png
paddleocr pp_structurev3 -i page.png
```

Caveat: the toolkit is free, and the hosted API on its website is a separate service. The benchmark claims are the project's own.

Popularity: about 95,000 GitHub stars when checked on 2026-12-24.
