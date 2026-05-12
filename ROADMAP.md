# AI Engineering Mastery — 6-Month Roadmap

**Goal:** Become a production-grade applied AI engineer who builds backend services on top of LLM APIs (Anthropic, OpenAI, Google Gemini).

**Not the goal:** Train models, do ML research, become a data scientist.

**Time commitment:** ~10–15 hours/week (evenings + weekends).

**Bar for "done":** I can sit in a product meeting, hear "we want students to ask follow-up questions about a textbook page," and within 10 minutes whiteboard: which provider, prompt structure, tool schema, caching strategy, RAG layout, eval plan, expected p50 latency, monthly cost per 1k students — and be within 30% on all numbers.

---

## Month 1 — Python + Backend Foundations

I can't be a backend AI engineer with only JS. Even Node-heavy teams expect Python literacy.

### Skills to acquire
- Python 3.12 fluency: enough to read any AI codebase and write services confidently
- `uv` for dependency management (replaces pip/poetry/pipenv)
- FastAPI: async endpoints, dependency injection, Pydantic models, streaming responses
- Postgres + SQLAlchemy 2.0 + Alembic migrations
- One queue system — recommend **Inngest** (simpler than Celery, webhook-friendly)
- Deployment to Fly.io or Railway with a real public URL
- Structured logging (`structlog` or `loguru`)

### Projects
1. **`01-fastapi-hello`** — CRUD service, deployed, with logs visible in dashboard.
2. **`02-streaming-endpoint`** — SSE endpoint that streams chunks; client in `curl` works.
3. **`03-async-job`** — POST kicks off a long task via Inngest, webhook returns result.

### Milestone bar
A `/summarize` API: takes a URL, scrapes it, calls an LLM, streams summary back. Deployed. With Langfuse tracing wired up (preview of Month 4). I can hand a teammate the URL and they can `curl` it.

---

## Month 2 — One Provider, All the Way Down (Claude)

Don't shotgun three providers at once. Master one, then map the others onto it. Starting with Claude because the Anthropic SDK is the cleanest and prompt caching is best-in-class for cost work.

### Skills to acquire
Read **every page** of `docs.claude.com`. Yes, every page. Then work through every notebook in `github.com/anthropics/anthropic-cookbook`.

Specifically master:
- Plain completion + streaming (raw SSE parsing, not just `.stream()`)
- Tool use: single → multi → parallel tools
- `tool_choice` modes (`auto`, `any`, specific tool, `none`) and when to use each
- Structured outputs via tool-use trick + Pydantic with `instructor`
- **Prompt caching** with `cache_control`: ephemeral vs 1h, where to place breakpoints, measuring cache-hit rate
- Vision (image input) + PDF input
- Batch API (50% cheaper, 24h SLA)
- Citations API
- `claude-agent-sdk` — basic agent loop with file/bash tools

### Projects
4. **`04-claude-chat-cli`** — CLI chat tool with streaming + conversation memory in SQLite.
5. **`05-tool-use-demo`** — agent with 3 tools (web search, calculator, file read), parallel tool calls.
6. **`06-cached-rag-precursor`** — long document, ask many questions, measure cache-hit rate > 70%.
7. **`07-batch-job`** — process 1000 inputs via Batch API, webhook to Inngest, store results.

### Milestone bar
A "chat with my codebase" CLI tool I *actually use*. Tool-use enabled. Cache-hit > 70%. I can quote its monthly cost within $5 of actual.

---

## Month 3 — Add OpenAI + Gemini, See the Patterns

Now the second/third providers are easy because I know the *shape* of the problem.

