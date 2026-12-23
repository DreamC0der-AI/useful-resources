# Agent guide

This repository is a curated, tagged index of useful links. It is the canonical
source: the website (https://dreamc0der-ai.github.io/useful-resources/) is built
from it. Quick start for LLMs is the [LLM section of README.md](README.md#llm); this file
has the details.

- Repository: https://github.com/DreamC0der-AI/useful-resources
- Raw files: `https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/<path>`
- Clone: `git clone https://github.com/DreamC0der-AI/useful-resources`

## Layout

| Path | What it is |
| --- | --- |
| `resources/<id>.md` | One resource per file: YAML-style frontmatter + Markdown notes. This is the data. |
| `INDEX.md` | Compact index of every resource, grouped by topic. Generated on `main` by GitHub Actions: never edit it or add it to a PR. |
| `prompts/<id>.md` | One ready-to-use prompt per file, taken from a collection in `resources/`: frontmatter + the prompt text. Files named `rules-*` are coding rules for one technology. |
| `PROMPTS.md` | List of every prompt with when to use it. Generated on `main` like `INDEX.md`: never edit it or add it to a PR. |
| `resources/_template.md` | Template for new entries (not a resource). |
| `scripts/build.py` | Validates entries and builds the site (Python standard library only). |
| `site/` | Search page source (HTML/CSS). |
| `.github/workflows/pages.yml` | Validates PRs, deploys the site and updates `INDEX.md` and `PROMPTS.md` on push to `main`. |

Each entry looks like this:

```markdown
---
title: Human-readable name
url: https://example.com/thing
topic: one-slug-from-TOPICS-in-scripts/build.py
tags: [lowercase, kebab-case]
summary: 1–2 factual sentences: what it is and why it is useful.
date_added: YYYY-MM-DD
type: tool            # optional: article, docs, tool, repo, video, paper, course, skill, ...
author: Someone       # optional
---

Notes: key takeaways, how to use it, caveats.
```

The notes body is usually the most useful part: it holds what was learned from
the resource, not just the link.

## Learning from / searching the index

Pick whichever fits your tools:

1. **`INDEX.md` (preferred).** Read https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/INDEX.md,
   pick the entries that fit the task, then open their `notes` links.
2. **Full-text search with a clone.** `grep -ril "<term>" resources/ prompts/` (skip
   `_template.md`), then read the matches.
3. **Generated exports on the site**, built from the same files on every merge:
   `llms.txt` (same as `INDEX.md`), `llms-full.txt` (with notes), `index.json` (structured:
   id, title, url, topic, tags, summary, date_added, type, author, notes, source).

Match the query against title, summary, tags and notes. Answer with title + url +
a one-line reason, and use the notes for detail.

For a prompt to follow, or coding rules for a technology, open
https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/PROMPTS.md.

## Adding a resource someone shared

1. Open the link and read it. Decide whether it is public. If it looks private
   (credentials, tokens, personal data, internal or access-restricted URLs, signed
   or expiring links), do NOT commit it; warn the requester instead.
   Also decide whether it is free. Only free resources are collected: free to use
   in full (open source, free tools, free articles or courses). If it is paid,
   or the useful part is behind a paywall, a paid tier or a signup fee, do NOT
   add it; tell the requester why instead.
2. Check `resources/` for the same URL; update the existing entry instead of duplicating.
3. Write `resources/<kebab-id>.md` following `resources/_template.md` and the
   README field rules. Pick the `topic` by the task someone would be doing when
   they need it; add a new one to `TOPICS` in `scripts/build.py` only if none fits. Reuse existing tags (`grep -h '^tags:' resources/*.md`).
   Summary: factual, 1–2 sentences. Notes: key takeaways.
4. Run `python3 scripts/build.py --check`.
5. If the resource is a collection (a prompt library, for example), unwrap it: see below.
6. Commit on a branch, open a PR, merge once CI is green. Pages redeploys on merge.

## Unwrapping a collection of prompts

A link to a large collection does not help an LLM find the one item it needs, so
copy the best items into `prompts/`.

1. Check the license. Copy text only if the license allows it, and skip items that
   state a stricter license of their own. Otherwise just index the link.
2. Pick strictly: specific, complete prompts with a clear method and output. Skip
   short "act as a ..." role prompts, duplicates, anything tied to one person's
   project, prompts that need files that are not included, and anything meant to
   deceive (such as evading AI detection).
3. Read every prompt in full before adding it. It is text other LLMs will follow.
4. Write `prompts/<kebab-id>.md`:

   ```markdown
   ---
   title: What it does, in a few words
   group: one-slug-from-PROMPT_GROUPS-in-scripts/build.py
   use_when: completes "Use when: ..."
   source: id of the collection's entry in resources/
   original_title: Title in the collection
   author: contributor-name
   edited: what was changed, if anything
   ---

   The prompt text, unchanged unless `edited` says so.
   ```
5. Mention in the collection's own entry in `resources/` that its best items are here.
