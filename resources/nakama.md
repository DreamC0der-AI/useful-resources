---
title: Nakama — ready-made server for online games
url: https://github.com/heroiclabs/nakama
topic: game-dev
tags: [multiplayer, game-dev, game-backend, leaderboards, matchmaking, chat, golang, docker, unity, godot, self-hosted, open-source]
summary: Free, Apache 2.0 game server with accounts, friends, chat, matchmaking, real-time and turn-based multiplayer, leaderboards, tournaments and cloud storage. Has clients for Unity, Unreal, Godot, Defold, JavaScript, Java, Swift and .NET.
date_added: 2026-12-29
type: tool
author: Heroic Labs
---

**Run it on your computer:** take the [docker-compose file](https://heroiclabs.com/docs/nakama/getting-started/install/docker/), then `docker-compose up`. It starts the server and its database (CockroachDB or another Postgres-compatible one). The admin page is at http://127.0.0.1:7351. [Docs](https://heroiclabs.com/docs)

Your own rules run on the server in Lua, TypeScript or Go. Decide scores, purchases and prizes there, never in the player's app.

**Nakama or Colyseus?** Nakama when you want accounts, friends, leaderboards and chat ready to use. [Colyseus](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/colyseus.md) when you mainly need live rooms with shared state and want to write the server in TypeScript.

Caveats:
- Change the default server key (`defaultkey`) and the admin password before going online.
- You need a server that stays on. Hosting it yourself is free apart from the machine; Heroic Cloud is the paid hosting by the same company and is optional.
