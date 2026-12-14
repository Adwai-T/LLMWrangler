# LLM Wrangler — Roadmap

Baseline: 2026-12-14. Capability-based, not calendar-based. Approved high-level direction; detailed release boundaries and criteria are proposed until reviewed. No release implementation verified.

| Release | Name | Outcome | Main dependency | Specification |
|---|---|---|---|---|
| v0.1.0 | CLI Foundation | Installable local LLM chat with streaming/configuration | LM Studio API | [Plan](releases/v0.1.0.md) |
| v0.2.0 | Agent Foundation | Validated tool calls, permissions, bounded agent loop | Provider and chat contracts | [Plan](releases/v0.2.0.md) |
| v0.3.0 | Code Explorer | Read-only codebase understanding with evidence | Tool registry and path policy | [Plan](releases/v0.3.0.md) |
| v0.4.0 | Coding Assistant | Controlled file edits and creation with diff review | Read-only file tools | [Plan](releases/v0.4.0.md) |
| v0.5.0 | Programming Agent | Approved commands, test and fix cycles | Safe edit workflow | [Plan](releases/v0.5.0.md) |
| v0.6.0 | Project Awareness | Persistent sessions and project instructions | Agent history and configuration | [Plan](releases/v0.6.0.md) |
| v0.7.0 | Context Intelligence | Efficient context/search and repeatable model evaluation | Session/tool metadata | [Plan](releases/v0.7.0.md) |
| v0.8.0 | Research Agent | Web fetching, extraction and source-based analysis | Tool permissions/context budgets | [Plan](releases/v0.8.0.md) |
| v0.9.0 | Browser Agent | Controlled interactive browser automation | Network policy and web tools | [Plan](releases/v0.9.0.md) |
| v1.0.0 | Extensible Agent Platform | Stable interfaces, packaging, compatibility and docs | Validated earlier capabilities | [Plan](releases/v1.0.0.md) |

## Milestones

- v0.1: first working CLI; understand the message lifecycle end to end.
- v0.3: first practical coding value; analyze Wrangler or another permitted repository without edits.
- v0.5: first full coding loop; propose, apply approved edits, run approved tests, report results.
- v0.7: optimize with measured local-model evaluations, not assumptions.
- v0.9: extend the same core to browsing without compromising boundaries.
- v1.0: first stable supported interface; not a promise of full autonomy or public release.

## Release decisions

Freeze the active release scope before coding; prioritize Must / Should / Could and defer the rest. A release requires all Must criteria with evidence; Should omissions need explicit review; failing safety criteria block release. Patch versions address fixes within the current capability. Minor versions introduce capabilities before 1.0; breaking changes may occur during 0.x and must be documented. At 1.0, adopt a defined compatibility policy for public interfaces. Review later releases when new evidence appears; splitting or resequencing is allowed with an approved decision. No release dates or throughput commitments are set.

## Dogfooding (proposed)

Use v0.1 for coding questions, v0.2 for tool-call experiments, v0.3 for self-repository exploration, v0.4 for controlled patches, v0.5 for iterative test fixes, v0.6 for project-aware sessions, v0.7 for benchmark cases, v0.8 for documentation research. Use disposable fixtures or branches, independent tests and human review. Never let a self-evaluation override permission or quality gates.
