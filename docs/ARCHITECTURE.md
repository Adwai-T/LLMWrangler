# LLM Wrangler — Architecture

Status: target design remains proposed. Current state updated 2026-12-15 from user-reported folder listing, installation and test output, not independent source inspection.

## Current state

Initial installable CLI foundation demonstrated. Reported files: `pyproject.toml`, `src/wrangler/__init__.py`, `src/wrangler/__main__.py`, `src/wrangler/cli.py`, `tests/test_cli.py`. T02 guidance uses setuptools and routes `wrangler` and `python -m wrangler` to `cli.main`, with argparse help/version and installed metadata for version. Both launch routes and one unit test demonstrated. Provider, chat, streaming and tool components are not yet verified or claimed implemented.

## Target component relationships

```text
CLI / future UI
      |
Conversation controller / agent core <--- configuration, session storage
      |                  |
Provider contract        Tool registry / dispatch
      |                  |
LM Studio adapter        validation -> policy/approval -> execution
      |                  |
OpenAI-compatible API    file / process / web / browser tools
      |                  |
Local LLM                structured results / audit events
```

The CLI handles input, command routing, approval interaction and rendering. The core owns messages, steps and orchestration. A provider translates normalized messages/tool calls to the server protocol and normalizes responses. Tools declare schemas and return bounded structured results. The policy checks effective actions before side effects. Context selection and persistence are independent of display. Tool results are data, never policy or authority.

## v0.1 minimal design

`CLI -> chat controller -> provider -> LM Studio`. Configuration and logging support these modules. Use synchronous HTTPX and a stream iterator; the CLI handles rendering. Keep conversation state in memory. Provider errors are translated into meaningful application errors; no application code needs to parse the provider's raw response outside the adapter. Do not build a general plugin framework for this release.

Proposed file structure (create only when needed):

```text
src/wrangler/
  __init__.py
  __main__.py
  cli.py
  chat.py
  config.py
  models.py
  providers/
    __init__.py
    base.py
    openai_compatible.py
tests/
docs/
pyproject.toml
config.example.toml
README.md
.gitignore
```

## Interface evolution (design candidates, not frozen APIs)

| Concern | Proposed contract | Introduce |
|---|---|---|
| Provider | Accept normalized messages and options; yield text/metadata events or typed errors | v0.1 |
| Message | Role, content; later tool call IDs, arguments and tool results | v0.1–2 |
| Tool registry | Name, description, input schema, permission category and callable | v0.2 |
| Tool result | Success/error, bounded output, provenance, truncation indicator | v0.2 |
| Agent loop | Model step -> validate request -> check policy -> execute -> append result -> next step or stop | v0.2 |
| Workspace | Explicit root, canonical path checks, file size and output limits | v0.3 |
| Patch transaction | Proposed changes, base content identity, approval, apply/report | v0.4 |
| Command runner | Structured argv, working directory, timeout, output limit, cancellation and policy | v0.5 |
| Session store | Versioned durable data, explicit resume/delete, safe defaults | v0.6 |
| Context manager | Budget estimate, selected evidence, preserved instructions, truncation | v0.7 |
| Web fetcher | Network policy, bounded response, extraction and provenance | v0.8 |
| Browser adapter | Isolated session, bounded navigation/actions, separate approvals | v0.9 |
| Public extension surface | Documented versioned interfaces and compatibility tests | v1.0 |

## Agent loop target behavior

1. Receive task and effective user permissions; construct a bounded model request.
2. If the model returns text only, present the result. If tool calls are returned, validate names, arguments, capabilities and limits before considering execution.
3. Ask for approval for sensitive actions; deny unknown/disallowed calls, including calls from untrusted content.
4. Execute allowed tools, collect bounded results and preserve call correlation. Return explicit errors for recoverable failures; never pretend success.
5. Continue until final response, cancellation, timeout or configured step limit. Report partial completion and remaining work.

## Cross-cutting rules

- No default network access beyond the configured inference endpoint until web features are introduced. Optional cloud providers require clear user opt-in. Do not assume every compatible API supports the same fields or tool-call behavior.
- Workspace checks are required before filesystem actions; no process sandbox is implied by a working directory or approval prompt.
- Configuration precedence and logging behavior are to be decided in v0.1; example configs contain no real credentials. Avoid full prompt logging by default.
- Prefer typed errors, bounded resource use, injectable adapters and deterministic tests. Introduce concurrency only when necessary; initial architecture is synchronous.
- Record new architecture decisions in DECISION_LOG.md; if a decision becomes substantial, split into a dedicated ADR.
