# Python and LLM Engineering Learning Log

The developer already knows JS and Apex. Skip basic programming fundamentals; learn these concepts in the relevant implementation. The table is a learning plan; practiced concepts are recorded separately below. Add a note or small code reference when actually practiced.

| Release | Python focus | LLM / software engineering focus |
|---|---|---|
| v0.1 | venv, packaging, imports, dictionaries, type hints, classes/protocols, iterators/generators, exceptions, TOML, pytest | HTTP/JSON, streaming, conversation state, provider boundary |
| v0.2 | dataclasses, callables, schema validation, dependency injection, mocks | Tool calling, structured errors, agent state, approval and step budgets |
| v0.3 | pathlib, file I/O, encodings, regex, iterators, temp directories | Workspace scope, search, evidence and output budgets |
| v0.4 | difflib, file writes, hashing, exceptions, test fixtures | Patch proposals, conflict detection, approval and atomicity trade-offs |
| v0.5 | subprocess, timeouts, process lifecycle, signals, testing | Agentic debugging, command policies, isolation and recovery |
| v0.6 | sqlite3 (proposed), serialization, migrations, config layering | Durable sessions, project instruction precedence, privacy |
| v0.7 | data structures, indexing, measurement, profiling | Token/context selection, task evaluation, model comparison |
| v0.8 | HTTPX deeper use, URL parsing, HTML parsing, optional concurrency | Web research provenance, network limits, prompt injection defenses |
| v0.9 | browser automation, lifecycle/context managers, async if justified | DOM/interaction tools, approvals, state isolation |
| v1.0 | packaging, public interfaces, compatibility testing | Extension contracts, release engineering, documentation |

## Quick mapping from prior experience

JS object/Map -> Python dict; Array -> list; null -> None; template literal -> f-string; try/catch -> try/except; async/await exists but event loop semantics differ; iterable/generator -> iterator protocol and yield; interface -> Protocol or abstract base class depending on need; Jest -> pytest; package.json -> pyproject.toml (not a one-to-one equivalent); fetch -> HTTPX. Use examples in the current feature, not detached courses.

## M01 — topics practiced or discussed (2026-12-15)

- T01: venv isolation, absolute activation paths and recreation after moving a project, interpreter selection, Bash vs PowerShell. Environment verified by user output.
- T02: pyproject metadata, build backend, editable install, distribution versus import name, `__init__.py`, `__main__.py`, entry points, argparse, type hints, f-strings, exit status, pytest and `capsys`. Installation, CLI and one test demonstrated. Exact code and individual conceptual mastery not independently verified.
- Next: HTTPX, HTTP status, JSON request/response and actual LM Studio inference.

## Session entry

- Date / release / task:
- Concept and why needed:
- Comparison to JS/Apex (if helpful):
- Code/example path:
- What I can now explain or implement:
- Follow-up question (optional):
