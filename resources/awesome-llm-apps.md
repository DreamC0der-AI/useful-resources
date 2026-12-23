---
title: Awesome LLM Apps — working agent, RAG and voice apps to copy
url: https://github.com/Shubhamsaboo/awesome-llm-apps
topic: coding-agents
tags: [ai-agents, agent-skills, rag, mcp, voice, multi-agent, tutorial, examples, python, llm, open-source]
summary: Apache-2.0 collection of small complete AI apps with code: agents, chat with documents (RAG), voice, MCP and generated interfaces, plus skills for coding agents and two agent courses. This entry links the most reusable ones directly.
date_added: 2026-12-24
type: collection
author: Shubham Saboo
---

**When to use it:** starting an LLM app from working code instead of an empty folder, learning a pattern such as RAG, or adding a skill to a coding agent.

## Skills for coding agents

Install one with `npx skills add <link>`. They include scripts, so read them first.

- [Scope creep detector](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/agent_skills/scope-creep-detector): compares a code change with what it was meant to do, and says what to keep, split off or justify.
- [Commit archaeologist](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/agent_skills/commit-archaeologist): finds out from git history why a piece of code exists before you change it.
- [Dependency doctor](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/agent_skills/dependency-doctor): checks a dependency file for unpinned, duplicate, outdated or withdrawn packages.
- [Notary](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/agent_skills/notary): makes the agent keep a checkable source for every number it reports.
- [First reader](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/agent_skills/first-reader): simulates readers going through your draft and reports where they lose interest.
- [Shift brief](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/agent_skills/shift-brief): packs up a sub-task so that another agent can take over without the chat.
- [Project graveyard](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/agent_skills/project-graveyard): lists your abandoned side projects and helps to finish one.
- Copied into this index, because it works as plain text: [Turn a long ramble into a brief](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/ramble-to-brief.md).

## Apps and courses

- [Google ADK course](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/ai_agent_framework_crash_course/google_adk_crash_course): 9 modules, from a first agent to several working together.
- [OpenAI Agents SDK course](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/ai_agent_framework_crash_course/openai_sdk_crash_course): 11 modules, with handoffs, guardrails, tracing and voice.
- [Basic RAG chain](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/rag_tutorials/rag_chain): a first app that answers from your documents.
- [Local hybrid search RAG](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/rag_tutorials/local_hybrid_search_rag): keyword and meaning search with reranking, on your computer.
- [RAG with Qwen](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/rag_tutorials/qwen_local_rag): chat with documents using local models.
- [Corrective RAG](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/rag_tutorials/corrective_rag): checks the documents it found and retries when they are weak.
- [Knowledge graph RAG](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/rag_tutorials/knowledge_graph_rag_citations): follows links between facts and cites sources.
- [Vision RAG](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/rag_tutorials/vision_rag): questions about charts, images and PDF pages.
- [Data analysis agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/starter_ai_agents/ai_data_analysis_agent): questions about a CSV or Excel file.
- [Blog to podcast agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/starter_ai_agents/ai_blog_to_podcast_agent): turns a blog post into spoken audio.
- [Browser MCP agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/mcp_ai_agents/browser_mcp_agent): controls a real browser in plain language.
- [MCP agent router](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/mcp_ai_agents/multi_mcp_agent_router): sends each task to the agent with the right tools.
- [Dashboard canvas agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/generative_ui_agents/ai-dashboard-canvas-agent): describe a dashboard and watch the charts appear.
- [Voice support agent](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/voice_ai_agents/customer_support_voice_agent): spoken answers from your own documentation.
- [Release radar](https://github.com/Shubhamsaboo/awesome-llm-apps/tree/87f68bd6e437456f31c9b5df50ff5f87d8574f24/always_on_agents/release_radar_agent): watches your dependencies and reports breaking and security changes.

Most run like this:

```bash
git clone https://github.com/Shubhamsaboo/awesome-llm-apps.git
cd awesome-llm-apps/rag_tutorials/rag_chain
pip install -r requirements.txt
```

Then follow the README in that folder. The [full list](https://github.com/Shubhamsaboo/awesome-llm-apps#-browse-all-templates) has many more.

Caveats:
- The code is free, but many examples call paid models or search services. The ones marked local can use free models through [Ollama](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/resources/ollama.md).
- These are teaching examples: add error handling, tests and security before real use. Do not rely on the medical, legal or investment ones for advice.
- Links are fixed to the version checked on 2026-12-24; the examples were not run.

Popularity: about 149,000 GitHub stars when checked on 2026-12-24.
