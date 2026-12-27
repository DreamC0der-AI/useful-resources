---
title: Word-synced captions for vertical video
group: visual-media
use_when: adding captions timed to the voice to a Short, Reel or TikTok, or fixing captions hidden by the app's buttons
source: shorts-studio-skills
original_title: Captions, green screen, voice-synced, Shorts-safe (captions skill)
author: fahniazz (Shorts Studio Skills, MIT)
edited: Turned into a tool-neutral spec; the original renderer's commands and options removed.
---

Make captions for this vertical video. Video: [FILE]. Script: [FILE or paste]. Language: [LANGUAGE].

## 1. Time the words

Get a time for each word from the final audio, for example with Whisper or faster-whisper with word timestamps. Then correct the spelling and names from the script, and keep the times. Listen to three places in the video to confirm the times match.

## 2. Group them

- 2 or 3 words at a time.
- Never across the end of a sentence, a comma or a pause of about 0.3 seconds.
- Never end on a small word such as "the", "of" or "with".
- Never split a name. Avoid a lonely single word unless it is the point.
- Keep the script's punctuation unless I ask you to remove it.

## 3. Look

- White capitals in a heavy font such as Arial Black, black outline, solid shadow down and to the right.
- Letter height about 3.2% of the frame height, centered, with the middle of the letters at 71.5% of the height.
- Widest line 68% of the frame width. Shrink one long word to fit instead of letting it run out.
- For a script without capitals, such as Chinese or Arabic, use a heavy font made for it and group by meaning, not by word count.

## 4. Motion

Each caption appears on the frame its first word is spoken, grows from 85% to 106% to 100% in 5 frames, and stays until the next. After a pause, it leaves 0.25 seconds after its last word.

## 5. Keep it clear of the app

For YouTube Shorts, treat these areas as covered: the right 16% of the width, the bottom 25% of the height and the top 8%. Measure the caption at its largest moment in the pop, not at rest. If one enters a covered area, make it smaller or move it up a little.

## 6. Deliver

- By default, a separate clip with a transparent background (ProRes 4444) with the same size, frame rate and number of frames as the film, so it can still be edited. If the editor cannot use it, use pure green (#00FF00) and keep the shadow solid, because a soft one leaves a green edge.
- A preview with film, captions and sound.
- An SRT or JSON file with text and times.
- Burn the captions into the film only if I ask.

## 7. Check

Take frames with the widest captions, draw the covered areas in red and look at them. Read the whole caption list for split names and bad breaks. Confirm that both clips have the same frame count.
