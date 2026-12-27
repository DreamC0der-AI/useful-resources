---
title: Hand-drawn line art animation in SVG
group: visual-media
use_when: making an animated ink drawing, walking line figures or a calm illustrated scene for a web page or video
source: line-art-animation
original_title: Line-art animation: skill, style, motion and scene guides
author: JDhruv14 (line-art-animation, MIT)
edited: Condensed from four files; library function names removed so it works without the kit.
---

Build an animated line drawing of [SCENE] in SVG and TypeScript or JavaScript. One thin ink line on warm paper, drawn live, sharp at any size.

## Order of work

1. Fix the look: pen, paper color, figure proportions, one or two accent colors.
2. Build **one figure or one corner** and show it before building the rest. A whole set made at once looks generic.
3. Make it move, then compose the scene.
4. Check frame by frame, zoomed in, before you show it.

## Pen and paper

- Draw figures about 95 units tall with a line of about 1.35 units. Buildings and figures share the same line weight on screen; details use 0.4 to 0.6 of it.
- Ink `#1c1c1c` on paper `#fdfcf8`, not pure black on pure white. Round line ends. A very slight wobble.
- Lines curve a little; nothing is ruler-straight. No gradients on objects, only for sky and light.

## Figures

- A small oval head without a face, about 1/9.5 of the height for adults and 1/6 for children. Hair, hats and clothes give character.
- **An arm or leg is two open strokes** that do not meet at the end, over a paper-colored fill. This makes it look drawn by hand; closed tubes look like vector art.
- Work out the legs first, even under a coat, then draw the hem from the front knee and both ankles so the cloth opens with the step.
- Buildings are seen straight from the front. Put the detail there: roof tiles, window bars, signs, pots, a bicycle. Leave large areas of paper empty.

## Motion

- **Feet stay planted.** Move the body by exactly the distance the standing foot slides back under it. Never animate a walk with free sine waves.
- The back foot peels off at the heel; the swinging foot stays low. Adults take about 2 steps per second, running children about 4.
- Sleeves, bags, scarves, lanterns and curtains hang on springs or pendulums, moved by wind and by the person carrying them.
- Wheels turn by distance divided by radius. Feet stay on the pedals.
- Nothing is ever fully still: breathing, a tail flick, a bird that hops every 1 to 4 seconds at random.
- If a day passes in 30 seconds, people still walk at normal speed. Speed up the sky and how often people arrive.

## Scene

- A card with rounded corners on a page whose color never changes.
- Layers from the back: sky, trees, buildings, street, walkers sorted by how near they are, foreground, falling petals, light.
- **Night turns the drawing around:** pale ink on indigo paper, with warm light from windows and lamps on a screen-blended layer. Windows light up one by one.
- Clicks make the world react: someone tips a hat, a cat stretches, birds scatter. Moving the pointer makes wind. No buttons in the scene.

## Check

Add a way to step time by hand. Look at strips of frames of everything that moves: sliding feet, limbs that pop, cloth that ignores the legs. It should run at 60 frames per second: create each element once and update only its attributes. Respect the reduced motion setting. For video, render frame by frame from fixed times and random seeds.

If I gave you a reference, match its medium and timing, but invent new characters and activities.
