# Decision Log

Baseline: 2026-12-14. Approved decisions reflect the project discussion; proposal IDs are reserved for review. Record any later changes with date, rationale, alternatives, trade-offs and affected releases.

| ID | Status | Decision | Rationale / trade-off |
|---|---|---|---|
| D01 | Approved | Local-first, optional cloud providers | Control data and models; provider differences need adapters |
| D02 | Approved | General coding first; extensible to web/browser | Useful early, avoids Salesforce coupling |
| D03 | Approved | Custom agent harness | Learn/control mechanisms; more engineering than a framework |
| D04 | Approved | Python 3.12+, VS Code, Git, pip/venv, pyproject | Practical lightweight setup; keep environments per device |
| D05 | Approved | HTTPX, Rich, argparse, pytest, TOML; synchronous initially | Simplicity and observability; concurrency deferred |
| D06 | Approved | LM Studio first, OpenAI-compatible API | Decouple inference from harness; verify feature compatibility |
| D07 | Approved | Windows-first, cross-platform architecture | Test actual environments; avoid promising untested support |
| D08 | Approved | Configurable autonomy, approvals by default | User control; actual process isolation still required for unattended execution |
| D09 | Approved | Modular capability-based releases, open-source-ready | Deliver early usable milestones; publication/license separate |
| D10 | Approved | CLI `wrangler`, Rich terminal; TUI later | Focus on core behavior |
| D11 | Approved | Cloud-chat-only collaboration, manual file/context sharing, no ChatGPT Git/other integrations | Cross-device continuity, lower tooling dependency; manual sync required |
| D12 | Approved | Practical learning for experienced JS/Apex developer; minimize Codex | Learn core Python and agent mechanisms; accelerate repetitive work |
| D13 | Proposed | Learn/Collaborate/Accelerate modes; self-dogfooding | Practical pace and relevant evaluation; avoid self-judgment |
| D14 | Proposed | Detailed future release specifications and QA thresholds | Structured roadmap; review before implementation |
| D15 | Proposed | Configuration precedence, provider event contracts, data storage and isolation details | Resolve in relevant release rather than overdesign early |

| D16 | Approved 2026-12-15 | Git Bash in VS Code as default development shell; other tools only when needed | Transferable Bash skills; Windows native Python remains in use; no extra terminal or WSL required |
| D17 | Implemented choice 2026-12-15 | Setuptools editable packaging; distribution metadata for version (per T02 guidance) | Simple installable CLI and one version source; installation verified, exact file contents not independently inspected |

## Pending technical decisions

- Initial model and actual LM Studio version/endpoint; supported tool-call format and streaming fields.
- Configuration precedence, file locations and logging defaults (v0.1).
- Schema validation approach and model capability handling (v0.2).
- Workspace path policy and ignore behavior (v0.3), patch representation/approval semantics (v0.4).
- Process isolation, command policy and cancellation on each supported OS (v0.5).
- Session format, project instruction precedence and retention (v0.6); context budget strategy (v0.7).
- Web/network policy and HTML parser (v0.8); browser framework and approval model (v0.9).
- Extension contract, supported OS/provider matrix, license and distribution (v1.0).

## New decision record

ID / Date / Status / Context / Chosen approach / Alternatives / Rationale / Risks and consequences / Affected files and releases / User approval evidence.
