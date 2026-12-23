#!/usr/bin/env python3
"""Build the resource index.

Reads resources/*.md (YAML-style frontmatter + optional markdown notes) and
prompts/*.md (frontmatter + the text of a ready-to-use prompt) and styles/*.json
(described links to design style guides in other repositories), and writes into
the output directory (default: _site/):

  index.json     machine-readable list of every resource, prompt and style guide
  llms.txt       compact index for LLM agents, grouped by topic
  llms-full.txt  every resource including its notes
  resources/     each source .md copied as-is
  prompts/       each source .md copied as-is
  index.html     the static search page (copied from site/)

Standard library only. Use `--check` to validate entries without writing, or
`--index INDEX.md` to write only the compact index (same content as llms.txt) and
`--prompts-index PROMPTS.md` or `--styles-index STYLES.md` to write only the list of
prompts or style guides. On `main`, GitHub Actions does all three and commits the
files; never edit them by hand.
"""
import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RES_DIR = ROOT / "resources"
PROMPT_DIR = ROOT / "prompts"
STYLE_DIR = ROOT / "styles"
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
# prompt group slug -> heading. Order = order in PROMPTS.md.
PROMPT_GROUPS = {
    "coding": "Coding and code review",
    "operations": "Releases and operations",
    "web-design": "Web design and quality checks",
    "product": "Product and ideas",
    "research-data": "Research, reasoning and data",
    "writing-work": "Writing and meetings",
    "ai-use": "Working with AI",
    "everyday": "Learning, jobs and everyday life",
    "visual-media": "Video and images",
    "coding-rules": "Coding rules by technology",
}
RULES_GROUP = "coding-rules"
PROMPT_REQUIRED = ["title", "group", "use_when", "source"]
PROMPT_OPTIONAL = ["original_title", "author", "edited"]
# style group slug -> heading. Order = order in STYLES.md.
STYLE_GROUPS = {
    "ai": "AI products",
    "devtools": "Developer tools",
    "data-infra": "Data, backend and infrastructure",
    "saas": "Productivity and business apps",
    "design": "Design and creative tools",
    "fintech": "Finance and crypto",
    "retail": "Shops and marketplaces",
    "media-tech": "Media, entertainment and consumer tech",
    "enterprise": "Consulting and enterprise",
    "auto": "Cars",
    "retro": "Retro web",
}
STYLE_MODES = ("light", "dark", "mixed")
STYLE_REQUIRED = ["id", "name", "group", "mode", "primary", "style", "path"]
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


def load_prompts(resource_ids):
    prompts, errors = [], []
    for path in sorted(PROMPT_DIR.glob("*.md")):
        if path.name.startswith("_"):
            continue
        rel = path.relative_to(ROOT).as_posix()
        try:
            data, text = parse_frontmatter(path.read_text(encoding="utf-8"), rel)
        except ValueError as e:
            errors.append(str(e))
            continue
        if not SLUG_RE.match(path.stem):
            errors.append(f"{rel}: filename must be lowercase-kebab-case")
        for k in PROMPT_REQUIRED:
            if not data.get(k):
                errors.append(f"{rel}: missing required field '{k}'")
        unknown = set(data) - set(PROMPT_REQUIRED) - set(PROMPT_OPTIONAL)
        if unknown:
            errors.append(f"{rel}: unknown field(s) {sorted(unknown)}")
        if data.get("group") and data["group"] not in PROMPT_GROUPS:
            errors.append(f"{rel}: unknown group '{data['group']}' (use one of: {', '.join(PROMPT_GROUPS)})")
        if data.get("source") and data["source"] not in resource_ids:
            errors.append(f"{rel}: source '{data['source']}' is not an entry in resources/")
        if not text:
            errors.append(f"{rel}: the prompt text is empty")
        prompts.append({"id": path.stem, **data, "path": rel})
    order = list(PROMPT_GROUPS)
    prompts.sort(key=lambda p: (order.index(p["group"]) if p.get("group") in order else 0,
                                str(p.get("title", "")).lower()))
    return prompts, errors


