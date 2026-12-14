# Useful Resources

A curated, tagged index of useful links, published as a searchable static site
and as machine-readable files that AI agents can read.

| What | Where (on the site) |
| --- | --- |
| Search page | `index.html` |
| Full data (JSON) | `index.json` |
| Agent-friendly index | `llms.txt` |
| Agent index with notes | `llms-full.txt` |
| Raw entries | `resources/<id>.md` |

## How it works

- Each resource is one Markdown file in `resources/` with frontmatter.
- `scripts/build.py` (Python standard library only) validates every entry and
  builds `_site/` with the search page, `index.json`, `llms.txt` and `llms-full.txt`.
- GitHub Actions (`.github/workflows/pages.yml`) validates on every pull request
  and deploys to GitHub Pages on every push to `main`.

## Adding an entry

1. Create `resources/<id>.md`, where `<id>` is a short lowercase-kebab-case slug
   (e.g. `resources/github-actions-docs.md`). Copy `resources/_template.md`.
2. Fill in the frontmatter:

   ```markdown
   ---
   title: GitHub Actions documentation
   url: https://docs.github.com/actions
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
   | `tags` | yes | `[a, b]` list; lowercase, kebab-case; reuse existing tags when possible |
   | `summary` | yes | 1–2 sentences: what it is and why it is useful |
   | `date_added` | yes | `YYYY-MM-DD` |
   | `type`, `author` | no | free text |

3. Validate locally: `python3 scripts/build.py --check`
   (optional preview: `python3 scripts/build.py && python3 -m http.server -d _site`).
4. Open a pull request (or push to `main`). On merge the site redeploys automatically.

**Never add private content**: no credentials, tokens, personal data, or links to
internal/private systems. This repository and its site are public.

## For agents

Fetch `llms.txt` (compact) or `index.json` (structured) from the site and search
title, summary, tags and notes. See `AGENTS.md` for the maintenance workflow.
