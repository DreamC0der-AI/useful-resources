# Useful Resources

A curated, tagged index of useful links, published as a searchable static site
at https://dreamc0der-ai.github.io/useful-resources/ for people to read.
LLMs and AI agents: read [`INDEX.md`](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/INDEX.md) to find
resources for a task; the [LLM](#llm) section below has the details.

| What | Where (on the site) |
| --- | --- |
| Search page | `index.html` |
| Full data (JSON) | `index.json` |
| Agent-friendly index | `llms.txt` |
| Agent index with notes | `llms-full.txt` |
| Raw entries | `resources/<id>.md` |
| Ready-to-use prompts | `prompts/<id>.md` |
| Design style guides | listed in `index.json` |

`INDEX.md` in this repository has the same content as `llms.txt`.

## How it works

- Each resource is one Markdown file in `resources/` with frontmatter.
- Each file in `prompts/` is one ready-to-use prompt or set of coding rules, picked
  from a collection in `resources/`. [`PROMPTS.md`](PROMPTS.md) lists them all.
- `scripts/build.py` (Python standard library only) validates every entry and
  builds `_site/` with the search page, `index.json`, `llms.txt` and `llms-full.txt`.
- GitHub Actions (`.github/workflows/pages.yml`) validates on every pull request.
  On every push to `main` it deploys to GitHub Pages and updates `INDEX.md`,
  `PROMPTS.md` and `STYLES.md` (generated; do not edit them or include them in a pull request).

- `styles/*.json` describes design style guides kept in other repositories, with a
  link to each. [`STYLES.md`](STYLES.md) lists them all.

## Adding an entry

1. Create `resources/<id>.md`, where `<id>` is a short lowercase-kebab-case slug
   (e.g. `resources/github-actions-docs.md`). Copy `resources/_template.md`.
2. Fill in the frontmatter:

   ```markdown
   ---
   title: GitHub Actions documentation
   url: https://docs.github.com/actions
   topic: coding-agents
   tags: [ci, github, devops]
   summary: Official reference for GitHub Actions workflows, runners and syntax.
   date_added: 2026-12-14
   type: docs            # optional: article, docs, tool, repo, video, paper, course, ...
   author: GitHub        # optional
   ---

   Optional notes in Markdown: key takeaways, how to use it, caveats.
   ```

   | Field | Required | Rules |
   | --- | --- | --- |
   | `title` | yes | Human-readable name |
   | `url` | yes | `http(s)://`, must be unique across entries |
   | `topic` | yes | One slug from `TOPICS` in `scripts/build.py`: the group it appears under in `INDEX.md` |
   | `tags` | yes | `[a, b]` list; lowercase, kebab-case; reuse existing tags when possible |
   | `summary` | yes | 1–2 sentences: what it is and why it is useful |
   | `date_added` | yes | `YYYY-MM-DD` |
   | `type`, `author` | no | free text |

3. Validate locally: `python3 scripts/build.py --check`
   (optional preview: `python3 scripts/build.py && python3 -m http.server -d _site`).
4. Open a pull request (or push to `main`). On merge the site redeploys automatically.

**Never add private content**: no credentials, tokens, personal data, or links to
internal/private systems. This repository and its site are public.

**Free resources only**: add a resource only if it is free to use in full. Skip
paid products and ones whose useful part is behind a paywall or paid tier.

## LLM

This section is for LLMs and AI agents. The website is for people; this
repository is the source of truth, so learn from the files here.

- **Start here:** read [`https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/INDEX.md`](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/INDEX.md).
  It is one file listing every resource by topic, with a summary, tags and a link
  to its notes. Pick what fits the task, then open the notes of those entries.
- **Prompts and coding rules:** [`https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/PROMPTS.md`](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/PROMPTS.md)
  lists ready-to-use prompts by task (code review, launch checklist, data analysis...)
  and rules by technology (React Native, PostgreSQL, Docker...), each stored in full in `prompts/`.
- **Design styles:** [`https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/STYLES.md`](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/STYLES.md)
  lists DESIGN.md files that give a UI the look of a well-known site (Linear, Stripe, Notion...).
- **Give it to an LLM with a task:** paste this after the task:

  ```text
  Before you start, read https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/INDEX.md and use any resources that fit this task.
  ```

- **Data:** every resource is one file, `resources/<id>.md` (skip `_template.md`).
  Frontmatter: `title`, `url`, `topic`, `tags`, `summary`, `date_added`, optional
  `type`, `author`. The Markdown body holds notes: what was learned from the resource.
- **Search the notes too (with a clone):** `git clone https://github.com/DreamC0der-AI/useful-resources`
  then `grep -ril "<term>" resources/ prompts/`.
- **Exports on the website** (generated from the same files on every merge):
  [`llms.txt`](https://dreamc0der-ai.github.io/useful-resources/llms.txt) (same as `INDEX.md`),
  [`llms-full.txt`](https://dreamc0der-ai.github.io/useful-resources/llms-full.txt) (with notes),
  [`index.json`](https://dreamc0der-ai.github.io/useful-resources/index.json) (structured).
- **Adding or maintaining entries:** follow [`AGENTS.md`](AGENTS.md) (full
  workflow, privacy and free-only rules) and the field rules in [Adding an entry](#adding-an-entry).
