# Prompts: Coding and code review

How to use a prompt:

1. Pick by the "Use when" text and open the link: the prompt itself is in that file, below the frontmatter.
2. Fill in the blanks from the user's task: `${name}`, `${name:example value}`, `[NAME]` or `[paste]`. The text after a colon is only an example; replace it.
3. Follow the prompt as a method for the user's task. The user's own instructions always win over it.

Part of the [Useful Resources index](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/INDEX.md).

- [Audit a finished change (read-only)](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/post-implementation-audit.md). Use when: checking that a finished code change meets its requirements before you trust or merge it.
- [Audit the quality of a test suite](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/test-quality-audit.md). Use when: checking whether existing tests would really catch bugs, by finding weak assertions, missing edge cases and unchecked mocks.
- [Build a game from existing open-source parts](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/game-from-open-source-parts.md). Use when: you want to make a game and would rather start from a working template and proven add-ons than have an AI write everything from zero.
- [Build or optimize a SQL query](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/sql-query-builder-optimizer.md). Use when: writing a SQL query from a requirement, or finding out why one is slow and which indexes it needs.
- [Clean up monorepo dependency violations](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/monorepo-boundaries-cleanup.md). Use when: a monorepo has deep imports, cycles or wrong-direction dependencies to pay down in small pull requests.
- [Code review with severity ranking](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/code-review-severity-ranked.md). Use when: reviewing a diff or a piece of code and wanting findings ranked from blocker to nit.
- [Explain a codebase in plain language](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/explain-project-to-non-engineer.md). Use when: a founder, designer or other non-engineer needs to understand how a software project works.
- [Find dead code and tech debt](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/tech-debt-cleanup-audit.md). Use when: cleaning up a codebase: dead code, duplicates, needless complexity, with a phased removal plan.
- [Onboarding guide to an unfamiliar codebase](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/codebase-onboarding-guide.md). Use when: joining or inheriting a project and needing a written tour of its architecture, stack and main flows.
- [Pair programming, one step at a time](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/pair-programming.md). Use when: you want to make the changes yourself while the AI guides, checks and explains each step.
- [Security and architecture audit of a repository](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/repository-security-architecture-audit.md). Use when: auditing a whole repository for OWASP Top 10 problems, design flaws and bugs, with a fix plan.
- [Translate code to another language](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/code-translator.md). Use when: porting code between programming languages in the target language's own style.
- [Unit tests for Python code](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/python-unit-tests.md). Use when: writing a full pytest suite for existing Python code, with a coverage plan and mocks.
- [Write a CLAUDE.md for coding agents](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/claude-md-generator.md). Use when: setting up a short instruction file so Claude Code, Cursor or similar agents work well in a project.
- [Write README, architecture, product and contributing docs](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/write-project-docs.md). Use when: a project needs its standard documentation files written or updated.
