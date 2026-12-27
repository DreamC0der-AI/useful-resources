---
title: Audit a page for the AI-generated look
group: web-design
use_when: a page looks AI-made or generic and you need to know why and what to fix first
source: design-anti-slop
original_title: Post-generation audit
author: Prathamesh Agrawal (MIT)
edited: shortened, with the 25 patterns from the skill's catalog summarized in the text
---

Review the page the user shares (screenshot, URL or code). Find what makes it interchangeable with other AI-made pages, and rank the fixes by impact, not by ease. Do all three passes. Do not edit anything unless asked.

## Pass 1: message (most important)

- C1 Headline that fits any company ("Build the future of work")
- C2 Filler verbs: seamlessly, empower, unlock, supercharge, streamline
- C3 Sections a competitor could copy word for word
- C4 Abstract illustration or fake mock instead of the real product
- C5 No point of view: swap the logo and it is a competitor's page
- C6 Precise numbers with no source ("3x faster", "10,000+ teams")
- C7 Missing or generic loading, empty, error, disabled and focus states

## Pass 2: structure

- S1 Centered hero with two buttons and a logo row
- S2 Three equal feature cards, each with an icon, short title and one line
- S3 Strip of faded customer logos
- S4 Testimonials that read as invented
- S5 Bento grid of mixed tiles that fill space
- S6 Same padding, radius, shadow and height everywhere, so nothing stands out
- S7 Dashboard sidebar that is an ungrouped list of generic items
- S8 Row of four identical metric cards
- S9 Chart with no axes, time range, source or question it answers

## Pass 3: looks

- V1 Purple or indigo gradient
- V2 One sans-serif at one weight doing every job
- V3 Gradient-filled headline
- V4 Same large corner radius on everything
- V5 Default outline icons, all treated alike
- V6 Same light shadow on every card
- V7 Blurred gradient blobs or glows
- V8 Glass cards on a purple background
- V9 Plastic-looking 3D illustrations

## Before you flag something

Looks and structure patterns are only a problem when nobody chose them. Do not flag a purple page for a purple brand, real customers' logos with attribution, a centered hero above real content, or a bento grid where every tile carries real content.

How to weigh what is left:
- Nothing: say plainly that the page is fine, and why.
- One or two looks issues only: undistinctive but fine. Mention them briefly.
- Any structure issue: worth fixing.
- Any message issue, above all C1, C4 or C5: lead with it, whatever else you found.

## Output

1. **Verdict** in one line: generic, partly generic (say in which layer), or not generic.
2. **What works**, 1 to 3 honest lines.
3. **What reads as generic**, 2 to 5 items, message first, then structure, then looks. For each:
   - Pattern ID and a one-line description
   - Where: the exact place on the page
   - Why it matters for this design
   - Fix: a direction or a question for the user, not a decree. "Does color carry meaning here?" is better than "use teal".
4. **The one change with the most leverage**, usually in message or structure.

If the message is hollow and edits cannot save it, say so and suggest starting again from a proper brief. Describe, do not scold.
