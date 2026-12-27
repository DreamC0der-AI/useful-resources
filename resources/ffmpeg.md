---
title: FFmpeg — convert, cut and join video and audio
url: https://github.com/FFmpeg/FFmpeg
topic: video-animation
tags: [video, audio, video-editing, conversion, compression, subtitles, command-line, open-source]
summary: Free, open-source command-line tool that converts, cuts, joins, resizes and compresses almost any video or audio file, burns in subtitles, mixes sound and makes GIFs. Most video tools in this index need it.
date_added: 2026-12-28
type: tool
author: FFmpeg project
---

**When to use it:** any mechanical step on media files. Ask your agent for the command, or start from these.

**Install:** `brew install ffmpeg` (Mac), `sudo apt install ffmpeg` (Ubuntu), `winget install Gyan.FFmpeg` (Windows). The official repository holds the source; downloads are linked at https://ffmpeg.org/download.html.

## Commands people need most

```bash
# What is in this file?
ffprobe -hide_banner input.mp4

# MP4 that plays everywhere
ffmpeg -i input.mov -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart out.mp4

# Cut 10 seconds from 1:05. The second is instant but starts at the nearest keyframe
ffmpeg -ss 00:01:05 -i input.mp4 -t 10 -c:v libx264 -crf 20 -c:a aac cut.mp4
ffmpeg -ss 00:01:05 -i input.mp4 -t 10 -c copy cut-fast.mp4

# Join files with the same format; list.txt has lines like: file 'a.mp4'
ffmpeg -f concat -safe 0 -i list.txt -c copy joined.mp4

# Vertical 1080x1920: crop the middle
ffmpeg -i input.mp4 -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1" -c:a copy vertical.mp4

# Burn in subtitles
ffmpeg -i input.mp4 -vf "subtitles=captions.srt" -c:a copy captioned.mp4

# Put a new voice or music track on a video
ffmpeg -i video.mp4 -i voice.wav -map 0:v -map 1:a -c:v copy -c:a aac -shortest out.mp4

# Even loudness for online video (-14 LUFS)
ffmpeg -i input.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy -c:a aac -ar 48000 out.mp4

# Frames to video, video to GIF
ffmpeg -framerate 30 -i frame_%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4
ffmpeg -i input.mp4 -vf "fps=12,scale=480:-1:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse" out.gif
```

Lower `-crf` means better quality and a bigger file: 18 to 23 is a good range for H.264.

## Good to know

- [Documentation](https://ffmpeg.org/documentation.html), [filters](https://ffmpeg.org/ffmpeg-filters.html), [wiki](https://trac.ffmpeg.org/wiki).
- Some builds leave out parts such as `subtitles` (needs libass) or `libx264`. Check with `ffmpeg -filters` and `ffmpeg -encoders`.
- Mostly LGPL; builds with some optional parts such as x264 are GPL. This matters only if you ship FFmpeg inside your own product.
- It overwrites nothing without asking unless you add `-y`. Keep your original files.
