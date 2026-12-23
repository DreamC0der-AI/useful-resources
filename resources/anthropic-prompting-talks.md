---
title: Anthropic's prompting talks — The prompting playbook, Prompting 101, Prompting for Agents, Designing with Claude (videos)
url: https://www.youtube.com/watch?v=G2B0YWuJUgI
topic: prompting
tags: [llm, claude, prompting, prompt-engineering, ai-agents, evals, tutorial, video]
summary: Four free talks by Anthropic staff from the Code with Claude events (about 2 hours in total) on writing, debugging and evaluating prompts for Claude, prompting agents, and going from prototype to product. The link opens The prompting playbook (2026); the other three are linked in the notes.
date_added: 2026-12-22
type: video
author: Anthropic
---

Official uploads, in suggested order:
1. Prompting 101 (2025): https://www.youtube.com/watch?v=ysPbXH0LpIE
2. The prompting playbook, Margot van Laar (London, May 2026): https://www.youtube.com/watch?v=G2B0YWuJUgI
3. Prompting for Agents (2025): https://www.youtube.com/watch?v=XSZP9GhhuAc
4. Designing with Claude: From prompt to production, Dan Carey (London, May 2026): https://www.youtube.com/watch?v=Uvl-tRga98g

**Prompting 101** builds one prompt step by step, for reading Swedish car accident forms:
- Set the role and task, give fixed background in the system prompt, and separate sections with XML tags.
- Spell out the order of analysis (read the form first, then the sketch), add examples of tricky cases, and repeat critical rules at the end.
- Ask Claude to say when it can't tell instead of guessing, and define a parseable output format.

**The prompting playbook** debugs an existing prompt, then builds a scheduling agent:
- Write evals first; without them you can't tell whether a prompt change helped.
- Clean up before tuning: remove stale text, structure with XML tags, define the output contract.
- Old defensive patches can backfire on newer models. Record why each one was added.
- Instructions don't add capability. For exact calculations, give the model a tool.
- State both sides of a trade-off (the cost of escalating and the cost of not escalating).
- For hard constraints, a generate, evaluate, repair loop passed with fewer tokens and lower latency than relying on heavy reasoning.

**Prompting for Agents**:
- Use an agent only for complex, valuable tasks whose steps aren't known up front.
- Start with a minimal prompt, watch where it fails, then add to it.
- Give explicit heuristics: when to stop searching, tool-call budgets, which tool fits which job. Keep tools distinct and clearly described.
- Manage long contexts with compaction, external notes or sub-agents. Start evals early with a few realistic cases.

**Designing with Claude** is about product work more than prompting: building is now fast, so deciding what to build is the bottleneck, and prototypes beat documents for settling it.

Caveats: a single ~1h55m video on X joins these four talks and is promoted as a "2-hour Anthropic course"; it is a compilation, not a course. Model-specific advice in the 2025 talks (such as prefilling responses) may have dated, so check Anthropic's current prompting docs.
