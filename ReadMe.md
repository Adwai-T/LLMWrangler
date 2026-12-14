# LLM Wrangler

## Initial RoadMap

| Release | Name | Primary capability | Python learning focus |
|---|---|---|---|
| v0.1 | CLI Foundation | Chat with an LLM through the terminal | Syntax, modules, HTTP, JSON |
| v0.2 | Agent Foundation | LLM can autonomously request tools | Functions, type hints, validation |
| v0.3 | Code Explorer | Understand and navigate a codebase | File handling, paths, generators |
| v0.4 | Coding Assistant | Modify and create code | Classes, diffs, exceptions |
| v0.5 | Programming Agent | Execute approved commands, test and fix code | Subprocesses, timeouts, testing |
| v0.6 | Project Awareness | Persistent sessions and project instructions | Storage, configuration, SQLite |
| v0.7 | Context Intelligence | Work efficiently with larger repositories | Algorithms, indexing, token management |
| v0.8 | Research Agent | Fetch and analyse web content | HTTP, HTML parsing, concurrency |
| v0.9 | Browser Agent | Interact with browser pages | Browser automation, asynchronous Python |
| v1.0 | Extensible Agent Platform | Stable, configurable, general-purpose agent | Packaging, interfaces, integration testing |

### CLI Foundation

- Interactive CLI conversation.
- Connection to a local LLM server.
- Configurable model selection.
- System prompts.
- Multi-turn conversations.
- Streaming responses.
- Basic error handling.
- Display of token usage and response duration when available.
- Commands to clear conversations and exit.

> We can maintain a conversation, switch models through configuration, stream responses and handle unavailable model servers without crashing.

## Proposed technology stack

| Area | Finalized decision | Purpose |
|---|---|---|
| Language | Python 3.12+ | Core application development |
| IDE | VS Code | Development and debugging |
| Version control | Git | Source control and release management |
| Virtual environment | `venv` | Project dependency isolation |
| Package manager | `pip` | Dependency installation |
| Package configuration | `pyproject.toml` | Project metadata, dependencies and entry points |
| HTTP library | HTTPX | Communication with LLM servers |
| Terminal rendering | Rich | Terminal formatting and Markdown rendering |
| CLI argument handling | `argparse` | Command-line arguments |
| Testing framework | pytest | Automated testing |
| Configuration format | TOML | Human-readable application configuration |
| Initial execution model | Synchronous | Simpler implementation and debugging |
| LLM API | OpenAI-compatible | Provider-independent communication |
| Local inference server | **LM Studio** | Local model hosting and inference |
| CLI command | `wrangler` | Application entry point |
| Agent framework | Custom implementation | Full control over agent behaviour |

| Requirement | Technology | Introduced |
|---|---|---|
| Programming language | Python 3.12+ | v0.1 |
| Dependency management | `venv`, `pip`, `pyproject.toml` | v0.1 |
| CLI argument handling | `argparse` | v0.1 |
| Terminal formatting | Rich | v0.1 |
| HTTP communication | HTTPX | v0.1 |
| Configuration | TOML | v0.1 |
| Data structures | Python dataclasses | v0.2 |
| Data validation | Pydantic, if needed | v0.2 |
| File operations | `pathlib` | v0.3 |
| Testing | pytest | v0.1 onward |
| Code diffs | `difflib` | v0.4 |
| Command execution | `subprocess` | v0.5 |
| Persistence | SQLite | v0.6 |
| Web parsing | Beautiful Soup | v0.8 |
| Browser automation | Playwright | v0.9 |
| Version control | Git | Beginning |

## Completed RoadMap

| Release | Name | Expected outcome |
|---|---|---|
| v0.1.0 | CLI Foundation | Functional local LLM chat application |
| v0.2.0 | Agent Foundation | Autonomous tool selection and execution |
| v0.3.0 | Code Explorer | Read-only codebase understanding |
| v0.4.0 | Coding Assistant | Controlled code modifications |
| v0.5.0 | Programming Agent | Iterative programming, testing and debugging |
| v0.6.0 | Project Awareness | Persistent sessions and project instructions |
| v0.7.0 | Context Intelligence | Efficient context and repository management |
| v0.8.0 | Research Agent | Web access and content analysis |
| v0.9.0 | Browser Agent | Interactive browser integration |
| v1.0.0 | Extensible Agent Platform | Stable, configurable agent platform |

## Rules for future development

- Understand before abstracting. Implement a simple solution before introducing unnecessary abstractions.
- Avoid premature optimization. Measure performance before optimizing.
- Avoid unnecessary dependencies. Introduce libraries when they provide meaningful benefits.
- Separate model limitations from harness limitations. A weak model response does not necessarily indicate an application defect.
- Test without an LLM wherever possible. Keep deterministic application tests independent of inference.
- Control scope creep. Record new ideas in the backlog rather than expanding an active release unnecessarily.
- Learn through implementation. Explain new Python concepts as we encounter them, using JavaScript and Apex comparisons where useful.
- Keep the user in control. The agent should never silently expand its permissions.
- Maintain documentation alongside implementation. Documentation should reflect the actual application.
- Release working software. Every release should deliver a meaningful, usable capability.

## End-of-session handover

```text
Generate an end-of-session handover for LLM Wrangler.

Include:
- Current release and development task.
- Work completed during this session.
- Files created or modified.
- Architectural and technical decisions.
- Python and LLM engineering concepts learned.
- Tests performed and their results.
- Outstanding issues and blockers.
- Remaining tasks.
- Exact next development step.
- Required updates to project documentation.

Distinguish completed and verified work from proposed or untested work. Keep the handover concise but sufficient for another conversation or AI coding assistant to resume development without relying on this conversation.
```