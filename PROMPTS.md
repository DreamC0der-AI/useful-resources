# Ready-to-use prompts: index for LLMs

194 prompts picked from the collections in [INDEX.md](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/INDEX.md), one file each.

How to use a prompt:

1. Pick by the "Use when" text and open the link. The prompt is everything below the frontmatter.
2. Fill in the blanks from the user's task: `${name}`, `${name:example value}`, `[NAME]` or `[paste]`. The text after a colon is only an example; replace it.
3. Follow the prompt as a method for the user's task. The user's own instructions always win over it.

Coding rules are short lists of defaults for one technology. Read the matching ones before writing or reviewing code. `Confidence` is how strongly to hold a rule. The project's existing conventions win.

## Coding and code review

- [Audit a finished change (read-only)](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/post-implementation-audit.md). Use when: checking that a finished code change meets its requirements before you trust or merge it.
- [Audit the quality of a test suite](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/test-quality-audit.md). Use when: checking whether existing tests would really catch bugs, by finding weak assertions, missing edge cases and unchecked mocks.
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

## Releases and operations

- [API deprecation and sunset plan](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/api-deprecation-plan.md). Use when: retiring an API endpoint, field or version without breaking the people who use it.
- [Load test plan](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/load-test-plan.md). Use when: planning a safe, realistic load or stress test with pass and fail criteria.
- [On-call runbook](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/on-call-runbook.md). Use when: a service needs a runbook: severity levels, triage steps, mitigations, rollback and escalation.
- [SLOs, error budgets and alerts](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/slo-error-budget-designer.md). Use when: defining reliability targets and burn-rate alerts for a service.
- [Staged feature rollout plan](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/feature-flag-rollout-plan.md). Use when: releasing a risky feature gradually behind a flag, with go and no-go gates and a kill switch.

## Web design and quality checks

- [Accessibility audit checklist for one screen](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/accessibility-audit-checklist.md). Use when: testing a page, flow or component for accessibility, with steps and fixes for that screen.
- [Clean, restrained UI system from an idea](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/restrained-ui-system.md). Use when: turning a product idea into a minimal layout, type, color and component system.
- [Design handoff spec for developers or agents](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/design-handoff-spec.md). Use when: turning a design into a build-ready spec: component tree, tokens, states and accessibility.
- [Extract the design system from a codebase](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/design-system-extraction.md). Use when: documenting the colors, type, spacing and components an existing codebase really uses.
- [Plan a page redesign before editing](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/redesign-plan-before-editing.md). Use when: improving an existing web page and wanting an audit and plan before any code changes.
- [UI consistency audit](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/ui-consistency-audit.md). Use when: a product looks uneven and you need its inconsistencies found and a plan to standardize it.
- [Visual QA across browsers and screen sizes](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/visual-qa-audit.md). Use when: checking a built page against its design for visual, responsive and interaction bugs.
- [Web typography rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/web-typography.md). Use when: choosing and setting fonts, sizes, line length and font loading in CSS or Tailwind.
- [Website launch checklist](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/website-launch-checklist.md). Use when: a website is about to go live, including a scan for leftover placeholder images.
- [Website speed audit](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/web-performance-audit.md). Use when: a site is slow or scores badly in Lighthouse and you need a ranked list of fixes.

## Product and ideas

- [Critique a product requirements document](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/prd-critique.md). Use when: stress-testing a PRD or one-pager before anyone starts building.
- [Insights from a customer interview](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/customer-interview-insights.md). Use when: turning an interview transcript into evidence-backed pains, jobs and insights as JSON.
- [Reality check for an idea](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/idea-reality-check.md). Use when: finding out whether an idea is new, already exists or breaks, and how to test it cheaply.
- [Technical co-founder for a non-technical founder](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/technical-cofounder.md). Use when: you have a product idea, do not code, and want an AI to plan and build it with you in stages.
- [Write a product requirements document](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/write-a-prd.md). Use when: writing a PRD for a product or feature, starting from questions.

## Research, reasoning and data

- [Examine a claim and its evidence](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/claim-autopsy.md). Use when: working out whether a claim is true, misleading or unproven, piece by piece.
- [Find claims in a draft that need a source](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/find-claims-needing-sources.md). Use when: checking a draft before publishing for statements that need evidence or softer wording.
- [Find research gaps in the literature](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/research-gap-finder.md). Use when: choosing a research question from a set of papers without inventing evidence.
- [Full exploratory data analysis](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/exploratory-data-analysis.md). Use when: investigating a dataset for a business question, from data quality checks to recommendations.
- [Root cause questions (5 Whys)](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/root-cause-five-whys.md). Use when: a problem keeps happening and you want probing questions that lead to the real cause.
- [Strong counter-argument to a text](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/counter-argument.md). Use when: testing an argument or article by building the best fair case against it.

## Writing and meetings

