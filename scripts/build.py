#!/usr/bin/env python3
"""Build the resource index.

Reads resources/*.md (YAML-style frontmatter + optional markdown notes) and
prompts/*.md (frontmatter + the text of a ready-to-use prompt), styles/*.json
(described links to design style guides in other repositories) and blocks/*.json
(described links to ready-made animated video blocks and 3D looks), and writes into
the output directory (default: _site/):

  index.json     machine-readable list of every resource, prompt, style guide and video block
  llms.txt       short map for LLM agents
  llms-full.txt  every resource including its notes
  resources/     each source .md copied as-is
  prompts/       each source .md copied as-is
  index.html     the static search page (copied from site/)

Standard library only. Use `--check` to validate entries without writing, or
`--indexes DIR` to write only the Markdown indexes into DIR:

  INDEX.md       the map an agent reads first (same content as llms.txt): what
                 exists, and a link to one small list file per topic or group
  index/         the list files, with the direct links
  PROMPTS.md     the prompts part of the map
  STYLES.md      the design styles part of the map
  index/video.md the map of everything for video: film looks, 3D looks, blocks

Every one of these must stay under MAX_INDEX_BYTES, because many agents' tools cut
off or summarize a longer page. On `main`, GitHub Actions writes and commits them;
never edit them by hand.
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
BLOCK_DIR = ROOT / "blocks"
SITE_SRC = ROOT / "site"
REPO_URL = "https://github.com/DreamC0der-AI/useful-resources"
RAW_URL = "https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main"
# Agents' tools were seen to cut a page at about 30,000 characters. Split a topic or group before it gets there.
MAX_INDEX_BYTES = 20_000

# topic slug -> (heading, when an agent should look here). Order = order in the index.
TOPICS = {
    "web-design": ("Web and UI design", "designing, building, restyling or reviewing a website, app screen or dashboard, following official design guidelines, or making a logo and brand"),
    "coding-agents": ("Coding agents and agent tools", "testing or debugging a site in a browser, finding out why a page is slow, letting a chatbot or agent show forms and buttons, running agents in parallel, building or improving an agent, or finding example agent and document-chat apps"),
    "prompting": ("Prompting and using LLMs", "writing, debugging or evaluating prompts, or learning to use LLM apps"),
    "ai-models": ("AI models and model tuning", "running a language model on your own computer, fine-tuning or changing the behavior of an open model, or forecasting market prices"),
    "cad-3d-modeling": ("CAD, 3D modeling and 3D printing", "designing a part or 3D model, writing CAD as code, driving Blender, preparing a 3D print"),
    "game-dev": ("Making and publishing games", "making a 2D or 3D game, 3D on a web page, game physics, realistic light and reflections, explosions, enemy AI, maps, online multiplayer, a game server with accounts and leaderboards, or turning a web app into a desktop or phone app"),
    "game-engines": ("Game engines, Godot add-ons and game templates", "choosing a game engine, letting an agent work in Godot or Unity, starting from a playable template (shooter, city builder, racing, platformer), making a game without code, a visual novel or a VR scene, adding enemies, cameras, terrain, roads or dialogue in Godot, or studying the source of a finished game"),
    "game-3d-assets": ("Game art, 3D assets and 3D capture", "finding free ready-made 3D models, making or animating characters, anime or toon looks, pixel art, trees, materials or textures, or turning photos into 3D"),
    "simulation-robotics": ("Physics simulation and robotics", "simulating physics, realistic flight physics for planes and drones, building a robot arm, or training and testing robots"),
    "video-animation": ("Video, animation and motion graphics", "making or editing a video, short film, explainer or animation, cutting long videos into Shorts, removing pauses and retakes, captions, studying how a video was made, or turning HTML into MP4"),
    "voice-audio": ("Voice and audio", "generating speech, narration or a voiceover in many languages, cloning a voice, making music, songs or game sound effects, dictation, or turning speech into text or subtitles"),
    "images-diagrams": ("Images and diagrams", "generating or editing images with open models, finding pose, outfit or face references for AI characters, or drawing a diagram, flowchart or wireframe"),
    "documents-data": ("Documents, PDFs and OCR", "reading a PDF, scan or photo of text (OCR), converting office files to Markdown, or asking questions about a pile of documents"),
    "web-data": ("Web data, scraping and free APIs", "collecting data from websites, finding a free API or test data, or downloading video, audio or subtitles"),
    "learning": ("Learning to build and finding more", "learning programming or how a technology works by building it, or looking for a list of resources on a topic not covered here"),
    "writing-news": ("Writing and news", "plotting a novel, web novel or script, fixing pacing or flat characters, making Chinese text sound natural, or collecting and summarizing news"),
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
    "visual-media": "Video, images and sound",
    "game-art": "3D characters and toon shading",
    "coding-rules": "Coding rules by technology",
}
RULES_GROUP = "coding-rules"
# area slug -> heading. Splits the coding rules into lists. Order = order in the index.
RULE_AREAS = {
    "frontend": "Web frontend",
    "apps-games": "Mobile, desktop, games and devices",
    "backend": "Backend and APIs",
    "databases": "Databases and search",
    "devops": "Containers, cloud and servers",
    "data-ai": "Data, machine learning and LLM apps",
    "languages": "Languages, libraries and command-line tools",
    "practices": "Testing, quality, security and process",
}
PROMPT_REQUIRED = ["title", "group", "use_when", "source"]
PROMPT_OPTIONAL = ["area", "original_title", "author", "edited"]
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
    "video": "Video frames and slides",
    "film-drawn": "Film looks: painted, hand-drawn, printed, cartoon",
    "film-graphic": "Film looks: graphic, diagram, game, retro film, screen",
    "film-real": "Film looks: documentary, 3D miniature, instruments, data",
    "film-product": "Explainer templates: product launches and viral shorts",
    "film-tech": "Explainer templates: AI, code and tech reviews",
    "film-documentary": "Explainer templates: true crime, essays, books and lessons",
    "film-maps": "Explainer templates: maps, history, war, money",
    "film-science": "Explainer templates: science, machines and 3D cutaways",
}
VIDEO_STYLES = "video"
# Looks for whole films. Their palette changes with the film, so they have no mode or primary color.
FILM_STYLES = ("film-drawn", "film-graphic", "film-real")
# Templates with code from Explainer Video, many modeled on a YouTube channel. No mode or primary color either.
EXPLAINER_STYLES = ("film-product", "film-tech", "film-documentary", "film-maps", "film-science")
# INDEX.md has little room left, so it names only this many styles per group; STYLES.md names all.
# Everything for video (looks and blocks) is one link in INDEX.md, to the map in index/video.md.
STYLE_PREVIEW = 3
STYLE_MODES = ("light", "dark", "mixed")
# block group slug -> heading. Order = order in the index.
BLOCK_GROUPS = {
    "titles": "Titles and text effects",
    "captions-social": "Captions, lower thirds and social cards",
    "transitions": "Scene transitions",
    "charts-code": "Charts, maps, diagrams and code",
    "product-demo": "Product demos, app screens and cursors",
    "chat-logos": "Chats, notifications, logos and end cards",
    "scenes": "Other ready-made scenes",
    "motion-camera": "Small motions and camera moves",
    "hand-drawn": "Hand-drawn marks and highlights",
    "effects": "Effects and reveals",
    "backgrounds": "Backgrounds and textures",
    "3d": "3D scenes and image carousels",
    "cpp-camera": "Camera, film and light",
    "cpp-graphics": "Graphics, screens and patterns",
    "cpp-painting": "Painting and drawing",
    "cpp-print": "Print, paper and textile",
    "cpp-sculpture": "Sculpture, clay and puppets",
    "cpp-materials": "Materials and surfaces",
    "cpp-nature": "Nature, water and weather",
    "cpp-science": "Science and microscopy",
    "cpp-places": "Architecture and surreal scenes",
    "cpp-optics-small": "Glass, lenses and reflections: small scenes",
    "cpp-optics-large": "Glass, lenses and reflections: rooms and landscapes",
}
# Groups of recipes for 3D films in C++, from C++ 3D Styles. The others are HTML blocks from HyperFrames.
CPP_PREFIX = "cpp-"
BLOCK_REQUIRED = ["id", "name", "group", "text", "path"]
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
        if data.get("group") == RULES_GROUP and data.get("area") not in RULE_AREAS:
            errors.append(f"{rel}: coding rules need an 'area' (one of: {', '.join(RULE_AREAS)})")
        if data.get("area") and data.get("group") != RULES_GROUP:
            errors.append(f"{rel}: only coding rules have an 'area'")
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
            film = s.get("group") in FILM_STYLES + EXPLAINER_STYLES
            missing = [k for k in STYLE_REQUIRED if not s.get(k) and not (film and k in ("mode", "primary"))]
            if missing:
                errors.append(f"{where}: missing {missing}")
                continue
            if not SLUG_RE.match(s["id"]) or s["id"] in seen:
                errors.append(f"{where}: id must be unique and lowercase-kebab-case")
            seen.add(s["id"])
            if s["group"] not in STYLE_GROUPS:
                errors.append(f"{where}: unknown group '{s['group']}' (use one of: {', '.join(STYLE_GROUPS)})")
            if not film and s["mode"] not in STYLE_MODES:
                errors.append(f"{where}: mode must be one of: {', '.join(STYLE_MODES)}")
            if not film and not re.fullmatch(r"#[0-9a-f]{6}", s["primary"]):
                errors.append(f"{where}: primary must be a color like #1a2b3c")
            styles.append({**{k: v for k, v in s.items() if k != "path"}, "url": base + s["path"], "source": source})
    return styles, errors


def load_blocks(resource_ids):
    blocks, errors, seen = [], [], set()
    for path in sorted(BLOCK_DIR.glob("*.json")):
        rel = path.relative_to(ROOT).as_posix()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            source, base, items = data["source"], data["base"], data["blocks"]
        except (ValueError, KeyError) as e:
            errors.append(f"{rel}: invalid file ({e!r}); it needs source, base and blocks")
            continue
        if source not in resource_ids:
            errors.append(f"{rel}: source '{source}' is not an entry in resources/")
        for b in items:
            where = f"{rel}: {b.get('id', '?')}"
            missing = [k for k in BLOCK_REQUIRED if not b.get(k)]
            if missing:
                errors.append(f"{where}: missing {missing}")
                continue
            if not SLUG_RE.match(b["id"]) or b["id"] in seen:
                errors.append(f"{where}: id must be unique and lowercase-kebab-case")
            seen.add(b["id"])
            if b["group"] not in BLOCK_GROUPS:
                errors.append(f"{where}: unknown group '{b['group']}' (use one of: {', '.join(BLOCK_GROUPS)})")
            blocks.append({**{k: v for k, v in b.items() if k != "path"}, "url": base + b["path"], "source": source})
    return blocks, errors


def group_blocks(blocks):
    groups = [(slug, name, [b for b in blocks if b["group"] == slug]) for slug, name in BLOCK_GROUPS.items()]
    return [g for g in groups if g[2]]


def group_styles(styles):
    groups = [(slug, name, [s for s in styles if s["group"] == slug]) for slug, name in STYLE_GROUPS.items()]
    return [g for g in groups if g[2]]


def group_prompts(prompts):
    groups = [(slug, name, [p for p in prompts if p["group"] == slug]) for slug, name in PROMPT_GROUPS.items()]
    return [g for g in groups if g[2]]


def group_rules(prompts):
    rules = [p for p in prompts if p["group"] == RULES_GROUP]
    groups = [(slug, name, [p for p in rules if p["area"] == slug]) for slug, name in RULE_AREAS.items()]
    return [g for g in groups if g[2]]


def group_entries(entries):
    groups = [(slug, name, when, [e for e in entries if e["topic"] == slug]) for slug, (name, when) in TOPICS.items()]
    return [g for g in groups if g[3]]


# The Markdown indexes. An agent reads INDEX.md, opens the matching list files in
# index/, and from there the notes, prompts and style guides themselves.
LIST_DIR = "index"
BACK = f"Part of the [Useful Resources index]({RAW_URL}/INDEX.md)."
OPEN_LISTS = ("Names below are only a preview. Open the list link of every row that fits: "
              "it has a direct link to each item.")
PROMPT_HELP = [
    "How to use a prompt:",
    "",
    "1. Pick by the \"Use when\" text and open the link: the prompt itself is in that file, below the frontmatter.",
    "2. Fill in the blanks from the user's task: `${name}`, `${name:example value}`, `[NAME]` or `[paste]`. "
    "The text after a colon is only an example; replace it.",
    "3. Follow the prompt as a method for the user's task. The user's own instructions always win over it.",
]
RULES_HELP = [
    "This page only links to the rules. The rules themselves are in the linked files: open the ones for your "
    "task now, before writing or reviewing code.",
    "",
    "Each file is a short list of defaults for one technology. `Confidence` is how strongly to hold a rule. The project's existing conventions win.",
]
STYLES_HELP = [
    "Each link is a DESIGN.md file describing the look of one well-known site: colors, type, spacing, "
    "components, do's and don'ts.",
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

VIDEO_STYLES_HELP = [
    "Each link is a FRAME.md file: a complete look for 1920x1080 video frames or presentation slides, with "
    "colors, type, components, layouts and do's and don'ts.",
    "",
    "1. Pick one that suits the subject, or offer the user two or three. If the user has a brand, its own colors and fonts win.",
    "2. Open the link, save the file as `frame.md` in the project root and follow it.",
    "3. Sizes in `cqw` are a percentage of the frame width: 1cqw is 19.2px on a 1920px wide frame.",
    "",
    "`light`, `dark` or `mixed` is the background, and the color code is the main color.",
]
FILM_STYLES_HELP = [
    "Each link is a STYLE.md file: the complete look, motion, camera and sound of one kind of film made in code "
    f"(HTML canvas, WebGL, three.js), from [Lemo-Opuscar]({RAW_URL}/resources/lemo-opuscar.md).",
    "",
    "1. Pick one that suits the subject, or offer the user two or three. Demo films: https://lemomo-ai.github.io/lemo-opuscar/",
    "2. Open the link and follow it for the look. The story, characters and shots should be the user's own.",
    "3. To make a whole film with sound, use the Lemo-Opuscar skill: its notes have the setup. The other files a "
    "STYLE.md mentions, such as DEMO.md, are in that repository.",
    "",
    "Free for making films, commercial ones too. Do not republish or sell the STYLE.md files (CC BY-NC 4.0).",
]
EXPLAINER_STYLES_HELP = [
    "Each link is a STYLE.md file: colors, light, shot plan and checks for one video template made in code (three.js, "
    f"WebGL, canvas), from [Explainer Video]({RAW_URL}/resources/explainer-video.md). Free, also for commercial films (MIT).",
    "",
    "1. Pick one by its subject or by the YouTube channel it takes after, or offer the user two or three. "
    "Previews: https://doorlessai.github.io/explainer-video/",
    "2. To render with it, install the Explainer Video skill and name the style: its id is the folder name in the link. "
    "The working code is in the `demo` folder beside STYLE.md.",
    "3. Without the skill, follow STYLE.md for the look. Tell the user's own story, and do not use the channel's name, logo or characters.",
]
CPP_HELP = [
    "Each link is a JSON recipe for one 3D look rendered with C++: how to build the shapes, surface, light and timing, "
    f"what can go wrong, and where its code is. From [C++ 3D Styles]({RAW_URL}/resources/cpp-3d-styles.md), free (MIT).",
    "",
    "1. Pick by name and tags, or offer the user two or three. Films of all of them: https://cpp-3d-styles.petergostev.chatgpt.site/",
    "2. Open the link and read `recipe` and `entry`. The recipe also works as art direction in three.js or Blender.",
    "3. For the working C++, clone the repository and run `python3 styles.py extract 503 ./study`, with the number after `cpp-`.",
]
BLOCKS_HELP = [
    "Each link is the HTML source of one ready-made animation (HTML, CSS and JavaScript, mostly GSAP) for "
    f"[HyperFrames]({RAW_URL}/resources/hyperframes.md), a free tool that turns HTML into MP4. "
    "Use one instead of building the effect from zero.",
    "",
    "1. In a HyperFrames project, install it by the name in code style: `npx hyperframes add <name>`. That also brings its images and other files.",
    "2. Then change its text, colors and timing in the installed file.",
    "3. Outside HyperFrames, read the source to learn how the effect is built. Its timeline is paused, so play it "
    "yourself. Check the license of any image, font or library it loads.",
    "",
    "`(WebGPU)` means the block needs a browser and a GPU that support WebGPU.",
]


def list_path(kind, slug):
    return f"{LIST_DIR}/{kind}-{slug}.md"


def list_link(kind, slug):
    return f"[open list]({RAW_URL}/{list_path(kind, slug)})"


def short_name(title):
    """'Brush — 3D Gaussian splatting...' -> 'Brush'."""
    return re.split(r" — | \(", title)[0]


def entry_line(e):
    return (f"- [{e['title']}]({e['url']}): {e['summary']} "
            f"Tags: {', '.join(e['tags'])}. [notes]({RAW_URL}/{e['source']})")


def prompt_line(p):
    use = "" if p["group"] == RULES_GROUP else f". Use when: {p['use_when']}."
    return f"- [{p['title']}]({RAW_URL}/{p['path']}){use}"


def style_line(s):
    star = " *" if s.get("license") else ""
    look = f" ({s['mode']}, {s['primary']})" if s.get("primary") else ""
    return f"- [{s['name']}]({s['url']}){star}{look}: {s['style']}."


def block_line(b):
    return f"- [{b['name']}]({b['url']}) `{b['id']}`: {b['text']}."


def list_page(heading, intro, lines):
    return "\n".join([f"# {heading}", "", *intro, "", BACK, "", *lines]) + "\n"


def prompts_map(prompts):
    lines = ["### Task prompts", "", "Ready-to-use methods, stored in full. Follow one directly if it fits the task.", ""]
    for slug, name, items in group_prompts(prompts):
        if slug != RULES_GROUP:
            lines.append(f"- **{name}** ({len(items)}), {list_link('prompts', slug)}: "
                         + "; ".join(p["title"] for p in items))
    lines += ["", "### Coding rules by technology", "",
              "Read the matching ones before writing or reviewing code. A task usually matches several rows, "
              "such as backend, databases and containers.", ""]
    for slug, name, items in group_rules(prompts):
        lines.append(f"- **{name}** ({len(items)}), {list_link('rules', slug)}: "
                     + "; ".join(p["title"].removesuffix(" rules") for p in items))
    return lines


def styles_map(styles, preview=None):
    return [f"- **{name}** ({len(items)}), {list_link('styles', slug)}: {', '.join(s['name'] for s in items[:preview])}"
            + (", ..." if preview and len(items) > preview else "")
            for slug, name, items in group_styles(styles)]


def is_video_style(slug):
    return slug == VIDEO_STYLES or slug in FILM_STYLES + EXPLAINER_STYLES


def styles_help(slug):
    if slug in EXPLAINER_STYLES:
        return EXPLAINER_STYLES_HELP
    if slug in FILM_STYLES:
        return FILM_STYLES_HELP
    return VIDEO_STYLES_HELP if slug == VIDEO_STYLES else STYLES_HELP


def blocks_map(blocks, cpp):
    return [f"- **{name}** ({len(items)}), {list_link('blocks', slug)}: "
            + ", ".join(b["name"] for b in items[:6]) + (", ..." if len(items) > 6 else "")
            for slug, name, items in group_blocks(blocks) if slug.startswith(CPP_PREFIX) == cpp]


def video_map(styles, blocks):
    """index/video.md: every look, template and block for making a video, one level below INDEX.md."""
    looks = [s for s in styles if is_video_style(s["group"])]
    return [
        "## Looks and templates", "",
        "A complete style for a whole film: colors, motion, camera, often sound. Pick one first.", "",
        *styles_map(looks, 8), "",
        "## 3D looks in C++", "",
        "Recipes for one 3D look each, with code: materials, light, camera and movement.", "",
        *blocks_map(blocks, True), "",
        "## Animated blocks in HTML", "",
        "Ready-made pieces to put in a video: titles, captions, transitions, charts.", "",
        *blocks_map(blocks, False),
    ]


def render_map(entries, prompts, styles, blocks):
    lines = [
        "# Useful Resources: index for LLMs",
        "",
        f"A map of {len(entries)} free tools and guides, {len(prompts)} ready-to-use prompts and coding rules, "
        f"{len(styles)} design styles and {len(blocks)} video blocks and 3D looks. This page only names them. The links are one step further, in the lists.",
        "",
        "How to use it for a task:",
        "",
        "1. Pick the rows below that clearly match the task, often from more than one section. "
        "If none does, tell the user and carry on without this index.",
        "2. Open the list link of each of those rows.",
        "3. From the lists, open the files that fit: a tool's `notes`, a prompt or a set of rules. "
        "**The useful content is in those files, not here or in the lists.** You are not done until you have read them.",
        "4. Tell the user what you picked and why.",
        "",
        "If your tool returns a summary instead of this page, ask it again for the exact \"open list\" links of the "
        "rows that match your task, then open those.",
        "",
        "## Tools and guides",
        "",
    ]
    for slug, name, when, items in group_entries(entries):
        lines.append(f"- **{name}** ({len(items)}), {list_link('tools', slug)}. For {when}. "
                     f"Has: {', '.join(short_name(e['title']) for e in items)}")
    if prompts:
        lines += ["", "## Prompts and coding rules", "", *prompts_map(prompts)]
    sites = [s for s in styles if not is_video_style(s["group"])]
    looks = len(styles) - len(sites)
    if looks or blocks:
        cpp = sum(b["group"].startswith(CPP_PREFIX) for b in blocks)
        lines += ["", "## Video looks, templates and animated blocks", "",
                  f"- **For any video or animation made with code**, [open list]({RAW_URL}/{LIST_DIR}/video.md): "
                  f"{looks} film looks and explainer templates (watercolor, anime, newsreel, blueprint, paper collage, maps, "
                  f"true crime, 3D cutaway, in the manner of Kurzgesagt, Vox or 3Blue1Brown), {cpp} 3D looks with C++ code "
                  f"(materials, light, water, clay, paint) and {len(blocks) - cpp} HTML blocks (titles, captions, transitions, "
                  "charts, maps, product demos, cursors, backgrounds). That page leads to a list for each kind."]
    if sites:
        lines += ["", "## Design styles", "",
                  "Style guides that give a UI the look of a well-known site. Names are examples.", "",
                  *styles_map(sites, STYLE_PREVIEW)]
    return "\n".join(lines) + "\n"


def render_indexes(entries, prompts, styles, blocks):
    """Every generated Markdown index: path -> text."""
    pages = {
        "INDEX.md": render_map(entries, prompts, styles, blocks),
        "PROMPTS.md": list_page("Ready-to-use prompts and coding rules", [OPEN_LISTS], prompts_map(prompts)),
        "STYLES.md": list_page("Design styles", [OPEN_LISTS], styles_map(styles)),
    }
    if blocks or any(is_video_style(s["group"]) for s in styles):
        pages[f"{LIST_DIR}/video.md"] = list_page("Video looks, templates and animated blocks", [OPEN_LISTS], video_map(styles, blocks))
    for slug, name, when, items in group_entries(entries):
        intro = [f"For {when}.", "",
                 "This page only describes the tools. Open the `notes` link of each good match before you recommend or use it: "
                 "setup, usage tips and caveats are there."]
        pages[list_path("tools", slug)] = list_page(name, intro, [entry_line(e) for e in items])
    for slug, name, items in group_prompts(prompts):
        if slug != RULES_GROUP:
            pages[list_path("prompts", slug)] = list_page(f"Prompts: {name}", PROMPT_HELP, [prompt_line(p) for p in items])
    for slug, name, items in group_rules(prompts):
        pages[list_path("rules", slug)] = list_page(f"Coding rules: {name}", RULES_HELP, [prompt_line(p) for p in items])
    for slug, name, items in group_styles(styles):
        pages[list_path("styles", slug)] = list_page(
            f"Design styles: {name}", styles_help(slug), [style_line(s) for s in items])
    for slug, name, items in group_blocks(blocks):
        pages[list_path("blocks", slug)] = list_page(
            f"{'3D looks in C++' if slug.startswith(CPP_PREFIX) else 'Video blocks'}: {name}",
            CPP_HELP if slug.startswith(CPP_PREFIX) else BLOCKS_HELP, [block_line(b) for b in items])
    return pages


def render_full(entries, prompts, styles, blocks):
    """Everything in one file, with the notes, for agents that can take a long page."""
    lines = ["# Useful Resources: full text", "",
             f"Every resource with its notes, then links to every prompt, design style and video block. The short map is {RAW_URL}/INDEX.md."]
    for _, name, _, items in group_entries(entries):
        lines += ["", f"## {name}", ""]
        for e in items:
            lines.append(entry_line(e))
            if e["notes"]:
                lines += ["", "  " + e["notes"].replace("\n", "\n  "), ""]
    for slug, name, items in group_prompts(prompts):
        lines += ["", f"## Prompts: {name}", "", *(prompt_line(p) for p in items)]
    for _, name, items in group_styles(styles):
        lines += ["", f"## Design styles: {name}", "", *(style_line(s) for s in items)]
    for _, name, items in group_blocks(blocks):
        lines += ["", f"## Video blocks and 3D looks: {name}", "", *(block_line(b) for b in items)]
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(ROOT / "_site"))
    ap.add_argument("--check", action="store_true", help="validate only")
    ap.add_argument("--indexes", metavar="DIR", help="write only the Markdown indexes into DIR")
    args = ap.parse_args()

    entries, errors = load_entries()
    prompts, prompt_errors = load_prompts({e["id"] for e in entries})
    styles, style_errors = load_styles({e["id"] for e in entries})
    blocks, block_errors = load_blocks({e["id"] for e in entries})
    errors += prompt_errors + style_errors + block_errors
    pages = {} if errors else render_indexes(entries, prompts, styles, blocks)
    errors += [f"{name}: {len(text.encode())} bytes, over the limit of {MAX_INDEX_BYTES}; split this topic or "
               "group in scripts/build.py" for name, text in pages.items() if len(text.encode()) > MAX_INDEX_BYTES]
    if errors:
        print("Validation failed:", *errors, sep="\n  ", file=sys.stderr)
        sys.exit(1)
    print(f"{len(entries)} resource(s), {len(prompts)} prompt(s), {len(styles)} style guide(s) and {len(blocks)} video block(s) valid")
    if args.check:
        return
    if args.indexes:
        dest = Path(args.indexes)
        if (dest / LIST_DIR).exists():
            shutil.rmtree(dest / LIST_DIR)
        for name, text in pages.items():
            (dest / name).parent.mkdir(parents=True, exist_ok=True)
            (dest / name).write_text(text, encoding="utf-8")
        print(f"Wrote {len(pages)} index files to {dest}")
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
        "block_groups": {slug: name for slug, name, _ in group_blocks(blocks)},
        "blocks": blocks,
    }
    (out / "index.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (out / "llms.txt").write_text(pages["INDEX.md"], encoding="utf-8")
    (out / "llms-full.txt").write_text(render_full(entries, prompts, styles, blocks), encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Wrote site to {out}")


if __name__ == "__main__":
    main()
