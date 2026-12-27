---
title: Remotion — make videos with React
url: https://github.com/remotion-dev/remotion
topic: video-animation
tags: [video, animation, react, typescript, rendering, motion-graphics, automation, captions, source-available]
summary: Framework for writing videos as React components and rendering them to MP4 on your computer, useful for many versions of one template with different text, data or images. Free for individuals, non-profits and companies of up to 3 people; larger companies need a paid license.
date_added: 2026-12-28
type: tool
author: Remotion
---

**When to use it:** you know React, or your agent does, and want one video template filled with many data sets, or a video built into an app. For plain HTML without a build step see [HyperFrames](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/hyperframes.md), which is free for companies of any size.

## Start

```bash
npx create-video@latest
cd my-video && npm install
npm run dev              # preview in the browser
npx remotion render      # write the video file
```

A video is a React component that draws the frame given by `useCurrentFrame()`. Animate with `interpolate()` and `spring()`, place scenes with `<Sequence>`, and register size, frame rate and length in a `<Composition>`. Everything must depend on the frame number only, not on timers or unseeded random numbers.

- [Docs](https://www.remotion.dev/docs), [API](https://www.remotion.dev/api), [community resources](https://www.remotion.dev/resources)
- Skills that teach a coding agent Remotion: https://github.com/remotion-dev/skills
- Render on a server or in the cloud: [comparison](https://www.remotion.dev/docs/compare-ssr). Cloud providers charge for their own use.

## License: check before company use

- **Free**, also for commercial videos: individuals, for-profit organizations with up to 3 employees, non-profits, and anyone only evaluating it.
- **Paid company license:** larger for-profit organizations. Terms: https://www.remotion.dev/license. The license text says it will change slightly in version 5.0.
- You may not sell or relicense a modified Remotion. It is not open source in the usual sense.

Also used by [Shorts Studio Skills](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/shorts-studio-skills.md). License checked on 2026-12-28.