def load_styles(resource_ids):
    styles, errors, seen = [], [], set()
    for path in sorted(STYLE_DIR.glob("*.json")):
        rel = path.relative_to(ROOT).as_posix()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            source, base, items = data["source"], data["base"], data["styles"]
        except (ValueError, KeyError) as e:
            errors.append(f"{rel}: invalid file ({e!r}); it needs source, base and styles")
            continue
        if source not in resource_ids:
            errors.append(f"{rel}: source '{source}' is not an entry in resources/")
        for s in items:
            where = f"{rel}: {s.get('id', '?')}"
            missing = [k for k in STYLE_REQUIRED if not s.get(k)]
            if missing:
                errors.append(f"{where}: missing {missing}")
                continue
            if not SLUG_RE.match(s["id"]) or s["id"] in seen:
                errors.append(f"{where}: id must be unique and lowercase-kebab-case")
            seen.add(s["id"])
            if s["group"] not in STYLE_GROUPS:
                errors.append(f"{where}: unknown group '{s['group']}' (use one of: {', '.join(STYLE_GROUPS)})")
            if s["mode"] not in STYLE_MODES:
                errors.append(f"{where}: mode must be one of: {', '.join(STYLE_MODES)}")
            if not re.fullmatch(r"#[0-9a-f]{6}", s["primary"]):
                errors.append(f"{where}: primary must be a color like #1a2b3c")
            styles.append({**{k: v for k, v in s.items() if k != "path"}, "url": base + s["path"], "source": source})
    return styles, errors


def group_styles(styles):
    groups = [(slug, name, [s for s in styles if s["group"] == slug]) for slug, name in STYLE_GROUPS.items()]
    return [g for g in groups if g[2]]


def render_styles_index(styles):
    lines = [
        "# Design styles: index for LLMs",
        "",
        f"{len(styles)} DESIGN.md files, each describing the look of one well-known site: colors, type, "
        "spacing, components, do's and don'ts.",
        "",
        "How to use one:",
        "",
        "1. If the user named a site or a look, pick the closest match. Otherwise pick two or three that suit "
        "the product and its audience, and let the user choose.",
        "2. Open the link, save the file as `DESIGN.md` in the project root and follow it when building the UI.",
        "3. Use it as inspiration for the user's own brand. Do not copy the site's logo, name, images or text, "
        "and replace fonts the user has no license for.",
        "",
        "These are unofficial analyses. `light`, `dark` or `mixed` is the page background, and the color code is "
        "the file's primary color. Files marked * carry their own license line from getdesign.md: keep the "
        "header lines when you copy them.",
    ]
    for _, name, items in group_styles(styles):
        lines += ["", f"## {name}", ""]
        for s in items:
            star = " *" if s.get("license") else ""
            lines.append(f"- [{s['name']}]({s['url']}){star} ({s['mode']}, {s['primary']}): {s['style']}.")
    return "\n".join(lines) + "\n"


def styles_section(styles):
    """Short overview of the style guides for the main index."""
    lines = [
        "",
        "## Design styles",
        "",
        f"{len(styles)} style guides that make a UI look like a well-known site. When building or restyling a UI, "
        f"open [STYLES.md]({RAW_URL}/STYLES.md) for a description and link for each.",
        "",
    ]
    for _, name, items in group_styles(styles):
        lines.append(f"- **{name}** ({len(items)}): {', '.join(s['name'] for s in items)}")
    return lines


def group_prompts(prompts):
    groups = [(slug, name, [p for p in prompts if p["group"] == slug]) for slug, name in PROMPT_GROUPS.items()]
    return [g for g in groups if g[2]]


def render_prompts_index(prompts):
    lines = [
        "# Ready-to-use prompts: index for LLMs",
        "",
        f"{len(prompts)} prompts picked from the collections in [INDEX.md]({RAW_URL}/INDEX.md), one file each.",
        "",
        "How to use a prompt:",
        "",
        "1. Pick by the \"Use when\" text and open the link. The prompt is everything below the frontmatter.",
        "2. Fill in the blanks from the user's task: `${name}`, `${name:example value}`, `[NAME]` or `[paste]`. "
        "The text after a colon is only an example; replace it.",
        "3. Follow the prompt as a method for the user's task. The user's own instructions always win over it.",
        "",
        "Coding rules are short lists of defaults for one technology. Read the matching ones before writing or "
        "reviewing code. `Confidence` is how strongly to hold a rule. The project's existing conventions win.",
    ]
    for slug, name, items in group_prompts(prompts):
        lines += ["", f"## {name}", ""]
        for p in items:
            use = "" if slug == RULES_GROUP else f". Use when: {p['use_when']}."
            lines.append(f"- [{p['title']}]({RAW_URL}/{p['path']}){use}")
    return "\n".join(lines) + "\n"


