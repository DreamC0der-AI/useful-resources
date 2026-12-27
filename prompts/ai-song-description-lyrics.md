---
title: Write a song for an AI music model (description and tagged lyrics)
group: visual-media
use_when: turning an idea into a full song for ACE Music, ACE-Step, YuE or a similar AI music generator, with a style description and lyrics it can sing
source: ace-music-v1-flash
edited: Written for this index, based on the advice in the ACE Music V1 Flash prompting guide.
---

Turn my idea into the two texts an AI music model needs: a **description** of the sound, and **lyrics** with section tags. If I did not say, choose a genre, voice, language and length that fit, and tell me what you chose.

## 1. Description

Write one to three sentences in English, even when the lyrics are in another language. Cover, in this order:

1. Genre, as specific as possible: "bossa nova", not "relaxing music". At most one blend.
2. Voice: gender, range and manner, such as "breathy female vocal". For no singing, write "instrumental".
3. The two to four instruments that carry the song, and how they are played.
4. Mood, and how the energy changes from start to end.
5. Production: "lo-fi", "wide and spacious", "dry and close".
6. Tempo, if it matters.

Describe what a listener hears. Do not name real artists or songs. Remove contradictions such as "slow, high-energy".

## 2. Lyrics

- Start each section with a tag and a short arrangement note: `[Verse 1 - Soft Male Vocal, Piano Only]`, `[Chorus - Full Band, Stacked Harmonies]`.
- Use the notes to shape the song: where the drums enter, who sings, where it drops back.
- One sung phrase per line. Keep lines in a section close in length, and short enough to sing in one breath.
- Write the chorus out in full every time it returns.
- A tag with no lines under it is an instrumental passage: `[Guitar Solo - Slow, Bluesy]`.
- Put backing vocals in parentheses: `(oh yeah)`. Spell out sounds: `Na na na`.
- Everything outside the tags may be sung, so leave out comments, numbering and emoji.
- For an instrumental, give only a list of tags in order, with no lines.
- Match the words to the length. About three minutes is two verses, a pre-chorus, two or three choruses and a bridge. Too many words get rushed; too few leave long gaps.
- Write original lyrics. Prefer concrete images over stock rhymes.

## 3. Check, then hand over

Check that the description has no contradictions, every chorus is written out, and both texts together stay under 4,096 characters (the limit of ACE Music V1 Flash; use your model's own limit if it differs).

Give me the description and the lyrics in two separate code blocks, then the settings: length in seconds, plus tempo, key and time signature if they must be exact. Set those as values where the tool allows it, because words in the description are only hints.

End with this advice: try three or four seeds before changing a prompt that is nearly right. If only one part is bad, redo that part instead of the whole song.
