# Progress Tracker

**Started:** 2026-05-12
**Target finish:** ~2026-11-12 (6 months, flexible)

**Current month:** Month 1 — Python + Backend Foundations
**Current project:** `01-fastapi-hello` — scaffolded, tested, running locally against Postgres. Deploy pending (needs Fly.io/Railway account).
**Last session:** 2026-05-12 — installed uv + Python 3.12, built async FastAPI CRUD on Postgres with SQLAlchemy 2.0 + Alembic + structlog. Tests green, smoke test against Postgres green.

> **Agent instructions:** update this file at the end of every session. Check off completed items. Add a one-line note under each completed project covering what I learned and any gotchas. If I got stuck, note the blocker and the date. Also append to the **Drills log** at the bottom each session.

---

## Month 1 — Python + Backend Foundations

- [x] Python 3.12 + `uv` set up, can run a script
- [x] FastAPI fluency: async endpoints, Pydantic (streaming still pending — covered in `02`)
- [x] Postgres + SQLAlchemy 2.0 + Alembic migrations working
- [ ] Inngest account + first webhook working
- [ ] Fly.io or Railway account + first deploy
- [x] Structured logging (`structlog` or `loguru`) in place

### Projects
- [~] `01-fastapi-hello` — local CRUD working, tests + smoke green; deploy step pending account
  - Learned: `expire_on_commit=False` is the default-ish pattern for async SQLAlchemy or attribute access after `commit()` blows up outside the session. Alembic with `async_engine_from_config` lets one async URL drive both app + migrations (no separate sync driver). SQLite `:memory:` in tests needs `StaticPool` + `check_same_thread=False` or the schema disappears between session opens. `structlog.contextvars` is the right place for request_id — every log in the request scope picks it up, no plumbing.
- [ ] `02-streaming-endpoint` — SSE endpoint, works with curl
- [ ] `03-async-job` — POST → Inngest → webhook returns result

### Milestone gate
- [ ] `/summarize` API deployed, streaming, Langfuse-traced, URL shareable with teammates

---

## Month 2 — Claude, All the Way Down

- [ ] Read every page of `docs.claude.com`
- [ ] Work through every notebook in `anthropic-cookbook`
- [ ] Tool use mastered: single / multi / parallel / `tool_choice` modes
- [ ] `instructor` + Pydantic for structured outputs
- [ ] Prompt caching: `cache_control`, breakpoints, measured hit-rate
- [ ] Vision + PDF input
- [ ] Batch API (real job submitted and retrieved)
- [ ] Citations API
- [ ] `claude-agent-sdk` basic agent loop

### Projects
- [ ] `04-claude-chat-cli` — streaming chat CLI with conversation memory
- [ ] `05-tool-use-demo` — 3 tools, parallel calls
- [ ] `06-cached-rag-precursor` — long doc, many questions, cache hit > 70%
- [ ] `07-batch-job` — 1000 inputs via Batch + Inngest webhook

### Milestone gate
- [ ] "Chat with my codebase" CLI in real daily use
- [ ] Cache hit > 70% measured
- [ ] Monthly cost estimated within $5

---

## Month 3 — Add OpenAI + Gemini

- [ ] OpenAI: Responses API, `response_format` strict, tools, structured outputs without `instructor`
- [ ] Gemini: `system_instruction`, 1M context, grounding with Search, multimodal
- [ ] LiteLLM: when to use, when to bypass
- [ ] Cost/latency/quality table across providers

### Projects
- [ ] `08-three-provider-summarizer` — same feature, 3 providers, A/B routable
- [ ] `09-gemini-long-context` — feature that only works with 1M context
- [ ] `10-gemini-grounded-search` — fact-checking with search grounding

### Milestone gate
- [ ] 3-provider summarizer deployed with real comparison data
- [ ] "Which provider for X?" answerable in under a minute

---

## Month 4 — Evals, Observability, Cost (The Moat)

- [ ] Golden dataset of 50–100 hand-curated examples
- [ ] Promptfoo suite running in CI
- [ ] LLM-as-judge evals understood (when valid, when bullshit)
- [ ] Langfuse self-hosted + wired into all projects
- [ ] Cost dashboards per user / feature / model
- [ ] Model router: Haiku/Sonnet/Opus by difficulty
- [ ] Retry/backoff matrix for every error code I've seen
- [ ] Provider fallback chain tested

