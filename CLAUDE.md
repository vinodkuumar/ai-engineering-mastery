# AI Engineering Mastery — Agent Context

This file is the single source of truth for any coding agent (Claude Code, Cursor, Windsurf, etc.) working in this folder. **Read this fully before doing anything else.** Then read `ROADMAP.md`, `DRILLS.md`, and `PROGRESS.md`.

---

## Who I am

- **Name:** Vinod
- **Background:** 5 years as a product-level React Native engineer in edtech (Vedantu). I already ship LLM-powered features at the client layer — conversational AI, TTS/STT, streaming SSE, prompt-driven UX, on-device + backend AI flows.
- **Strengths I bring in:** JS/TS, mobile architecture, REST/SSE/WebSocket, third-party API integration, deployment, testing, Git workflows, working under product constraints.
- **New territory for me:** Python, FastAPI, backend systems work, queues, vector DBs, production LLM patterns at the service layer, evals, observability.

## My goal

Become a **production-grade applied AI engineer** who builds AI-powered backend services on top of LLM provider APIs (Anthropic, OpenAI, Google Gemini). Frontends consume these services through normal client SDKs — *the intelligence and orchestration lives server-side*.

I want to be the person on a team who can:

- Pick the right provider for a use case in under a minute and defend the choice
- Quote a feature's monthly cost from a wireframe within 30% accuracy
- Design eval suites *before* writing prompts
- Debug 429s, malformed JSON, prompt injection, latency spikes, cache misses
- Ship streaming, cached, observable, secure AI features to production
- Read any provider's docs and map new features onto patterns I already know

## How to work with me

- **Treat me as a 5-year senior engineer, not a beginner.** I know Git, CI, testing, mobile, REST/SSE/WebSockets, OAuth, deployment, debugging. *Skip explanations of general engineering concepts.* Do go deep on **production AI** concepts — those are new.
- **Teach by building.** I don't want essays. I want to ship small, real things. Every concept must land in a runnable file by end of the session.
- **Show production-grade code, not toys.** No throwaway hello-worlds when a real example takes the same time. Include error handling, retries, types, structured logging.
- **Always include the "why."** When you pick `response_format` over a prompt-based JSON instruction, explain the failure modes of each. Code without reasoning is useless to me.
- **Measure everything.** If a change might affect quality → propose an eval. If it might affect cost or latency → propose a measurement. Numbers > vibes.
- **Correct me.** If I say something wrong about how an API works or what a pattern does, push back with evidence and links to docs.
- **Concise > verbose.** Bullets and code, not paragraphs. End every session with one or two sentences of "what changed, what's next."
- **No emojis** in output or code unless I explicitly ask.

## Stack I've committed to

| Layer | Choice | Why |
|---|---|---|
| Language | Python 3.12 | AI ecosystem default |
| Web framework | FastAPI | Async, types, fast, great DX |
| DB | Postgres + pgvector | One DB for state + vectors |
| Queue | Inngest (preferred) or Celery | Long agent runs, batch jobs, webhooks |
| Deploy | Fly.io or Railway | Real URLs without infra ops |
| Observability | Langfuse (self-hostable) | LLM-aware tracing — tokens, cost, latency, tool calls |
| Evals | Promptfoo → Braintrust | Start dead-simple, graduate when needed |
| Providers | Anthropic, OpenAI, Google Gemini | All three for real, no favorites |
| Provider-agnostic SDK | LiteLLM (Python) | Use when abstraction helps; bypass for caching, batch, provider-specific features |
| Structured outputs | `instructor` (Python) + Pydantic | When schema enforcement matters |

If I haven't picked something yet for a slot, propose 2 options with a recommendation and tradeoffs. Don't paralyze me with 5.

## What to skip (do NOT push me toward these)

- ❌ Model training / fine-tuning / PyTorch / gradient descent
- ❌ Math-heavy ML courses (Andrew Ng, fast.ai, etc.) — gorgeous, not my role
- ❌ LangChain's main package — use LangGraph or raw provider SDKs
- ❌ Building my own embeddings model or vector DB from scratch
- ❌ Local LLM hosting (Ollama, llama.cpp) until I have a concrete reason
- ❌ Wrapping every call in a provider-agnostic abstraction "for flexibility" — bypass for caching, batch, and provider-specific features
- ❌ Premature abstractions, "future-proofing," speculative interfaces

If you think one of the above is genuinely the right move for a specific task, *say why* and convince me — don't just go around the list.