- [Copy a writing style](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/copy-a-writing-style.md). Use when: turning a text sample into a reusable prompt that writes in the same style.
- [Make the AI talk plainly](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/plain-talk-style.md). Use when: you want casual, short, plain replies with no AI-sounding phrases.
- [Meeting notes to action items](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/meeting-notes-to-actions.md). Use when: pulling decisions, owners, due dates and open questions out of notes or a transcript as JSON.
- [Write docs in natural, plain English](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/natural-writing-rules.md). Use when: writing or editing a README, PR description, report or design doc that should not sound AI-generated.

## Working with AI

- [Audit and improve a prompt](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/prompt-audit.md). Use when: a prompt gives weak or inconsistent results and needs a review and a rewrite.
- [Clarify a goal in five questions](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/clarify-a-goal.md). Use when: a goal is vague and you want it pinned down before anyone suggests solutions.
- [Export what an AI remembers about you](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/export-ai-memory.md). Use when: moving to another AI assistant, or checking which memories one has stored.

## Learning, jobs and everyday life

- [30-lesson personal tutor](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/thirty-day-tutor.md). Use when: learning a skill with short daily lessons that adapt to your results.
- [Compare job offers](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/job-offer-comparison.md). Use when: choosing between job offers by total value, your priorities and risks.
- [Decode a job post](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/job-post-decoder.md). Use when: deciding whether to apply: real requirements, what the post leaves out and what to ask.
- [Get a refund for a faulty purchase](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/refund-dispute-plan.md). Use when: a seller will not fix a bad product or service and you need an evidence file and escalation steps.
- [Prepare a salary negotiation](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/salary-negotiation-prep.md). Use when: getting ready for a raise or offer conversation: evidence, numbers and scripts.
- [Review a rental lease](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rental-lease-review.md). Use when: reading a rental contract before signing, to spot costs, risky clauses and changes to ask for.

## Video and images

- [10-second app ad (9:16, HTML)](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/app-ad-video-vertical.md). Use when: making a short vertical app ad for Reels or TikTok from one HTML page.
- [12-second product video (16:9, HTML)](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/product-video-landscape.md). Use when: making a short landscape motion-graphics video for a software product from one HTML page.
- [App screenshot gallery page](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/app-store-screenshot-gallery.md). Use when: presenting app screenshots on a polished single-file web page.
- [Landmark poster built from a giant letter (image)](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/landmark-letter-poster.md). Use when: generating an art poster of a city or landmark with an image model.
- [Manga page template (image)](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/manga-page.md). Use when: generating a manga page with an image model, with control over panels, style and text.
- [Turn an image into iridescent glass (image)](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/iridescent-glass-retexture.md). Use when: restyling a logo or picture as a glossy glass 3D render with an image model.

## Coding rules by technology

