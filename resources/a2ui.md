---
title: A2UI — let an AI agent answer with real app UI instead of text
url: https://github.com/a2ui-project/a2ui
topic: coding-agents
tags: [ai-agents, generative-ui, frontend, agent-skills, mcp, python, typescript, flutter, open-source]
summary: Open-source (Apache 2.0) protocol and SDKs for generative UI. An agent sends the interface as JSON data, and your app draws it with its own native components in React, Angular, Lit, Flutter, SwiftUI or Jetpack Compose, without running code from the agent.
date_added: 2026-12-24
type: repo
author: A2UI project
---

**When to use it:** an agent should show forms, cards or dashboards that it composes at runtime, especially on several platforms or when the agent is remote or not trusted to send code. For a React-only chat that shows tool results in your own components, the project itself says a toolkit such as the Vercel AI SDK (free, Apache 2.0) is enough: [how to show your own components for tool calls](https://raw.githubusercontent.com/vercel/ai/main/content/docs/04-ai-sdk-ui/03-chatbot-tool-usage.mdx). If you need arbitrary HTML, use MCP Apps instead. Comparison: https://a2ui.org/when-to-use-a2ui/

**How it works:** you define a catalog (the components and functions the agent may use). The agent sends messages: `createSurface`, `updateComponents` (a flat list of components, starting from the one with id `root`) and `updateDataModel`. A renderer draws them, and user actions go back to the agent as events. The basic catalog has 18 components, such as Text, Image, Card, Tabs, Modal, TextField, ChoicePicker and DateTimeInput.

## Start

- Teach a coding agent A2UI first: `npx skills add a2ui-project/a2ui`. The protocol changed a lot between versions, so do not write A2UI from memory.
- Docs for LLMs: https://a2ui.org/llms.txt. Add `.md` to a docs page address to get it as Markdown.
- Full example app (Python server, React and Flutter clients): https://a2ui.org/quickstart/. It needs a Gemini API key; its guide says a free one is available.
- Try it without installing: https://a2ui-project.github.io/composer/ (visual editor that gives you the JSON).

| Part | Install |
| --- | --- |
| React | `npm install @a2ui/react @a2ui/web_core` |
| Angular | `npm install @a2ui/angular @a2ui/web_core` |
| Lit / web components | `npm install @a2ui/lit @a2ui/web_core` |
| Flutter | `flutter pub add a2ui_flutter a2ui_core` |
| SwiftUI (alpha) | Swift package from the repo |
| Jetpack Compose (alpha) | https://developer.android.com/develop/ui/compose/agentic |
| Agent in Python | `pip install a2ui-agent-sdk` (add `a2ui-adk` or `a2ui-a2a` for ADK or A2A) |
| Agent in TypeScript | `npm install @a2ui/agent` (early version) |
| Agent in Dart | `dart pub add a2ui_agent` |

With MCP: `@a2ui/catalog-mcp` calls MCP tools from A2UI, and an MCP server can return A2UI layouts. Overview: https://a2ui.org/guides/mcp-overview/

## UI examples to copy

36 complete v1.0 JSON examples for the basic catalog. Each file wraps the messages to send in `messages`.

- Forms and input: [login-form](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/login-form.json), [advanced-form-validator](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/advanced-form-validator.json), [email-compose](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/email-compose.json), [live-invitation-builder](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/live-invitation-builder.json), [task-card](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/task-card.json), [notification-permission](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/notification-permission.json), [software-purchase](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/software-purchase.json)
- Lists, tables and dashboards: [child-list-template](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/child-list-template.json), [financial-data-grid](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/financial-data-grid.json), [incremental-dashboard](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/incremental-dashboard.json), [stats-card](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/stats-card.json), [track-list](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/track-list.json), [calendar-day](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/calendar-day.json)
- Shopping, money and orders: [product-card](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/product-card.json), [purchase-complete](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/purchase-complete.json), [coffee-order](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/coffee-order.json), [shipping-status](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/shipping-status.json), [account-balance](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/account-balance.json), [credit-card](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/credit-card.json)
- People and messages: [contact-card](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/contact-card.json), [user-profile](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/user-profile.json), [chat-message](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/chat-message.json), [sports-player](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/sports-player.json)
- Media: [movie-card](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/movie-card.json), [music-player](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/music-player.json), [podcast-episode](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/podcast-episode.json)
- Travel, food and events: [flight-status](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/flight-status.json), [event-detail](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/event-detail.json), [restaurant-card](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/restaurant-card.json), [recipe-card](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/recipe-card.json), [weather-current](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/weather-current.json)
- Health and time: [workout-summary](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/workout-summary.json), [step-counter](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/step-counter.json), [countdown-timer](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/countdown-timer.json)
- Building blocks: [modal](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/modal.json), [markdown-text](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/basic/v1/examples/markdown-text.json)

## Skills and prompts inside the repo

- [a2ui](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/skills/a2ui/SKILL.md): when to use A2UI, which packages to install, and import paths for each version.
- [a2ui-foundation](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/catalogs/foundation/v1/skills/a2ui-foundation/SKILL.md): write v1.0 JSON for the larger Foundation catalog (26 components, alpha), or convert v0.8 and v0.9 JSON to v1.0. All schemas are included.
- [inference-format-optimizer](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/eval/iterative_format_optimizer/skills/inference-format-optimizer/SKILL.md): the project's own loop for improving the format a model writes UI in.
- [record-app-video](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/.agents/skills/record-app-video/SKILL.md): record a web app going through a scenario with Playwright. Written for this repo, but [record.mjs](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/.agents/skills/record-app-video/tools/record.mjs) is a useful base.
- Useful in any project, so copied into this index: [Write docs in natural, plain English](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/natural-writing-rules.md) and [Audit the quality of a test suite](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/test-quality-audit.md).

The other skills in the repo are for maintaining A2UI itself (releases, triage, migrations).

## Caveats

- Use v1.0. v0.8 is deprecated, and older examples use different message and field names.
- Do not use the packages `genui`, `genui_a2ui`, `genui_a2a` or `flutter_genui`: the project lists them as discontinued.
- The code is free; the model behind your agent may not be.
- Links to files are fixed to the version checked on 2026-12-24. Files and prompts from the repo are under the [Apache 2.0 license](https://raw.githubusercontent.com/a2ui-project/a2ui/ff4537c28789e7c0e1f90afde6232dc05b4247e7/LICENSE).
