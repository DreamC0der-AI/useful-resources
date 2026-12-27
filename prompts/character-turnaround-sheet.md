---
title: Character sheet with front, side and back views (image)
group: visual-media
use_when: generating a character reference sheet (turnaround) with an image model, to keep one character's face and outfit the same across later images
source: ai-pose-gallery-zh
original_title: buildMcpCharacterSheetPrompt (functions/mcp/prompts.ts)
author: Anhao (MIT license)
edited: turned from code into a fill-in template, with the four layouts as options and the sample character removed
---

Fill in the blanks, keep one layout and one style, and send the result to an image model. Leave out lines that do not apply.

## Prompt

Create a landscape ${aspect ratio of the layout} (2K HD) character reference sheet. ${style} ${backdrop of the layout}

[Layout]
${layout text}

[Reference rules] Keep one of these two lines:
- With reference images: ${number} reference image(s) attached: preserve the subject's face shape, facial features, skin tone, hairstyle, and visible outfit consistently across every view. Do not copy reference backgrounds, watermarks, text, or collage borders.
- Without: 100% original adult character; do not depict real celebrities or copyrighted IP.

[Character and outfit (visual reference only, do not print this text)]
- Adult ${male or female}, age ${age}, height ${height}
- Body proportions: ${body type}
- Face, hair and makeup: ${appearance}
- Complete outfit and accessories: ${every garment with its color, cut and fabric, plus shoes and accessories}

[Strict constraints]
- Same person, same face, same hairstyle and same outfit in every view. No second person, bad hands, or extra limbs.
- No watermarks, logos, or handheld props.
- ${constraint of the layout}

## Layouts

**Outfit sheet, 3:2 (1536x1024).** The most useful one for dressing the character again later.
- Backdrop: Seamless warm off-white / light-gray studio backdrop.
- Layout: Left ~55%: full-body standing 3-view turnaround (front, side, back) of the EXACT same character from head to shoes, equal height, relaxed natural stance, both feet on the floor. Right ~45%: neat thin-bordered grid showing ghost-mannequin garment breakdowns (no human body or plastic mannequin): outfit front, outfit back, collar and seam detail, fabric texture, accessories, footwear, and a 5-swatch color palette strip.
- Constraint: Short clean top-left title per right module only; no bottom captions, and no text on the color swatches.

**Six panels, 16:9 (1536x864).** No text. Best when the face matters from several angles.
- Backdrop: Pure seamless warm-white backdrop.
- Layout: Six vertical panels left to right: 1) full-body front view, head to shoes, relaxed stance; 2) full-body side profile, exact same height and baseline; 3) full-body back view showing the back of the hair and outfit; 4) front head and shoulders close-up; 5) three-quarter head and shoulders close-up; 6) side profile head and shoulders close-up.
- Constraint: Absolute zero text, labels, or borders anywhere in the image.

**Four panels, 3:2 (1536x1024).** No text. One large portrait plus the turnaround.
- Backdrop: Smooth matte light-gray studio backdrop.
- Layout: Left ~40%: large chest-up hero portrait facing the camera with authentic eyes, hair strands, and collar details. Right ~60%: three full-body standing views side by side (front, side profile, back) aligned on the same floor baseline.
- Constraint: Zero text, captions, numbers, or rulers anywhere.

**Classic profile sheet, 4:3 (1536x1152).** With a printed profile, for a story or game document.
- Backdrop: Clean warm off-white editorial paper background.
- Layout: Left column (~24%): clean profile sidebar printing ONLY these fields: Name: ${name}, Age: ${age}, Height: ${height}, Region: ${region}, Occupation: ${occupation}, Hobbies: ${hobbies}, Personality: ${personality}. Center column (~52%): full-body front, side, and back turnaround standing on a subtle height proportion scale. Right column (~24%): 3 stacked close-up boxes (face and expression, key garment or accessory detail, footwear).
- Constraint: Keep printed typography crisp and error-free; no extra clutter.

## Styles

- Photo: Clean high-end fashion lookbook / apparel catalog studio photography, soft even studio lighting, authentic natural skin texture without plastic airbrushing.
- Anime: Top-tier 2.5D Japanese game artbook character sheet style (refined cel-shading blended with painterly light, not a real photo), soft even lighting.
