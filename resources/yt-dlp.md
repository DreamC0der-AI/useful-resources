---
title: yt-dlp — download video, audio and subtitles from the command line
url: https://github.com/yt-dlp/yt-dlp
topic: web-data
tags: [video, audio, subtitles, downloader, cli, python, open-source]
summary: Free command-line downloader (Unlicense) for video, audio, subtitles and metadata from YouTube and well over a thousand other sites. Useful for transcripts, or for working offline with material you are allowed to use.
date_added: 2026-12-24
type: tool
author: yt-dlp contributors
---

**When to use it:** getting your own uploads, Creative Commons or public-domain material, or subtitles for notes and research. For a transcript of a file without subtitles, pass the audio to [Whisper](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/whisper.md).

Install: `python -m pip install -U "yt-dlp[default]"`, and install `ffmpeg` too, which is needed to join or convert files.

```bash
yt-dlp -F URL                                   # list the formats
yt-dlp -S "res:1080" URL                        # best quality up to 1080p
yt-dlp -x --audio-format mp3 URL                # audio only
yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs en URL
yt-dlp -J URL                                   # all metadata as JSON
```

Caveats:
- Download only what you have the right to. Many sites forbid downloading in their terms.
- Sites change often. If a download fails, update first with `yt-dlp -U` or pip.
- YouTube support may need a JavaScript runtime as well; the README's dependencies section has the details.

Popularity: about 218,000 GitHub stars when checked on 2026-12-24.
