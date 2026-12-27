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
| `INDEX.md` | The map an LLM reads first: names everything and links to one list per topic. Generated on `main` by GitHub Actions: never edit it or add it to a PR. |
| `index/` | The lists: `tools-<topic>.md`, `prompts-<group>.md`, `rules-<area>.md`, `styles-<group>.md`, `blocks-<group>.md`, with a direct link for each item. Generated like `INDEX.md`. |
| `prompts/<id>.md` | One ready-to-use prompt per file, taken from a collection in `resources/`: frontmatter + the prompt text. Files named `rules-*` are coding rules for one technology. |
| `PROMPTS.md` | The prompts and coding rules part of the map. Generated on `main` like `INDEX.md`: never edit it or add it to a PR. |
| `styles/<source>.json` | Design style guides in one other repository: a description of each and a link to a fixed version. |
| `STYLES.md` | The design styles part of the map. Generated on `main` like `INDEX.md`: never edit it or add it to a PR. |
| `blocks/<source>.json` | Ready-made animated video blocks, or 3D looks with code, in one other repository: a description of each and a link to a fixed version. |
| `resources/_template.md` | Template for new entries (not a resource). |
| `scripts/build.py` | Validates entries and builds the site (Python standard library only). |
| `site/` | Search page source (HTML/CSS). |
| `.github/workflows/pages.yml` | Validates PRs, deploys the site and updates `INDEX.md`, `PROMPTS.md`, `STYLES.md` and `index/` on push to `main`. |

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
   open the lists that fit the task, then the `notes`, prompt or rules files they link to.
2. **Full-text search with a clone.** `grep -ril "<term>" resources/ prompts/` (skip
   `_template.md`), then read the matches.
3. **Generated exports on the site**, built from the same files on every merge:
   `llms.txt` (same as `INDEX.md`), `llms-full.txt` (with notes), `index.json` (structured:
   id, title, url, topic, tags, summary, date_added, type, author, notes, source).

Match the query against title, summary, tags and notes. Answer with title + url +
a one-line reason, and use the notes for detail.

## Adding a resource someone shared

1. Open the link and analyze what is really in it, not just its front page: for a
   repository, look through its files. Decide whether it is public. If it looks private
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
   Summary: factual, 1–2 sentences. Name what people will search for, such as the
   languages a voice tool speaks: an LLM may decide from the summary alone. If the entry
   covers a task the topic's description in `TOPICS` does not mention, add it there.
   Notes: key takeaways.
4. Unwrap it: see below. This applies to every resource, not only prompt libraries.
5. Run `python3 scripts/build.py --check`.
6. Commit on a branch, open a PR, merge once CI is green. Pages redeploys on merge.

## Keeping the index short

Tools that LLMs read pages with often cut off or summarize a long page, so an item in a
long list gets missed. Every generated index file must stay under `MAX_INDEX_BYTES`;
`--check` fails otherwise. When a list gets there, split its topic, group or area in
`scripts/build.py`. When `INDEX.md` gets there, shorten the previews of names in it.

## Unwrapping a resource

A link does not help an LLM find the one thing it needs inside. So for every new
resource, bring what is useful inside it into this index:

- **A collection** (prompts, style guides, skills, templates, examples, links): make
  its items findable one by one, as below.
- **A single tool, model, article or course:** there is nothing to split. Put what
  someone needs to use it in the entry's notes: install and first commands, main
  features, key takeaways, limits.

For the items of a collection:

- **Prompts and rules** go into `prompts/`: see the next section.
- **Design style guides** go into `styles/<source>.json`: write your own one-line
  description from the file itself, not from the collection's README, which can be
  out of date. Looks for whole films use a `film-*` group and need no `mode` or `primary`.
- **Animated video blocks** go into `blocks/<source>.json`, with a `group` from
  `BLOCK_GROUPS` in `scripts/build.py`. They are listed for LLMs only, not on the website.
  `INDEX.md` has one link for all video looks and blocks, to the map in `index/video.md`.
- **Links to other tools or articles:** add the good ones as entries of their own,
  under the same free-only and privacy rules.
- **Anything else:** add a folder and a generated list in the same way if there are
  many items, or a list with direct links in the entry's notes if there are few.

Copy text only when the license of that item allows it; check the item itself, not
just the repository. Otherwise describe it in your own words and link to it, at a
fixed commit if it is on GitHub, so that it cannot change after you checked it.

## Unwrapping prompts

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
   area: one-slug-from-RULE_AREAS   # only for group coding-rules, where it is required
   use_when: completes "Use when: ..."
   source: id of the collection's entry in resources/
   original_title: Title in the collection
   author: contributor-name
   edited: what was changed, if anything
   ---

   The prompt text, unchanged unless `edited` says so.
   ```
5. Mention in the collection's own entry in `resources/` that its best items are here.
