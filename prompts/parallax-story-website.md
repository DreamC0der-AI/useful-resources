---
title: Scroll-driven parallax story website
group: web-design
use_when: building an immersive one-page site where layered images move at different speeds as the visitor scrolls
source: gemini-demolab
original_title: nano-banana-parallax
author: Google Gemini team (Apache 2.0)
edited: shortened and reworded; works with any image generator that can return a transparent background; the original's helper scripts are linked, not included
---

# Scroll-driven parallax story website

Build a self-contained static site in which each scene is a stack of full-screen images at different depths. Scrolling moves the camera through them. You need an image generator that can return transparent PNGs, or layered images from the user. Without either, tell the user before you start.

## 1. Plan every scene before generating an image

Unless the user says otherwise, plan 5 or 6 scenes: an opening cover, at least 3 different story scenes, and a finale. For each one, write down:

- **Three depth planes.** Back (`z-scene`): the full scene with its main landmark. Middle (`z-mid`): a grounded object that runs off the bottom or a side edge. Near (`z-near`): something close to the lens along one or two outer edges, such as foliage or a doorway, moving 2 to 3 times faster than the back. Use only two planes where a third would crowd a close-up.
- **The sightline.** Where the landmark sits, and that no nearer layer covers it.
- **The copy pocket.** A calm area such as sky, wall or water, tall enough for the headline and the last line of text on both 16:10 and 16:9 screens.
- **The way out.** One continuous camera move into the next scene: forward through an opening, sideways past a column, up past a ledge, or through doors that close and reopen. The object that hides the swap must cover the screen fully and leave in the same direction it was moving. Do not slide a prop in and back out of the same edge.

Vary the framing from scene to scene.

**Cover:** show no navigation at the top of the page. Put a giant title between the back plane and a nearer plane, so that a foreground shape overlaps part of the letters while the title stays readable. Once scrolling starts, reveal only the brand name top left and one or two buttons top right.

## 2. Set the look and the words

- Write one sentence that fixes medium, surface, palette and light direction, and use it in every image prompt. Example: "35mm documentary photograph in soft morning light, weathered oak, warm stoneware, cool slate sky, gentle film grain".
- Take reference images from the user as inspiration for that sentence only. Do not feed other people's images to the generator.
- Choose typefaces that suit the subject instead of a default serif.
- Give each scene a headline of 4 to 8 words that says why this matters to the visitor, then one or two plain sentences. Do not describe what the photo already shows.
- Avoid small labels above headlines, numbered chapters, "scroll to explore" cues, version stamps and mood words such as "quiet" or "whisper".

## 3. Make the images, one layer at a time

1. **Back plane first**, opaque, 16:9, at the highest resolution you can get, up to 3840 x 2160:

   > Full-frame edge-to-edge 16:9 [style sentence] of [complete scene, with the landmark in its planned place]. Keep [copy pocket] tall, calm and free of treelines, high horizons or busy detail, and keep [foreground corner] understated so a separate foreground layer can frame the view.

2. **Look at the result before going on.** Check that the landmark is clear, and trace where the lowest line of text falls on a 1366x768 screen. If a horizon or busy detail sits there, make the image again now.
3. **Middle and near planes**, with a transparent background and the back plane as the reference image:

   > Matching the exact camera height, real-world scale, light direction and palette of the reference image: a close-up foreground [object] resting believably off the bottom edge in [open zone] of the 16:9 frame, kept within the bottom 35% of the height. Everything above it completely empty and transparent. Realistic contact shadows, no white rim light, RGBA PNG.

   > Matching the exact lighting, color temperature and haze of the reference image: close-up foreground [element] anchored along [outer edge] and running off that edge of the 16:9 frame, leaving the other 72-78% completely empty and transparent. Crisp natural silhouette, dark ambient shadows, no white rim light, RGBA PNG.

4. Check each cutout's transparency for halos and stray pixels, then export to WebP.

Make images one or two at a time to stay within rate limits. Keep API keys in environment variables, never in the site.

## 4. Build the stage

- Use one fixed full-screen stage over a tall spacer. Put all layers of a scene in one shared 16:9 container that covers the screen with 6 to 10% to spare, so they stay aligned.
- Compute every position, visibility and active state from scroll progress alone, so scrolling back reverses everything.
- Give each plane its own speed. Add slight opposite movement with the mouse, turned off on touch screens and with `prefers-reduced-motion`.
- Let a cutout move further out past the edge it touches, but never so far in that its cut border shows.
- Size type by both width and height, such as `clamp(2rem, min(3.2vw, 5.2dvh), 4rem)`, so text shrinks on short laptop screens.
- Show the next scene only while something hides the swap: masked inside the solid part of the moving object, or behind closed doors. Keep both scenes at full opacity meanwhile, to avoid ghosting.
- Hide a layer only when it is off screen or fully covered. Keep at most 6 large images active at once, and decode later ones in advance.
- Wire every button to a real scroll target or a `<dialog>`.
- Prefer dark or light text on a calm area to shadows. If contrast is still short, put a soft radial gradient behind the text with no visible edge.

## 5. Check it

Support `?p=0.44` in the URL to open the page at a given scroll position, and take screenshots at 1440x900, 1366x768 and 390x844, plus one run with reduced motion. Include frames just before, at the start of, and during every transition.

- Text contrast, measured on the pixels behind it: at least 4.5:1, or 3:1 for large type. The part of the cover title tucked behind the foreground is the one exception.
- The last line of text clears horizons and foreground objects at both laptop sizes.
- Each scene could pass for one photo from one camera. Redo or rescale any layer with the wrong angle, scale or ground contact.
- Compare each scene with its bare back plane: no layer hides a face, peak or other landmark.
- No flash of the next scene before a transition, no layer popping out of view, no empty edges.

Fix what fails and check again. Deliver only the static files, without raw images or screenshots.

## Helper scripts and more image prompts

In the original repository, Apache 2.0, for Node.js and the Gemini API:

- [layer_pipeline.mjs](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/scripts/layer_pipeline.mjs): generate, clean and export layers, and measure contrast
- [qa_capture.mjs](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/scripts/qa_capture.mjs): take the screenshots and check contrast
- [Prompt recipes](https://github.com/google-gemini/demolab/blob/19edd061dae1c4d792928177b7b8a16f0de8e7b6/skills/nano-banana-parallax/references/prompt-recipes.md): window frames, doors, transition objects and troubleshooting
