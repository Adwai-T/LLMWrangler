# LLM Wrangler — Project Overview

Baseline: 2026-12-14 | Status: approved project direction; implementation unverified.

## Vision

Build a local-first, extensible Python agent harness, initially for CLI-based programming, with later web research, browser interaction and other general-purpose tools. Learn Python and LLM engineering by delivering usable software, not by completing unrelated beginner exercises. The LLM is the reasoning engine; Wrangler manages conversation, tools, permissions, context, execution and verification.

## Approved decisions

| Area | Decision |
|---|---|
| Name / CLI | LLM Wrangler / `wrangler` |
| Primary use | General, language-independent agentic coding |
| Model support | Local-first; optional cloud providers later |
| Platform | Cross-platform design, Windows-first testing |
| Agent harness | Own implementation; no initial agent framework |
| Development | Modular, incremental, capability-based releases |
| UI | Rich terminal initially, full TUI deferred |
| Autonomy | Configurable, approval by default for sensitive actions |
| Distribution | Open-source-ready; actual publication and license undecided |
| Language and IDE | Python 3.12+, VS Code |
| Tooling | Git, pip, venv, pyproject.toml, pytest |
| Libraries / formats | HTTPX, Rich, argparse, TOML |
| Execution | Initially synchronous |
| Model API | OpenAI-compatible, LM Studio first |
| Collaboration | Cloud ChatGPT Project only, manual exchange of files and context, no Git/other ChatGPT integrations, no required Codex or local-only chat |

## Design principles

Keep CLI, provider, conversation/agent core and tools independent. Use typed, testable contracts rather than coupling model behavior to terminal rendering. Start simple and measure before optimizing. Limit permissions and treat model outputs, repository contents and web content as untrusted. Keep data local by default; cloud provider support must be opt-in, with clear data handling. Model compatibility must be tested rather than presumed. Keep dependencies minimal and adopt more only when justified.

## Learning and collaboration

The developer already knows JavaScript and Salesforce Apex. Teach Python through small working increments. Learn important concepts, collaborate on core functionality and accelerate boilerplate. The developer remains in control of code, tests, Git and approvals. ChatGPT helps design, explain, review, troubleshoot and draft documentation using only information shared in chat. The user transfers changes manually. No live repository awareness is assumed.

## Product success

v0.3: useful read-only repository exploration. v0.5: controlled programming and debugging. v1.0: a stable, configurable agent platform with supported interfaces, documentation, verification and appropriate permission controls. Dogfooding on Wrangler's own repository is proposed, with independent tests and human review. Optimize for useful local models, including constrained hardware, without promising performance on untested configurations.

## Scope discipline

The approved roadmap is directional. Each detailed release plan must be reviewed before implementation. No fine-tuning, inference engine, multi-agent system, vector database, full TUI, MCP integration, Salesforce-specific connector or public distribution is required initially. Deferred ideas are tracked in BACKLOG.md. The application is distinct from our ChatGPT collaboration: planned cloud provider support for Wrangler does not authorize integrations in ChatGPT.
