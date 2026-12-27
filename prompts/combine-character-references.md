---
title: Combine face, outfit and pose references into one image
group: visual-media
use_when: giving an image model several reference pictures (a character sheet or face, an outfit, a pose) and wanting one image that takes the right thing from each
source: ai-pose-gallery-zh
original_title: buildMcpRecipePrompt (functions/mcp/prompts.ts)
author: Anhao (MIT license)
edited: turned from code into a fill-in template; the attaching steps and the clause for an outfit without an outfit picture are reworded
---

1. Attach the pictures in this order: character sheet or face, then outfit, then pose. Skip what you do not have.
2. Keep only the lines for the pictures you attached, and number the images in the order attached.
3. Add one style, or leave the style line out to follow the references.

## Prompt

Generate one cohesive ${photorealistic portrait image or character illustration} based on the ${number} reference image(s) in order:

• Character Sheet (Image ${n}): Multi-view turnaround & outfit breakdown sheet of one single character, NOT multiple people. Strictly preserve the character's face, hairstyle, body proportions, and complete outfit, hosiery, footwear, and accessories. Do not copy grid lines, swatches, or text labels — output a single cohesive artwork.

• Subject (Image ${n}): Preserve the face shape, facial features, hairstyle (${hairstyle}), hair color, and uniform skin tone across face and exposed skin.

• Outfit (Image ${n}): Dress the character in the complete outfit and accessories shown in Image ${n} (${outfit in a few words}), faithfully matching every color, cut, fabric texture, and accessory.

• Pose & Framing (Image ${n}): Follow the body pose and camera angle in Image ${n} (${pose}, ${camera angle}). Use Image ${n} strictly as pose/composition guidance — render a realistic/styled character wearing the outfit from Image ${outfit or character image number}, never a gray 3D mannequin or depth map surface.

• Style: ${style} Balanced anatomy, natural hands, cohesive lighting.

No text, labels, watermarks, or collage borders in the final image.

## Which lines to keep

- **Character Sheet** or **Subject**, not both: use Subject when the picture is a single portrait.
- With a character sheet and a separate outfit picture, replace "and complete outfit, hosiery, footwear, and accessories" with "and skin tone; replace the outfit with the costume reference below".
- With a portrait and no outfit picture, add to the Subject line: "Keep visible clothing from Image 1; do not copy mannequin surfaces from the pose reference."

## Styles

- Portrait photo: Commercial portrait photography, 85mm lens, natural soft lighting, authentic skin texture and fabric details, 8k crisp detail.
- Magazine: East Asian fashion magazine editorial photography, clean minimal studio backdrop, refined color grading emphasizing tailoring and facial beauty.
- Film photo: 35mm Fujifilm analog photography, fine film grain, soft warm vintage tones, natural candid light and cinematic atmosphere.
- 2.5D game art: High-detail 2.5D semi-realistic commercial game character illustration, luminous painterly shading, refined facial features and fabric sheen.
- Anime: Refined Japanese anime character illustration, crisp cel-shading with soft painterly gradients, clean vibrant colors.
- Anime film: Theatrical anime film visual quality, luminous volumetric lighting, delicate hair rim-light, clear atmospheric colors.
- 3D render: Next-gen Unreal Engine 5 / Octane 3D character render, realistic subsurface scattering skin shader, cinematic lighting.
- Cyberpunk: Cyberpunk sci-fi aesthetic, rainy night dual-tone neon rim light, futuristic material reflections, cinematic mood.
- White background: Clean full-body character concept illustration on a pure white studio background with even soft lighting showing full outfit structure.
