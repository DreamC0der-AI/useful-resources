---
title: Tauri — turn a web app or browser game into a desktop or mobile app
url: https://github.com/tauri-apps/tauri
topic: game-dev
tags: [desktop-app, mobile-app, rust, javascript, packaging, cross-platform, game-dev, open-source]
summary: Free, open-source framework that packs a web app or browser game (HTML, CSS, JavaScript) into a small app for Windows, macOS, Linux, iOS and Android, using the system's own web view.
date_added: 2026-12-26
type: tool
author: The Tauri Programme
---

**Start**: install the [prerequisites](https://v2.tauri.app/start/prerequisites/) (Rust and system tools), then `npm create tauri-app@latest`. Docs: https://tauri.app

Key features:
- Makes installers: `.app` and `.dmg`, `.exe` and `.msi`, `.deb`, `.rpm` and `.AppImage`.
- Built-in updater for desktop apps, tray icons, notifications, and a GitHub Action for builds.
- Works with any web framework. System features are written in Rust.

**Tauri or [Capacitor](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/capacitor.md)?** Tauri for desktop first; Capacitor for iPhone and Android first.

Coding rules for an agent: [Tauri desktop app rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-tauri-desktop-app.md).

License: MIT or Apache 2.0. The logo has its own, stricter license.

Caveats:
- Each system uses its own web engine (WebView2, WebKit, WebKitGTK), so test the graphics and speed of a WebGL game on each one.
- Publishing in an app store can need a paid developer account, which is separate from Tauri.
