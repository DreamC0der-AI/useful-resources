---
title: butler — upload a game to itch.io from the command line
url: https://github.com/itchio/butler
topic: game-dev
tags: [game-dev, publishing, cli, deployment, itch-io, open-source]
summary: Free, MIT-licensed command-line tool from itch.io that uploads a game build to your itch.io page, sending only what changed. Works for browser games and for Windows, macOS, Linux and Android builds.
date_added: 2026-12-26
type: tool
author: itch.io
---

**Use it:**
1. [Install butler](https://itch.io/docs/butler/installing.html) and run `butler login`.
2. Create the game's page on itch.io.
3. Upload the build folder: `butler push build-folder user/game:channel`

- The channel name sets the platform: `windows`, `linux`, `mac` or `android` in the name adds that tag, such as `windows-beta`.
- **Browser game**: push it, then on the itch.io "Edit game" page set the page type to HTML and tick "playable in browser" for that channel. butler cannot do this step.
- Add your own version with `--userversion 1.1.0`.
- In GitHub Actions or other CI, set `BUTLER_API_KEY` as a secret. Never commit it.

Prefer no command line? The itch app (26.12 or newer) can upload builds with butler built in.

Caveats:
- Needs an itch.io account.
- `push` publishes the build: it is live for players as soon as the upload ends.
- A build can be at most 30 GB uncompressed.