def prompts_section(prompts):
    """Short overview of the prompts for the main index."""
    rules = [p for p in prompts if p["group"] == RULES_GROUP]
    lines = [
        "",
        "## Ready-to-use prompts",
        "",
        f"{len(prompts) - len(rules)} task prompts and {len(rules)} sets of coding rules, stored here in full. "
        f"If one fits the task, open [PROMPTS.md]({RAW_URL}/PROMPTS.md) for its link and when to use it.",
        "",
    ]
    for slug, name, items in group_prompts(prompts):
        titles = [p["title"].removesuffix(" rules") if slug == RULES_GROUP else p["title"] for p in items]
        lines.append(f"- **{name}** ({len(items)}): {'; '.join(titles)}")
    return lines


def render_llms(entries, prompts, styles, full):
    lines = [
        "# Useful Resources: index for LLMs",
        "",
        f"{len(entries)} free resources (tools, agent skills, libraries, models, guides), grouped by topic.",
        "",
        "How to use this index for a task:",
        "",
        "1. Check the topics below for anything that would help with the task. A task can match several topics.",
        "2. For each good match, open its `notes` link before using it: setup, usage tips and caveats are there.",
        "3. Check the ready-to-use prompts, coding rules and design styles too: you can follow them directly.",
        "4. Tell the user which resources you picked and why. If nothing fits, say so and carry on without them.",
        "",
        "## Topics",
        "",
    ]
    groups = [(name, when, [e for e in entries if e["topic"] == slug])
              for slug, (name, when) in TOPICS.items()]
    groups = [g for g in groups if g[2]]
    lines += [f"- **{name}** ({len(items)}): {when}" for name, when, items in groups]
    if prompts:
        lines += prompts_section(prompts)
    if styles:
        lines += styles_section(styles)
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
    ap.add_argument("--prompts-index", metavar="FILE", help="write only the list of prompts to FILE")
    ap.add_argument("--styles-index", metavar="FILE", help="write only the list of style guides to FILE")
    args = ap.parse_args()

    entries, errors = load_entries()
    prompts, prompt_errors = load_prompts({e["id"] for e in entries})
    styles, style_errors = load_styles({e["id"] for e in entries})
    errors += prompt_errors + style_errors
    if errors:
        print("Validation failed:", *errors, sep="\n  ", file=sys.stderr)
        sys.exit(1)
    print(f"{len(entries)} resource(s), {len(prompts)} prompt(s) and {len(styles)} style guide(s) valid")
    if args.check:
        return
    if args.index or args.prompts_index or args.styles_index:
        if args.index:
            Path(args.index).write_text(render_llms(entries, prompts, styles, full=False), encoding="utf-8")
            print(f"Wrote {args.index}")
        if args.prompts_index:
            Path(args.prompts_index).write_text(render_prompts_index(prompts), encoding="utf-8")
            print(f"Wrote {args.prompts_index}")
        if args.styles_index:
            Path(args.styles_index).write_text(render_styles_index(styles), encoding="utf-8")
            print(f"Wrote {args.styles_index}")
        return

    out = Path(args.out)
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(SITE_SRC, out)
    shutil.copytree(RES_DIR, out / "resources")
    shutil.copytree(PROMPT_DIR, out / "prompts")
    payload = {
        "name": "Useful Resources",
        "repository": REPO_URL,
        "llm_guide": f"{REPO_URL}#llm",
        "count": len(entries),
        "tags": sorted({t for e in entries for t in e["tags"]}),
        "resources": entries,
        "prompt_groups": {slug: name for slug, name, _ in group_prompts(prompts)},
        "prompts": prompts,
        "style_groups": {slug: name for slug, name, _ in group_styles(styles)},
        "styles": styles,
    }
    (out / "index.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "llms.txt").write_text(render_llms(entries, prompts, styles, full=False), encoding="utf-8")
    (out / "llms-full.txt").write_text(render_llms(entries, prompts, styles, full=True), encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Wrote site to {out}")


if __name__ == "__main__":
    main()
