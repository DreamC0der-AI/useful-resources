---
title: Colyseus — multiplayer server for online games
url: https://github.com/colyseus/colyseus
topic: game-dev
tags: [multiplayer, game-dev, nodejs, typescript, websocket, realtime, unity, godot, self-hosted, open-source]
summary: Free, MIT-licensed Node.js framework for online multiplayer games: rooms, matchmaking, reconnection and automatic syncing of the game state. Has clients for web, React, Unity, Godot, GameMaker, Defold, Construct and Haxe.
date_added: 2026-12-26
type: tool
author: Endel Dreyer
---

**Start a server**:

```
npm create colyseus-app@latest ./my-server
cd my-server
npm start
```

In a web game: `npm install @colyseus/sdk`. Docs: https://docs.colyseus.io/

**How it works:**
- Players join a *room*, which is one match. Matchmaking finds or creates one.
- The room holds the state on the server. When it changes, only the changes go to the players.
- Clients send inputs, the server decides the result. That makes cheating harder: never trust a position or score from a client.
- For many players, run several processes with Redis.

Caveats:
- You need a server that stays on. Hosting it yourself is free apart from the machine; Colyseus Cloud is the paid hosting by the same team and is optional.
- Still before version 1.0 (0.18), so check the docs for your version: older examples use other package names.
