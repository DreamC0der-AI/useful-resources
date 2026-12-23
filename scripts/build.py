#!/usr/bin/env python3
"""Build the resource index.

Reads resources/*.md (YAML-style frontmatter + optional markdown notes) and writes
into the output directory (default: _site/):

  index.json     machine-readable list of every resource
  llms.txt       compact index for LLM agents, grouped by topic
  llms-full.txt  every resource including its notes
  resources/     each source .md copied as-is
  index.html     the static search page (copied from site/)

Standard library only. Use `--check` to validate entries without writing, or
`--index INDEX.md` to write only the compact index (same content as llms.txt).
On `main`, GitHub Actions does that and commits INDEX.md; never edit it by hand.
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

# topic slug -> (heading, when an agent should look here). Order = order in the index.
TOPICS = {
    "web-design": ("Web and UI design", "designing, building, restyling or reviewing a website, app screen or dashboard"),
    "coding-agents": ("Coding agents and agent tools", "testing or debugging in a browser, running agents in parallel, building or improving an agent"),
    "prompting": ("Prompting and using LLMs", "writing, debugging or evaluating prompts, or learning to use LLM apps"),
    "ai-models": ("AI models and model tuning", "choosing, running, fine-tuning or modifying an open model"),
    "cad-3d-modeling": ("CAD, 3D modeling and 3D printing", "designing a part or 3D model, scripting CAD, driving Blender, preparing a 3D print"),
    "game-3d-assets": ("Games, 3D assets and 3D capture", "making a game, characters, trees, materials or textures, or turning photos into 3D"),
    "simulation-robotics": ("Physics simulation and robotics", "simulating physics or training and testing robots"),
    "video-animation": ("Video, animation and motion graphics", "making or editing a video, animation, motion graphics or visual effects"),
    "voice-audio": ("Voice and audio", "generating speech, narration or a cloned voice"),
    "writing-news": ("Writing and news", "polishing text or collecting and summarizing news"),
}
REQUIRED = ["title", "url", "topic", "tags", "summary", "date_added"]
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
        if data.get("topic") and data["topic"] not in TOPICS:
            errors.append(f"{rel}: unknown topic '{data['topic']}' (use one of: {', '.join(TOPICS)}; "
                          "or add one to TOPICS in scripts/build.py)")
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
        "# Useful Resources: index for LLMs",
        "",
        f"{len(entries)} free resources (tools, agent skills, libraries, models, guides), grouped by topic.",
        "",
        "How to use this index for a task:",
        "",
        "1. Check the topics below for anything that would help with the task. A task can match several topics.",
        "2. For each good match, open its `notes` link before using it: setup, usage tips and caveats are there.",
        "3. Tell the user which resources you picked and why. If nothing fits, say so and carry on without them.",
        "",
        "## Topics",
        "",
    ]
    groups = [(name, when, [e for e in entries if e["topic"] == slug])
              for slug, (name, when) in TOPICS.items()]
    groups = [g for g in groups if g[2]]
    lines += [f"- **{name}** ({len(items)}): {when}" for name, when, items in groups]
    for name, _, items in groups:
        lines += ["", f"## {name}", ""]
        for e in items:
            lines.append(f"- [{e['title']}]({e['url']}): {e['summary']} "
                         f"Tags: {', '.join(e['tags'])}. [notes]({RAW_URL}/{e['source']})")
            if full and e["notes"]:
                lines += ["", "  " + e["notes"].replace("\n", "\n  "), ""]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "_site"))
    ap.add_argument("--check", action="store_true", help="validate only")
    ap.add_argument("--index", metavar="FILE", help="write only the compact LLM index to FILE")
    args = ap.parse_args()

    entries, errors = load_entries()
    if errors:
        print("Validation failed:", *errors, sep="\n  ", file=sys.stderr)
        sys.exit(1)
    print(f"{len(entries)} resource(s) valid")
    if args.check:
        return
    if args.index:
        Path(args.index).write_text(render_llms(entries, full=False), encoding="utf-8")
        print(f"Wrote {args.index}")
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
