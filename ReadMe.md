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

### Agent Foundation

| Tool | Function |
|---|---|
| `get_current_time` | Get system time |
| `calculate` | Perform supported mathematical operations |
| `list_directory` | List accessible files |
| `get_file_info` | Return file metadata |

> The model can select tools without being explicitly told which tool to use, chain multiple tool calls and correctly interpret their results.

### Code Explorer

| Tool | Purpose |
|---|---|
| `list_files` | Explore project structure |
| `read_file` | Read file contents |
| `search_files` | Search for text or patterns |
| `read_lines` | Read specific sections of large files |
| `get_project_tree` | Understand repository layout |
| `get_git_diff` | Inspect existing changes |

> The agent can independently explore multiple related source files and provide an accurate, evidence-based explanation.

### Coding Assistant

Introduce file creation, targeted code replacement, patch application, diff previews, modification approval, and protection against accidental overwrites.

> The agent can independently identify a problem, propose a modification, show the changes, and apply them after approval without touching unrelated files.

### Programming Agent

Enable an iterative development and debugging workflow.

### Intelligence and efficiency

| Feature | Benefit |
|---|---|
| `AGENTS.md` support | Understand project-specific instructions |
| Persistent conversations | Resume previous work |
| Context budgeting | Avoid exceeding context limits |
| Repository indexing | Locate relevant code efficiently |
| Conversation summarization | Reduce context consumption |
| Tool output truncation | Avoid filling context with unnecessary data |
| Task tracking | Maintain progress on complex tasks |
| Model-specific configurations | Adapt to different model capabilities |
| Response caching | Avoid unnecessary repeated work where appropriate |
| Model evaluation | Compare local LLMs using identical tasks |

### Beyond coding

| Tool | Capability |
|---|---|
| `fetch_url` | Retrieve webpage content |
| `extract_text` | Remove irrelevant HTML content |
| `extract_links` | Discover related pages |
| `browser_navigate` | Open a webpage |
| `browser_click` | Interact with page elements |
| `browser_type` | Enter text |
| `browser_screenshot` | Capture page appearance |

## Proposed technology stack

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

