# Development Playbook

Baseline: 2026-12-14. Cloud chat and manual sharing are the approved collaboration approach; the following operating details are proposed defaults.

## Roles and boundaries

You are the developer, owner and tester. ChatGPT is the architect, pair-programming mentor, reviewer and documentation drafter. Use VS Code, terminal and Git yourself. No external ChatGPT integration, Codex, Work mode, local-folder access or scheduled monitoring is needed. Private remote Git is optional for your own cross-device synchronization; do not connect it to ChatGPT. The agent application itself uses LM Studio; this is separate from the cloud ChatGPT Project.

## Development shell (approved 2026-12-15)

Use Git Bash in the VS Code integrated terminal by default. Prefer portable Python/Git commands, with OS-specific activation instructions where required. On Windows Git Bash: `source .venv/Scripts/activate`; on Linux Bash: `source .venv/bin/activate`; in PowerShell: `./.venv/Scripts/Activate.ps1` (subject to execution policy). Bash uses `echo $?` for numeric exit status; PowerShell uses `$LASTEXITCODE` for native commands. Introduce other terminal tools only if justified. Git Bash is not a Linux compatibility test.

## Start a session

1. Open the existing cloud release chat (or create one if the old chat becomes unwieldy).
2. Review PROJECT_STATUS and active release spec. Identify the next unfinished task, missing evidence and any scope conflict.
3. Share current relevant files, snippets, a sanitized folder listing, `git diff` or terminal output as needed. Label paths and local revision/date. Avoid whole-repository uploads for small changes; never include secrets, private customer data, model weights, `.venv` or `.git` contents.
4. Agree on a small outcome, its test and learning mode. Do not repeat setup that has already been verified.

## Implement a task

| Mode | Use | Expected assistant output |
|---|---|---|
| Learn | Python-specific concepts, agent loops, permissions, context | Short explanation with JS/Apex comparisons, small exercise tied to the product |
| Collaborate | Providers, data models, orchestration and tests | File paths, manageable code changes, explanation and verification commands |
| Accelerate | Repetitive setup, formatting, fixture boilerplate and docs | Ready-to-use code or file; only important caveats explained |

For each increment: define the result, explain necessary concepts, implement, run locally, share actual output, review and correct. Add deterministic tests as components are introduced, not just at the end. Use descriptive names, type hints at boundaries, focused functions, `pathlib` for paths, explicit exceptions and standard Python conventions. Introduce additional libraries after a specific need is demonstrated. Discuss before changing dependencies or established interfaces. Review changes before applying them.

## Close a session / change device

1. Share changed files or concise diffs and actual test output. State what was not run.
2. Ask ChatGPT to produce exact documentation updates and handover (see templates).
3. Apply updates locally, review diffs, then update cloud sources manually if affected. Use latest user-confirmed file versions; never silently overwrite recent edits.
4. If using Git across devices, commit intended changes (not secrets or environments), push yourself, and pull/clone on the other device. Otherwise use a manual file transfer. Keep independent virtual environments, LM Studio instances, models and machine-specific config.
5. Resume from the exact next action in PROJECT_STATUS, not from assumptions about old chats.

Recommended cloud chats: Discuss Agent Goals (master decisions), one per active release, separate debugging or research chat if needed. Archive rather than delete if you want to retain chat history; documentation should still be enough to resume independently.

## Release lifecycle

Plan -> approve scope -> break into tasks -> implement/test -> run acceptance cases -> assess defects and safety -> update docs -> review -> tag/version -> record release and plan next. Must/Should/Could means mandatory/desired/optional. Any failed Must or safety condition blocks release; explicitly record deferred Should items. Approval is human-controlled. No deadline-based shipping pressure. Do not claim a tag, commit or publication without user evidence.

### Task states

Unverified (no evidence), planned (scope agreed), in progress, implemented (code inspected or reported), tested (actual results), verified (criterion met), released (confirmed tagged/versioned distribution). A task may be blocked or deferred with a reason. A model output or code review is not proof of tests. Future releases are draft until reviewed.

### Change control

For a new idea, determine whether it fixes a current acceptance criterion or adds scope. Fixes stay in release; optional expansion goes to BACKLOG unless user approves. Record significant decisions, alternatives and consequences in DECISION_LOG. Update ROADMAP and release specs only for approved scope changes. Keep status as the checkpoint and avoid duplicating every decision across documents.
