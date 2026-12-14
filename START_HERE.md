# LLM Wrangler — Complete Project Planning Pack

Planning baseline 1.0 | 2026-12-14 | Planning documents only; not an application release.

This is the successor to the Planning Starter Pack. It covers v0.1.0 through v1.0.0 and establishes a manual, cloud-chat-only collaboration workflow. No ChatGPT GitHub integration, local-only chats, Work mode, Codex, automated folder monitoring, or connector access is required. Git remains the approved source-control tool; a remote repository is optional and is managed by you outside ChatGPT.

## Start here

1. Extract to a temporary directory first. Compare with your existing files, especially any current status or release documents. Merge rather than overwrite more recent work. No source code is included.
2. Copy `docs/` into the repository. Keep `PROJECT_INSTRUCTIONS.txt` available locally; paste its contents into the existing LLM Wrangler cloud Project instructions (if your interface has that option).
3. Upload these six sources into the existing ChatGPT Project: `PROJECT_OVERVIEW.md`, `ROADMAP.md`, `PROJECT_STATUS.md`, `ARCHITECTURE.md`, `DEVELOPMENT_PLAYBOOK.md`, and `docs/releases/v0.1.0.md`. The files are snapshots; if a Project source limit applies, prioritize overview, roadmap, status and active release. Keep the rest locally and attach on demand. Do not upload the whole ZIP as the only source.
4. Start a new cloud chat called `v0.1.0 — CLI Foundation`. Use the start/resume prompt in `docs/templates/CHAT_PROMPTS.md`.
5. Share the actual repository state, review the proposed v0.1.0 requirements, then begin the first incomplete task. A new chat does not require restarting the project.

## Document map

| Document | Responsibility | When to update |
|---|---|---|
| `PROJECT_INSTRUCTIONS.txt` | Stable cloud-chat collaboration rules | When workflow changes |
| `docs/PROJECT_OVERVIEW.md` | Approved vision, stack, decisions | On approved project-level change |
| `docs/ROADMAP.md` | Release sequence and milestones | On release planning/change |
| `docs/PROJECT_STATUS.md` | Single current checkpoint, next action | Each meaningful session |
| `docs/ARCHITECTURE.md` | Current vs target design, interfaces | When architecture changes |
| `docs/DEVELOPMENT_PLAYBOOK.md` | Manual collaboration, learning, release process | On workflow change |
| `docs/QUALITY_AND_SAFETY.md` | Test/evaluation and permission strategy | As features evolve |
| `docs/DECISION_LOG.md` | Approved decisions and proposals | On decision |
| `docs/BACKLOG.md` | Deferred ideas | On discovery/prioritization |
| `docs/LEARNING_LOG.md` | Python and LLM engineering learning map | When concepts are practiced |
| `docs/CHANGELOG.md` | Actual release notes | At release |
| `docs/releases/` | Ten release specifications | Review active version before coding |
| `docs/templates/` | Reusable prompts, handover and release templates | As needed |

## Source of truth and versioning

Your latest locally maintained Markdown and verified source code are authoritative for implementation status. Approved decisions govern scope; status records evidence; future specifications describe intent. Never silently resolve a conflict between them. ChatGPT cannot see your local changes unless you share them. When updating a document, apply the returned replacement or patch locally, then refresh the cloud Project source if relevant. Retain only one active cloud snapshot per document name where possible. Add a date or commit identifier in handovers so we know which snapshot is being discussed.

The roadmap and stack come from the approved conversation baseline. All detailed release scopes, suggested metrics and security implementations are planning proposals until reviewed; v0.1.0 was not yet explicitly approved. No code, tests, installed dependencies or local repository status have been verified. No project settings, cloud sources, or local repository files have been changed by creating this pack.
