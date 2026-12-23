---
title: Open Notebook — a private NotebookLM you run yourself
url: https://github.com/lfnovo/open-notebook
topic: documents-data
tags: [research, notes, rag, documents, podcast, self-hosted, local-first, ollama, docker, open-source]
summary: MIT-licensed, self-hosted alternative to Google NotebookLM. Add PDFs, videos, audio and web pages, then search them, ask questions with cited answers, and make podcasts with one to four speakers.
date_added: 2026-12-24
type: tool
author: Luis Novo
---

**When to use it:** you want to study or question a pile of sources without sending them to Google. It works with 20+ model providers, and with local models through [Ollama](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/ollama.md) nothing has to be paid for.

Start (needs Docker):

```bash
mkdir open-notebook && cd open-notebook
curl -o docker-compose.yml https://raw.githubusercontent.com/lfnovo/open-notebook/main/docker-compose.yml
# put a long random OPEN_NOTEBOOK_ENCRYPTION_KEY in a .env file here
docker compose up -d
```

Open http://localhost:8502, go to **Models**, add a provider and choose the default models.

- The interface is available in Chinese, English, Japanese and many other languages.
- It has a REST API for automation.

Caveats:
- By default there is no password, and the ports are open to your network. On a shared network, change the two port lines to `127.0.0.1:8502:8502` and `127.0.0.1:5055:5055`.
- With a paid provider such as OpenAI you pay for its usage.

Popularity: about 43,000 GitHub stars when checked on 2026-12-24.