### Projects
- [ ] `11-promptfoo-suite` — catches a deliberately introduced regression
- [ ] `12-langfuse-wired` — retrofit Langfuse into 04–10, cost dashboard
- [ ] `13-model-router` — cost down >40% with quality preserved
- [ ] `14-resilient-proxy` — survives simulated provider outage

### Milestone gate
- [ ] I push a prompt change, eval catches regression, I fix before shipping. Documented.

---

## Month 5 — RAG + Agents as Patterns

- [ ] Embeddings model selection (Voyage / OpenAI / Cohere) understood
- [ ] Chunking strategies: fixed / semantic / recursive / late-chunking
- [ ] pgvector hybrid search working
- [ ] Cohere reranking or cross-encoder
- [ ] Anthropic contextual retrieval implemented
- [ ] Recall@5 / MRR measurement set up
- [ ] Agent loop built from scratch (no framework)
- [ ] LangGraph tried, compared to bare-metal
- [ ] Memory: short-term, long-term, episodic

### Projects
- [ ] `15-rag-textbook` — recall@5 > 0.85
- [ ] `16-contextual-retrieval` — measured improvement over baseline
- [ ] `17-bare-agent` — 3+ tool calls, no framework
- [ ] `18-langgraph-agent` — same agent in LangGraph, compare DX

### Milestone gate
- [ ] RAG service with measured recall@5 > 0.85
- [ ] Bare-metal agent solves a multi-step task end-to-end

---

## Month 6 — Security, Scale, Real Ship

- [ ] Prompt injection defenses (read Simon Willison's catalog)
- [ ] PII redaction in logging pipeline
- [ ] Per-user rate limiting (Redis token bucket)
- [ ] Output validation: schema + content classifier
- [ ] SSE end-to-end (proxy → client)
- [ ] Multi-tenancy (if relevant)

### Projects
- [ ] `19-injection-defense` — documented vectors + tested mitigations
- [ ] `20-capstone` — one real shipped feature, real users, blog post

### Final gate
- [ ] Capstone live with real traffic and Langfuse traces
- [ ] Post-mortem-quality blog post written

---

## Session log

> Append a dated entry per session. Keep each entry under 5 lines: what we did, what I learned, what's next.

### 2026-05-12 — initialized
- Created `CLAUDE.md`, `ROADMAP.md`, `PROGRESS.md`. No code yet.
- Next: install Python 3.12 + `uv`, scaffold `projects/01-fastapi-hello`.

### 2026-05-12 — project 01 built
- Installed `uv` 0.11.13 and Python 3.12.13. Scaffolded `projects/01-fastapi-hello/`: FastAPI async + Pydantic v2, SQLAlchemy 2.0 async on Postgres (asyncpg), Alembic migrations driven through the same async URL, structlog with request_id contextvars, Docker Compose for local Postgres, pytest + httpx + in-memory SQLite (StaticPool) for tests, Makefile, README. 4/4 tests passing. Full CRUD smoke test against Postgres green (201/200/200/200/204/404/422). Logs show structured `request.complete` events with method/path/status/duration_ms/request_id.
- Blocker (not for now): deploy to Fly.io/Railway needs your account — `fly launch` or Railway project setup. Will pair on this when you're ready.
- Next: project `02-streaming-endpoint` — SSE endpoint streaming chunks; `curl` consumes it.

### 2026-05-12 — mastery system installed
- Confirmed Fly.io requires CC on signup. Switched deploy path to **Render (free web) + Supabase (free Postgres)**, no card. Added `Dockerfile` + `.dockerignore` to project 01 and rewrote its Deploy section with step-by-step Render+Supabase instructions (including the asyncpg URL prefix swap and the pooler-port-6543 gotcha).
- Created `DRILLS.md` — daily/weekly/monthly drill catalog covering token-math, whiteboard, cookbook, comparison, break-it, eval-first, and revisit drills. Each tagged with which mastery checkpoint it hits.
- Amended `CLAUDE.md`: every session opens with a drill, every project closes with stretch exercises in its README, every 4 weeks force a revisit. Added the 5 mastery checkpoints inline.
- Added 5 stretch exercises to `projects/01-fastapi-hello/README.md` — Vinod's between-session homework. He attempts them without agent help and brings questions next time.
- Next session: review stretch exercise answers, then deploy 01 to Render+Supabase, then start `02-streaming-endpoint`.

---

## Drills log

> Append one line per session: date · drill ID · project · 1-line takeaway. See `DRILLS.md` for IDs (D1–D6, C1–C5, B1–B6, E1, R1).

- 2026-05-12 · (system just installed, no drill ran this session) · — · —
