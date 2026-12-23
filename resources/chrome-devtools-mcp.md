---
title: Chrome DevTools for agents (chrome-devtools-mcp) — let AI coding agents control, debug and profile Chrome
url: https://github.com/ChromeDevTools/chrome-devtools-mcp
topic: coding-agents
tags: [mcp, browser-automation, debugging, web-performance, web-development, ai-agents, agent-skills, claude-code, codex, cli, open-source]
summary: Google's free BSD-3-Clause MCP server and CLI that gives a coding agent a live Chrome browser with DevTools. The agent can click through pages, read console errors and network requests, take screenshots, record performance traces, run Lighthouse audits and hunt memory leaks.
date_added: 2026-12-23
type: repo
author: Google (Chrome DevTools)
---

Why it is useful: a coding agent can open the page it just changed, see what broke and check the fix, instead of guessing from source code.

What the agent can do:
- **Automate**: click, type, fill forms, upload files, navigate and handle dialogs. Built on Puppeteer, and waits for each action's result.
- **Debug**: console messages with source-mapped stack traces, network requests, CSS styles, screenshots, page snapshots and running JavaScript in the page.
- **Measure performance**: record a trace and get the insights DevTools extracts from it, plus Lighthouse audits.
- **Find memory leaks**: take, compare and query heap snapshots.
- **Emulate and resize** pages.
- **Off by default, turned on with flags**: network mocking, Chrome extensions, PWAs, passkey testing (WebAuthn) and WebMCP.

How to use:
- Needs Node.js 20.19+, 22.12+ or 23+, and current stable Chrome.
- Any MCP client: set the command to `npx` with args `-y chrome-devtools-mcp@latest`.
- Claude Code, server only: `claude mcp add chrome-devtools --scope user npx chrome-devtools-mcp@latest`
- Claude Code, server plus skills: `/plugin marketplace add ChromeDevTools/chrome-devtools-mcp`, then `/plugin install chrome-devtools-mcp@chrome-devtools-plugins`.
- Codex, server only: `codex mcp add chrome-devtools -- npx chrome-devtools-mcp@latest`
- Without MCP: `npm i chrome-devtools-mcp@latest -g`, then use the `chrome-devtools` command.
- First test prompt: "Check the performance of https://developers.chrome.com".

Useful flags:
- `--slim`: only three basic tools (navigate, evaluate, screenshot), for simple browser tasks.
- `--headless`: no browser window. `--isolated`: a temporary profile, deleted when the browser closes.
- `--autoConnect`: use your already running Chrome (144+). First allow it at `chrome://inspect/#remote-debugging`.

The bundled skills cover general debugging, the CLI, accessibility, cookies and sign-in, Largest Contentful Paint (LCP), memory leaks and connection troubleshooting. Update them together with the package, since they describe a specific version's tools.

License and cost: BSD-3-Clause and free, with no paid tier, account or API key. You bring your own AI agent, which may have its own cost.

Caveats:
- The agent can read and change anything in the browser it controls. By default it uses a separate Chrome profile, but `--autoConnect` gives it every open window of your real profile, including signed-in sites.
- With a remote debugging port open, any program on your machine can control that browser.
- Google collects usage statistics by default; turn them off with `--no-usage-statistics`. Performance tools may send page URLs to Google's CrUX API; turn that off with `--no-performance-crux`.
- Only Google Chrome and Chrome for Testing are officially supported. Other Chromium browsers may work.
- The GitHub repo is a read-only mirror. Report bugs in the Chromium issue tracker.
