---
title: Crawl4AI — turn websites into clean Markdown or JSON
url: https://github.com/unclecode/crawl4ai
topic: web-data
tags: [web-scraping, crawler, markdown, structured-data, rag, llm, python, docker, open-source]
summary: Apache-2.0 Python crawler that opens pages in a real browser and returns clean Markdown for an LLM, or structured JSON picked out with CSS rules. The library is free with no account or key.
date_added: 2026-12-24
type: tool
author: unclecode
---

**When to use it:** collecting pages that need JavaScript, or feeding a website to an LLM. For large, regular crawls of simple pages, [Scrapy](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/scrapy.md) is lighter.

```bash
pip install -U crawl4ai
crawl4ai-setup
```

```python
import asyncio
from crawl4ai import AsyncWebCrawler

async def main():
    async with AsyncWebCrawler() as crawler:
        result = await crawler.arun(url="https://example.com")
        print(result.markdown)

asyncio.run(main())
```

Main features:
- **Fit Markdown** removes menus and footers (`PruningContentFilterLXML`, `BM25ContentFilter` for a question).
- **`JsonCssExtractionStrategy`** extracts fields without an LLM, so it is fast and free.
- **Deep crawl** follows links breadth first, depth first or best first, and can resume.
- `arun_many` handles many URLs at once, and there is a Docker server.

Caveats:
- The README starts with Crawl4AI Cloud, a paid service with a free monthly allowance. You do not need it: go to "Run Crawl4AI yourself". This index recommends only the free library.
- Follow each site's terms and robots.txt, and crawl slowly.

Popularity: about 89,000 GitHub stars when checked on 2026-12-24.
