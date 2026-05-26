# Week 13 - LLMOps

Production-grade LLM application with guardrails,
prompt caching, and observability patterns.

## What it does
- Input guardrails — blocks prompt injection and jailbreak attempts
- Relevance filtering — redirects off-topic questions politely
- Output validation — catches empty or malformed responses
- Prompt caching — reduces API costs on repeated system prompts
- Clean separation of concerns — guardrails, chat, and main logic

## What I learned
- LLMOps — observability and production patterns for LLM apps
- Guardrails — input validation, relevance filtering, output validation
- Prompt caching — cache_control ephemeral for cost reduction
- Langfuse — LLM tracing and observability (v4.x OpenTelemetry based)
- getattr() — safely accessing object attributes with defaults
- Why prompt caching requires 1024+ token minimum to activate
- Difference between prototype guardrails and production guardrails

## Guardrails implemented
| Guardrail | What it catches |
|---|---|
| check_input() | Prompt injection, jailbreak attempts |
| check_relevance() | Off-topic questions outside India domain |
| validate_output() | Empty or malformed Claude responses |

## Key finding
Prompt caching requires minimum 1024 tokens in the cached content.
System prompts under this threshold don't activate caching.
In production apps with large system prompts — caching saves 80-90% costs.

## Tech Stack
- Claude Haiku (Anthropic API)
- Langfuse 4.x (observability)
- Custom guardrails (input/output validation)

## How to run
1. Clone the repo
2. Create virtual environment and activate it
3. pip install anthropic python-dotenv langfuse
4. Create .env with ANTHROPIC_API_KEY and Langfuse keys
5. python main.py