### Skills to acquire
**OpenAI:**
- Responses API (newer) vs Chat Completions — when to use which
- `response_format` with JSON schema (strict mode)
- Tools schema (different from Anthropic's — note the differences)
- Structured outputs without `instructor`
- Realtime API (voice) — survey level
- Assistants API — survey level (probably skip in practice)

**Gemini:**
- `system_instruction` vs `system` role
- 1M / 2M token context window — when this actually wins (long-doc analysis, video)
- **Grounding with Google Search** — no other provider has this built-in
- Multimodal natively (video, audio, image in one call)
- Function calling differences

**Cross-provider:**
- **LiteLLM** in Python — provider-agnostic for the common path
- When to bypass the abstraction (caching, batch, grounding, provider-specific features)
- Cost/latency/quality table across providers for the same prompt

### Projects
8. **`08-three-provider-summarizer`** — same `/summarize` feature shipped 3 ways, A/B-routable via env var. Latency + cost + quality table in README.
9. **`09-gemini-long-context`** — feature that only makes sense with 1M+ context (e.g., "ask anything about this textbook PDF" without RAG).
10. **`10-gemini-grounded-search`** — fact-checking feature using Gemini's search grounding.

### Milestone bar
I can answer "which provider for X?" in under a minute with confidence and reasoning. The 3-provider summarizer is deployed and I've run a comparison on real traffic.

---

## Month 4 — Production: Evals, Observability, Cost (The Moat)

Most "AI engineers" skip this month. It's the actual moat. *If I can't measure quality, I can't ship.*

### Skills to acquire
**Evals:**
- Build a golden dataset (50–100 hand-curated inputs + expected outputs/properties)
- **Promptfoo** (YAML, dead simple) for prompt regression tests
- LLM-as-judge evals — when valid, when bullshit
- Run evals in CI on every prompt change

**Observability:**
- **Langfuse** (self-hosted) — full setup with my services
- Trace: tokens, cost, latency, cache hit, tool calls, full prompt + response
- Cost dashboards per user, per feature, per model
- Alerts on latency / cost regressions

**Cost & latency:**
- Model routing: Haiku/4o-mini/Flash for cheap, Opus/4o/Pro for hard — router prompt vs heuristic vs classifier
- Prompt caching strategies revisited with real data
- Speculative execution + parallel tool calls

**Resilience:**
- Retry/backoff per error code: 429, 529, 500, 400-invalid-schema each need different handling
- Provider fallback chain
- Timeouts, circuit breakers
- Idempotency keys

### Projects
11. **`11-promptfoo-suite`** — eval suite for one of my earlier projects; catches a regression I deliberately introduce.
12. **`12-langfuse-wired`** — retrofit Langfuse into projects 04–10; build a cost dashboard.
13. **`13-model-router`** — service that routes between Haiku/Sonnet/Opus based on input difficulty; eval shows quality preserved, cost down >40%.
14. **`14-resilient-proxy`** — gateway service with retries, fallbacks, rate-limit handling. Survives a provider outage in a simulated test.

### Milestone bar
I push a prompt change to a real product. Eval suite catches a 12% regression on one input class. I fix it *before* shipping. Receipts in Langfuse.

---

## Month 5 — RAG + Agents as Patterns

At this role scope, RAG and agents are *patterns I use*, not subfields I specialize in.

### Skills to acquire
**RAG:**
- Embeddings (Voyage, OpenAI, Cohere) — when each wins
- Chunking strategies: fixed, semantic, recursive, late-chunking
- **pgvector** — don't reach for Pinecone until I outgrow Postgres (I won't, for a long time)
- Hybrid search: BM25 + semantic
- Reranking with Cohere or cross-encoders
- **Anthropic's contextual retrieval** approach — implement it
- Measuring recall@5 / MRR on a golden retrieval set

**Agents:**
- The loop pattern: `while not done: response = llm(messages + tools); execute(response.tool_calls)`
- Build one from scratch without LangChain so I understand the mechanics
- Then try LangGraph or `claude-agent-sdk`
- Memory: short-term (conversation) vs long-term (vector store) vs episodic
- Multi-step reasoning patterns: ReAct, plan-and-execute, reflection
- When agents are wrong tool — most "agent" use cases are better as workflows

### Projects
15. **`15-rag-textbook`** — RAG over a real PDF corpus. Hybrid search + reranking. Measured recall@5.
16. **`16-contextual-retrieval`** — re-implement Anthropic's contextual retrieval; measure improvement over baseline RAG.
17. **`17-bare-agent`** — agent loop from scratch (no framework) that solves a problem requiring 3+ tool calls.
18. **`18-langgraph-agent`** — same agent, in LangGraph; compare DX.

### Milestone bar
RAG service has measured recall@5 > 0.85 on a hand-built eval set. Bare-metal agent solves a multi-step task end-to-end.

---

## Month 6 — Security, Scale, Real Ship

### Skills to acquire
- **Prompt injection defense** — read Simon Willison's writing on this. Not optional in student-facing products.
- **PII redaction** before logging (Presidio or regex pipeline)
- **Per-user rate limiting** (Redis token bucket) — not just per API key
- Output validation: schema checks, content classifiers, refusal handling
- Streaming through my proxy all the way to a client (SSE end-to-end)
- Multi-tenancy if relevant
- One real, deployed feature with paid traffic or actual users

### Projects
19. **`19-injection-defense`** — service with documented prompt injection vectors and tested mitigations
20. **`20-capstone`** — *one* real shipped feature. My pick. Edtech-relevant. Used by real students or at least 5 testers. Documented in a blog post.

### Milestone bar
Capstone is live, used by real people, has Langfuse traces showing healthy operation, and I can write a post-mortem-quality post about what I built and why.

---

## Resources (signal-to-noise filtered)

Skip 90% of AI YouTube. These four sources are the actual signal:

1. **Simon Willison's blog** (`simonwillison.net`) — best-in-the-world hands-on LLM writing. Weeknotes are gold.
2. **Hamel Husain's blog** (`hamel.dev`) — evals, evals, evals. Read "Your AI Product Needs Evals" first.
3. **"What We Learned from a Year of Building with LLMs"** (`applied-llms.org`) — O'Reilly article. Best single hour I can spend.
4. **Provider cookbooks** — `anthropic-cookbook`, `openai-cookbook`, Google's GenAI cookbook. Working code beats blog posts every time.

**Latent Space podcast** is good for news/vibes but doesn't build mastery. Save it for Month 4+.

## Daily / weekly drills

Mastery is reps, not reading.

- **Daily (30–60 min):** one cookbook notebook OR one Simon Willison post.
- **Weekly:** ship one small project (even a CLI). 24 projects in 6 months > 1 perfect project.
- **Monthly:** write one README or blog post comparing two approaches. Forces synthesis.

## Red flags that I'm drifting off-track

- Watching tutorials instead of building → stop, start a project.
- Reaching for LangChain abstractions → re-read what's NOT in my stack.
- Skipping evals "for now" → I'm not actually leveling up.
- Building toy demos that never deploy → ship to a URL or it didn't happen.
- Switching providers for fun instead of measured reasons → pick one for the task, commit.
