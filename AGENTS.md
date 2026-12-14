# Agent guide

## Searching
Read `index.json` (fields: id, title, url, tags, summary, date_added, type, author,
notes) or `llms.txt`. Match the query against title, summary, tags and notes; return
title + url + one-line reason.

## Adding a resource someone shared
1. Open the link and read it. Decide whether it is public. If it looks private
   (credentials, tokens, personal data, internal or access-restricted URLs, signed
   or expiring links), do NOT commit it; warn the requester instead.
2. Check `resources/` for the same URL; update the existing entry instead of duplicating.
3. Write `resources/<kebab-id>.md` following `resources/_template.md` and the
   README field rules. Reuse existing tags (see the `tags` list in `index.json`).
   Summary: factual, 1–2 sentences. Notes: key takeaways.
4. Run `python3 scripts/build.py --check`.
5. Commit on a branch, open a PR, merge once CI is green. Pages redeploys on merge.