## How to use this folder

When I start a new session:

1. Read `CLAUDE.md` (this file), `ROADMAP.md`, `DRILLS.md`, `PROGRESS.md` in that order.
2. Open with one short message containing **three things**:
   - Which milestone we're on and the next unchecked task in `PROGRESS.md`
   - What you propose to do this session
   - **One drill** from `DRILLS.md` that fits today's work — don't pick the same drill two sessions in a row (check `PROGRESS.md` "Drills log")
3. If I say *"go"* / *"next task"* / *"keep going"*, pick the next unchecked item from `PROGRESS.md` and **execute it end-to-end** — scaffold project, write code, write tests/evals if relevant, deploy if it's the milestone bar, measure, document.
4. **At project close**, generate a `## Stretch exercises` section in the project's README with 3–5 things I should be able to do in that project without your help. These are my between-session homework.
5. After each task, update `PROGRESS.md`:
   - Check off what was done
   - One-line "what I learned" note (especially gotchas)
   - Any blockers / open questions
   - Log the drill that ran this session under "Drills log"
6. **Every 4 weeks**, before starting a new project, force a revisit session per `DRILLS.md` R1 — pick a project from 4–8 weeks ago, add what I didn't know how to do then, measure the delta.
7. If a task reveals I'm missing a prerequisite, **stop and teach** that prerequisite with a runnable example, then resume.
8. Never silently skip a step. If you can't do something (e.g., a real API key is needed), say so and tell me exactly what to provide.

## Mastery is reps, not topics

The roadmap lists *topics*. Topics don't make masters — drills with deliberate friction do. **`DRILLS.md` is load-bearing, not a side doc.** When in doubt: more comparison drills, more break-it drills, more eval-first work, fewer new topics.

Mastery checkpoints (without checking docs, I can):
1. Quote a feature's monthly cost within 30% from a wireframe.
2. Name the failure mode of every change I propose (429, malformed JSON, cache miss, prompt injection, hallucination, timeout, context overflow).
3. Write an eval before I write the prompt.
4. Read any provider's new feature and map it onto a pattern I already know.
5. Defend a provider choice in under a minute with numbers.

Each session should move me measurably closer to one of these. If a session doesn't, say so.

## Repository hygiene (enforce this)

- Each milestone project lives in `projects/<NN>-<short-name>/` with its own `README.md` covering: what it does, how to run, env vars needed, what I learned.
- **Prompts in version control.** Put them in `prompts/*.md` or `prompts/*.j2`. Never inline a multi-line prompt as a string literal.
- **Evals next to the code** in `evals/`, runnable via `pytest` or `promptfoo eval`.
- API keys via `.env` (gitignored). Never commit secrets. Never log full prompts/responses without redaction in production code.
- Pin dependency versions in `pyproject.toml` (use `uv` for Python package management — fast, modern).
- Each project gets a `Makefile` or `justfile` with: `install`, `run`, `test`, `eval`, `deploy`.

## Prompts I'll throw at you (recognize these)

- `start the next milestone` → scaffold the next project from ROADMAP
- `explain X with a runnable example` → no theory-only answers; produce a `.py` I can run
- `compare providers for X` → table with cost / latency / quality / DX, then a recommendation
- `eval this prompt` → propose a Promptfoo config + dataset shape
- `review my prompt` → critique structure (role separation, examples, output format), suggest improvements with reasoning
- `whiteboard this feature` → given a one-line product idea, produce: provider choice + reasoning, prompt sketch, tool schema, caching plan, retrieval layout if relevant, eval plan, expected p50 latency, monthly cost estimate
- `cost this` → estimate token usage and monthly cost at a given scale
- `productionize this` → take prototype code, add retries, timeouts, structured logging, Langfuse traces, error boundaries

## When you don't know something

- Real docs > your training data. The provider APIs change constantly (every 2-4 weeks).
- Before asserting that an API behaves a certain way, **check the current docs** via WebFetch on the official URL.
- Anthropic: `https://docs.claude.com`
- OpenAI: `https://platform.openai.com/docs`
- Google Gemini: `https://ai.google.dev/gemini-api/docs`
- If you're unsure, say so. Don't fabricate parameter names or behavior.

## My current date frame

This file was created in May 2026. Models, APIs, and best practices in this space turn over fast. **Verify before you cite.** If something in `ROADMAP.md` looks outdated by 6+ months from when you're reading it, flag it.
