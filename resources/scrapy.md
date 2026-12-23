---
title: Scrapy — the standard Python framework for crawling websites
url: https://github.com/scrapy/scrapy
topic: web-data
tags: [web-scraping, crawler, structured-data, python, automation, open-source]
summary: BSD-licensed Python framework for crawling many pages and saving the data as JSON, CSV or into a database. Mature since 2010, with request limits, retries, robots.txt support and export built in.
date_added: 2026-12-24
type: tool
author: Zyte and contributors
---

**When to use it:** a crawler you will run again and again over many pages. For one page, or pages drawn by JavaScript, [Crawl4AI](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/crawl4ai.md) is easier.

Start (Python 3.11+):

```bash
pip install scrapy
scrapy shell "https://quotes.toscrape.com"      # try selectors live
scrapy startproject myproject
scrapy crawl quotes -O quotes.json              # run a spider named quotes
```

A spider is one class with `start_urls` and a `parse` method that yields dictionaries and follows links. The [tutorial](https://docs.scrapy.org/en/latest/intro/tutorial.html) builds one step by step.

Tips:
- Keep `ROBOTSTXT_OBEY = True`, and set `DOWNLOAD_DELAY` or turn on AutoThrottle.
- Scrapy does not run JavaScript. First look for the JSON request behind the page, which is often easier; otherwise add the scrapy-playwright plugin.
- Follow each site's terms.

Popularity: about 66,000 GitHub stars when checked on 2026-12-24.
