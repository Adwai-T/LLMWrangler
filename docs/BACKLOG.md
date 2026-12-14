# Backlog

Uncommitted ideas; not requirements. Review at release boundaries. Do not add to an active release without scope approval.

| ID | Idea | Candidate stage | Why deferred / trigger |
|---|---|---|---|
| B01 | Full TUI | After CLI maturity | Only after interaction friction is observed |
| B02 | MCP integration | After v1 or when tool interoperability matters | Learn native tool calling first |
| B03 | Multiple agent roles | After single-agent reliability | Additional orchestration and evaluation complexity |
| B04 | Vector search / RAG | After v0.7 measurements | Basic deterministic search may be sufficient |
| B05 | Fine-tuning and custom inference engine | Separate project | LM Studio already handles inference |
| B06 | Container/OS sandbox for process tools | v0.5 design decision | Required before claiming isolated unattended execution; platform trade-offs |
| B07 | Optional cloud model adapter | Later releases / v1 review | Opt-in only; no implicit data transfer; not a ChatGPT integration |
| B08 | Salesforce-specific helpers | After generic agent | Keep core language and platform independent |
| B09 | GUI / web UI | After stable core | CLI is sufficient initially |
| B10 | Background agents / scheduled tasks | Post-v1 candidate | Security, cost and lifecycle complexity |
| B11 | Voice / multimodal input | Post-v1 candidate | Outside coding-first MVP |
| B12 | Documentation maintenance tool in Wrangler | After controlled edits | Dogfooding; cannot replace independent review |
| B13 | Automatic model selection / routing | After v0.7 evaluation | Requires reliable capability and performance measurements |
| B14 | Response caching | v0.7 optional | Avoid unsafe stale context and sensitive persistence |
| B15 | Public package/repository and license | v1 decision | Open-source-ready does not mean publication approved |

New item: ID, description, user value, trigger, dependencies/risks, candidate release, status (idea/accepted/deferred/rejected).
