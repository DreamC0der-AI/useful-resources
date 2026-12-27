---
title: AI Pose & Character Gallery (AI 角色参考与合成工作台) — reference images for AI characters
url: https://github.com/anhao/ai-pose-gallery-zh
topic: images-diagrams
tags: [image-generation, characters, pose-reference, reference-images, character-design, comfyui, mcp, agent-skills, controlnet, chinese]
summary: Free searchable library of reference images for AI art, with 1,439 mannequin poses (each with a depth map), 3,224 outfits, 1,499 faces and hairstyles, and 1,000 character sheets. Works as a website in Chinese, English or Thai, a no-key MCP server, a ComfyUI plugin and agent skills. Most images are for personal, non-commercial use only.
date_added: 2026-12-27
type: repo
author: Anhao, with original galleries by ギア (@giaaibusi)
---

**When to use it:** you want an AI image of a person in a set pose, outfit or hairstyle that is hard to describe in words, or the same character across many images. Give the image model a picture for each part. For images you may use commercially, take [Shisei](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/shisei.md) instead (CC0).

## Ways in

- **Website:** https://ai-pose-gallery.anhao.app/ (browse, filter by category and camera angle, download).
- **MCP server, no install, no key:** `claude mcp add --transport http ai-pose-gallery https://ai-pose-gallery.anhao.app/mcp`. In Codex: `codex mcp add ai-pose-gallery --url https://ai-pose-gallery.anhao.app/mcp`. Other clients: add that URL as a streamable HTTP server.
- **ComfyUI plugin:** run `git clone --depth 1 https://github.com/anhao/ai-pose-gallery-zh.git` inside `ComfyUI/custom_nodes`, then restart. It adds four nodes (pose, outfit, portrait, all three combined). Turn on `use_depth` to get a map for ControlNet Depth.
- **Agent skills:** folders in `skills/`, each with a `catalog.csv` to grep. Link them instead of copying, because they point to images in the repo. The full repo is about 6.8 GB, so prefer the MCP server for a few images.

## MCP tools

All are read-only, and search works in Chinese and English.

- `get_gallery_stats`: valid categories, angles and hairstyles. Call it first.
- `search_poses`, `search_costumes`, `search_portraits`, `search_characters`: add `include_preview: true` to see up to 4 thumbnails.
- `get_item_detail`: full-size links and all angles of one item.
- `compose_character_recipe`: ordered image links plus a prompt for character + pose, or face + outfit + pose.
- `build_character_sheet_prompt`: a prompt for a character sheet in one of four layouts.

## Its prompts, in this index

They work with any image model, without this gallery:

- [Character sheet with front, side and back views](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/character-turnaround-sheet.md)
- [Combine face, outfit and pose references into one image](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/combine-character-references.md)

## Also useful

- [Local ComfyUI setup for face + outfit + pose](https://raw.githubusercontent.com/anhao/ai-pose-gallery-zh/b32ad4dbb17cedd50ff4735730bc8f076552dbda/docs/comfyui-local.md) (in Chinese) with its [Qwen Image Edit 2509 workflow](https://raw.githubusercontent.com/anhao/ai-pose-gallery-zh/b32ad4dbb17cedd50ff4735730bc8f076552dbda/src/workflows/qwen_image_edit_2509_3img.api.json). The author reports 25 to 30 seconds per image on a 12 GB graphics card. Tip from it: feed only the face and outfit as pixel references, or the result copies the mannequin's joints.
- The website can also generate images, but with your own API key (Gemini, OpenAI, Qwen, Doubao), which costs money, or free with a local ComfyUI. Browsing and searching need no key.

## Caveats

- **Licenses differ.** The code is MIT, but that does not cover the images. The repo's skills say the original pose, outfit and portrait images are for personal creative reference, not commercial use, although the README also calls the portraits CC0. The 1,000 character sheets are for personal study and lawful art, not resale. The CharaDB anime outfits may not be redistributed or used for real people or minors. The 57 historical Chinese outfits come from Shisei and are CC0.
- **Some of it is 18+.** Suggestive poses and lingerie are hidden by default. Leave `include_nsfw` off, and skip the skills named `-sexy` and `-couple`.
- Of the character sheets, 990 are women and 10 are men.
- Do not use it to imitate a real person.
- Not run here: these notes come from reading the repo.
