#!/usr/bin/env python3
"""Build the resource index.

Reads resources/*.md (YAML-style frontmatter + optional markdown notes) and writes
into the output directory (default: _site/):

  index.json     machine-readable list of every resource
  llms.txt       compact plain-text index for LLM agents
  llms-full.txt  every resource including its notes
  resources/     each source .md copied as-is
  index.html     the static search page (copied from site/)

Standard library only. Use `--check` to validate entries without writing.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES_DIR = ROOT / "resources"
SITE_SRC = ROOT / "site"
REPO_URL = "https://github.com/DreamC0der-AI/useful-resources"
RAW_URL = "https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main"

REQUIRED = ["title", "url", "tags", "summary", "date_added"]
OPTIONAL = ["type", "author"]
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def parse_scalar(raw):
    raw = raw.strip()
    if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in "\"'":
        return raw[1:-1]
    return raw


def parse_frontmatter(text, path):
    if not text.startswith("---\n"):
        raise ValueError(f"{path}: missing frontmatter (file must start with '---')")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError(f"{path}: unterminated frontmatter")
    head, body = text[4:end], text[end + 4:].lstrip("\n")
    data, key = {}, None
    for line in head.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line.startswith(("  - ", "- ")) and key:
            data.setdefault(key, [])
            if not isinstance(data[key], list):
                raise ValueError(f"{path}: '{key}' mixes scalar and list")
            data[key].append(parse_scalar(line.split("- ", 1)[1]))
            continue
        m = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if not m:
            raise ValueError(f"{path}: cannot parse line: {line!r}")
        key, val = m.group(1), m.group(2).strip()
        if val.startswith("[") and val.endswith("]"):
            data[key] = [parse_scalar(v) for v in val[1:-1].split(",") if v.strip()]
        elif val in ("", ">", "|"):
            data[key] = [] if val == "" else ""
        else:
            data[key] = parse_scalar(val)
    return data, body.strip()


def load_entries():
    entries, errors, seen_urls = [], [], {}
    for path in sorted(RES_DIR.glob("*.md")):
        if path.name.startswith("_"):
            continue
        rel = path.relative_to(ROOT).as_posix()
        try:
            data, notes = parse_frontmatter(path.read_text(encoding="utf-8"), rel)
        except ValueError as e:
            errors.append(str(e))
            continue
        slug = path.stem
        if not SLUG_RE.match(slug):
            errors.append(f"{rel}: filename must be lowercase-kebab-case")
        for k in REQUIRED:
            if not data.get(k):
                errors.append(f"{rel}: missing required field '{k}'")
        unknown = set(data) - set(REQUIRED) - set(OPTIONAL)
        if unknown:
            errors.append(f"{rel}: unknown field(s) {sorted(unknown)}")
        if isinstance(data.get("tags"), str):
            data["tags"] = [data["tags"]]
        data["tags"] = sorted({t.strip().lower() for t in data.get("tags", []) if t.strip()})
        if data.get("date_added") and not DATE_RE.match(str(data["date_added"])):
            errors.append(f"{rel}: date_added must be YYYY-MM-DD")
        url = data.get("url", "")
        if url and not url.startswith(("http://", "https://")):
            errors.append(f"{rel}: url must start with http(s)://")
        if url in seen_urls:
            errors.append(f"{rel}: duplicate url (also in {seen_urls[url]})")
        seen_urls[url] = rel
        entry = {"id": slug}
        entry.update({k: data[k] for k in REQUIRED + OPTIONAL if k in data})
        entry["notes"] = notes
        entry["source"] = rel
        entries.append(entry)
    entries.sort(key=lambda e: (e.get("date_added", ""), e["id"]), reverse=True)
    return entries, errors


def render_llms(entries, full):
    lines = [
        "# Useful Resources",
        "",
        "> A curated, tagged index of useful links. Machine-readable data: index.json.",
        "> Each entry: title, url, tags, summary, date_added (+ optional type, author, notes).",
        "",
        f"Source repository (canonical; read the LLM section of README.md first): {REPO_URL}#llm",
        f"Raw entry files: {RAW_URL}/resources/<id>.md",
        "",
        f"Total resources: {len(entries)}",
        "",
    ]
    tags = sorted({t for e in entries for t in e["tags"]})
    if tags:
        lines += ["Tags: " + ", ".join(tags), ""]
    lines += ["## Resources", ""]
    for e in entries:
        lines.append(f"- [{e['title']}]({e['url']}): {e['summary']} "
                     f"(tags: {', '.join(e['tags'])}; added {e['date_added']})")
        if full and e["notes"]:
            lines += ["", "  " + e["notes"].replace("\n", "\n  "), ""]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "_site"))
    ap.add_argument("--check", action="store_true", help="validate only")
    args = ap.parse_args()

    entries, errors = load_entries()
    if errors:
        print("Validation failed:", *errors, sep="\n  ", file=sys.stderr)
        sys.exit(1)
    print(f"{len(entries)} resource(s) valid")
    if args.check:
        return

    out = Path(args.out)
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(SITE_SRC, out)
    shutil.copytree(RES_DIR, out / "resources")
    payload = {
        "name": "Useful Resources",
        "repository": REPO_URL,
        "llm_guide": f"{REPO_URL}#llm",
        "count": len(entries),
        "tags": sorted({t for e in entries for t in e["tags"]}),
        "resources": entries,
    }
    (out / "index.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "llms.txt").write_text(render_llms(entries, full=False), encoding="utf-8")
    (out / "llms-full.txt").write_text(render_llms(entries, full=True), encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Wrote site to {out}")


if __name__ == "__main__":
    main()
