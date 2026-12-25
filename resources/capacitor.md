---
title: Capacitor — put a web app or game on iPhone and Android
url: https://github.com/ionic-team/capacitor
topic: game-dev
tags: [mobile-app, ios, android, javascript, packaging, cross-platform, game-dev, open-source]
summary: Free, MIT-licensed tool that wraps an existing web app or browser game as a native iOS and Android app from one codebase, with access to native features through plugins.
date_added: 2026-12-26
type: tool
author: Ionic
---

**Add it to a web project**:

```
npm install @capacitor/core @capacitor/cli
npx cap init
npm install @capacitor/android @capacitor/ios
npx cap add android
npx cap add ios
```

After each web build, run `npx cap sync`, then open the project with `npx cap open ios` or `npx cap open android`. Docs: https://capacitorjs.com/docs

- Works with any web framework. The Ionic Framework is not needed.
- Most old Cordova plugins still work. New plugins are written in Swift, and Kotlin or Java.
- The iOS and Android projects are part of your source code: you can edit them and should commit them.

For desktop apps, use [Tauri](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/tauri.md).

Caveats:
- Building for iPhone needs a Mac with Xcode; Android needs Android Studio.
- The app stores have their own developer fees, which are separate from Capacitor.