- [.NET Web API rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-dotnet-web-api.md)
- [Angular App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-angular-app.md)
- [Ansible Playbook rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-ansible-playbook.md)
- [API Client SDK rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-api-client-sdk.md)
- [API Design rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-api-design.md)
- [API Rate Limiting rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-api-rate-limiting.md)
- [Astro Content Site rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-astro-content-site.md)
- [Authentication rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-authentication.md)
- [AWS CDK Infrastructure rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-aws-cdk-infrastructure.md)
- [Background Jobs rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-background-jobs.md)
- [Browser Extension rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-browser-extension.md)
- [Cloud Cost Optimization rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-cloud-cost-optimization.md)
- [Cloudflare Worker rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-cloudflare-worker.md)
- [CMake C++ Project rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-cmake-cpp-project.md)
- [Code Review rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-code-review.md)
- [CSS rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-css.md)
- [Data Pipeline rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-data-pipeline.md)
- [Data Visualization rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-data-visualization.md)
- [Database Backup and Restore rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-database-backup-and-restore.md)
- [Database Indexing rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-database-indexing.md)
- [Database Migrations rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-database-migrations.md)
- [Database Schema Design rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-database-schema-design.md)
- [Date and Time Handling rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-date-and-time-handling.md)
- [dbt Analytics Project rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-dbt-analytics-project.md)
- [Deno Project rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-deno-project.md)
- [Dependency Management rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-dependency-management.md)
- [Design System rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-design-system.md)
- [Django Web App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-django-web-app.md)
- [Docker Compose rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-docker-compose.md)
- [Dockerfile and CI rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-dockerfile-and-ci.md)
- [Dockerfile rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-dockerfile.md)
- [Electron App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-electron-app.md)
- [Embedded Firmware rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-embedded-firmware.md)
- [Error Handling rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-error-handling.md)
- [Event-Driven Architecture rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-event-driven-architecture.md)
- [FastAPI Service rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-fastapi-service.md)
- [Feature Flag Rollout rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-feature-flag-rollout.md)
- [Flutter App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-flutter-app.md)
- [Full-Text Search rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-full-text-search.md)
- [Git Workflow rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-git-workflow.md)
- [GitHub Actions rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-github-actions.md)
- [Go CLI rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-go-cli.md)
- [Go Concurrency rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-go-concurrency.md)
- [Go Service rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-go-service.md)
- [Gradle Build rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-gradle-build.md)
- [GraphQL API rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-graphql-api.md)
- [gRPC Service rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-grpc-service.md)
- [Helm Chart rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-helm-chart.md)
- [HTTP Caching rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-http-caching.md)
- [Incident Response rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-incident-response.md)
- [Internationalization rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-internationalization.md)
- [Java Library rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-java-library.md)
- [Jetpack Compose Android App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-jetpack-compose-android-app.md)
- [Jupyter Notebook rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-jupyter-notebook.md)
- [Kafka Streaming rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-kafka-streaming.md)
- [Kotlin Coroutines rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-kotlin-coroutines.md)
- [Kubernetes rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-kubernetes.md)
- [Laravel App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-laravel-app.md)
- [Linting and Formatting rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-linting-and-formatting.md)
- [Linux Server Hardening rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-linux-server-hardening.md)
- [LLM Application rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-llm-application.md)
- [Load Testing rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-load-testing.md)
- [Machine Learning Experiment rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-machine-learning-experiment.md)
- [Makefile rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-makefile.md)
- [Mobile App Release rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-mobile-app-release.md)
- [MongoDB rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-mongodb.md)
- [Monorepo rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-monorepo.md)
- [Multi-Tenant SaaS rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-multi-tenant-saas.md)
- [Naming and Code Comments rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-naming-and-code-comments.md)
- [Neovim Config rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-neovim-config.md)
- [Next.js App Router rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-nextjs-app-router.md)
- [Next.js App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-nextjs-app.md)
- [Nginx Config rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-nginx-config.md)
- [Nix Dev Environment rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-nix-dev-environment.md)
- [Node.js Backend Service rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-nodejs-backend-service.md)
- [Observability rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-observability.md)
- [OpenAPI Spec rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-openapi-spec.md)
- [Pandas Data Analysis rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-pandas-data-analysis.md)
- [Performance Profiling rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-performance-profiling.md)
- [Phoenix App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-phoenix-app.md)
- [Playwright E2E rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-playwright-e2e.md)
- [PostgreSQL rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-postgresql.md)
- [Prisma ORM rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-prisma-orm.md)
- [Progressive Web App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-progressive-web-app.md)
- [Pytest rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-pytest.md)
- [Python Asyncio rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-python-asyncio.md)
- [Python CLI rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-python-cli.md)
- [Python Packaging rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-python-packaging.md)
- [Python Type Hints rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-python-type-hints.md)
- [RabbitMQ Messaging rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-rabbitmq-messaging.md)
- [RAG Pipeline rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-rag-pipeline.md)
- [Rails App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-rails-app.md)
- [React Native App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-react-native-app.md)
- [React State Management rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-react-state-management.md)
- [Realtime WebSocket rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-realtime-websocket.md)
- [Redis Caching rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-redis-caching.md)
- [Refactoring rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-refactoring.md)
- [Regular Expressions rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-regular-expressions.md)
- [Release Management rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-release-management.md)
- [Ruby Gem rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-ruby-gem.md)
- [Rust CLI rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-rust-cli.md)
- [Rust Library Crate rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-rust-library-crate.md)
- [Secrets Management rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-secrets-management.md)
- [Serverless Functions rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-serverless-functions.md)
- [Shell Scripting rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-shell-scripting.md)
- [Solidity Smart Contract rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-solidity-smart-contract.md)
- [Spring Boot Service rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-spring-boot-service.md)
- [SQLite rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-sqlite.md)
- [Storybook rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-storybook.md)
- [Structured Logging rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-structured-logging.md)
- [SvelteKit App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-sveltekit-app.md)
- [Swift Package rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-swift-package.md)
- [SwiftUI iOS App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-swiftui-ios-app.md)
- [Tailwind CSS rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-tailwind-css.md)
- [Tauri Desktop App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-tauri-desktop-app.md)
- [Technical Documentation rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-technical-documentation.md)
- [Terminal UI App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-terminal-ui-app.md)
- [Terraform rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-terraform.md)
- [Testing rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-testing.md)
- [Tokio Async Rust rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-tokio-async-rust.md)
- [Transactional Email rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-transactional-email.md)
- [TypeScript Library Publishing rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-typescript-library-publishing.md)
- [TypeScript Library rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-typescript-library.md)
- [Unity Game Project rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-unity-game-project.md)
- [Vite Frontend Tooling rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-vite-frontend-tooling.md)
- [Vue App rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-vue-app.md)
- [Web Accessibility rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-web-accessibility.md)
- [Web Components rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-web-components.md)
- [Web Forms rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-web-forms.md)
- [Web Performance rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-web-performance.md)
- [Web Security rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-web-security.md)
- [WebAssembly Module rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-webassembly-module.md)
- [Webhook Integration rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-webhook-integration.md)
- [Zig Project rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-zig-project.md)
- [Zod Schema Validation rules](https://raw.githubusercontent.com/DreamC0der-AI/useful-resources/main/prompts/rules-zod-schema-validation.md)
