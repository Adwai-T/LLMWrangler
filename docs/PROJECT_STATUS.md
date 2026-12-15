# LLM Wrangler — Project Status

Last updated: 2026-12-15 | Checkpoint: M01 — Foundation | Local revision: uncommitted changes reported; commit unknown

## Current release and task

v0.1.0 — CLI Foundation. T01 and T02 have met their principal working outcomes. Next: T03 — First working LLM API request. M01 functional checkpoint reached; numeric CLI exit code and Git review remain small follow-ups. No release has been tagged or published.

## Confirmed

- Approved goals, roadmap and technology stack remain unchanged. Cloud-chat-only collaboration, manual file sharing, no ChatGPT integrations; Codex not required.
- Windows desktop, Python 3.15.2, pip 26.2.2 (reported before installation), Git 2.36.1; virtual environment recreated after project relocation and verified.
- VS Code interpreter configured (user confirmation). Git Bash in VS Code is the preferred development shell; latest T02 output was from PowerShell.
- LM Studio `/v1/models` at `http://127.0.0.1:1234/v1/models` returned model identifiers. Actual chat inference not yet tested. Candidate initial model: `qwen/qwen3-1.7b` (not a binding selection).
- Editable distribution `llm-wrangler==0.1.0` built and installed with pytest 9.2.0. Package import/version, module launch, CLI launch, `--version`, `--help` and first unit test demonstrated by user output.

## Task status

| Task | Status |
|---|---|
| T01 — Environment | Complete for setup; live inference belongs to T03 |
| T02 — Package and CLI | Working outcome verified; exact numeric exit-code check pending |
| T03 — First API request | Next |
| T04–T13 | Not started / no evidence |
| v0.1 release acceptance | Not complete |

## Latest test evidence

`python -m pytest -v`: `tests/test_cli.py::test_main PASSED`, 1 passed in 0.06s, Windows, Python 3.15.2, pytest 9.2.0, project `.venv`. User ran tests; ChatGPT did not execute local commands. PowerShell `$?` returned `True`, not a numeric exit code. Both launch routes were reported; a later `wrangler` run showed the full banner.

## Decisions and learning

Git Bash chosen as default shell; introduce other terminal tools only when needed. Setuptools editable build and installed distribution metadata version lookup were proposed and used in the T02 implementation guidance; installation verified, exact source not independently inspected. Covered venv portability, package layout, imports, entry points, type hints, argparse, f-strings, exit status and pytest fixtures.

## Outstanding / risks

- Confirm numeric exit status (Bash `echo $?` or PowerShell `$LASTEXITCODE` immediately after `wrangler`). Activate venv using the correct shell script.
- Review `git status`: `Python.md` deletion, untracked `notes/` and `Implementation.md`, and intended source/config/test changes. No commit confirmed.
- HTTPX/Rich compatibility and live model inference still unverified. Backup environment deletion and latest cloud source refresh not confirmed.
- Detailed release options and future technical decisions remain open as documented.

## Exact next action

Review and apply M01 documentation changes, verify numeric exit code, stage only intended changes and optionally commit the foundation. Then add HTTPX as a runtime dependency in `pyproject.toml`, reinstall editable package, and perform a small non-streaming request to LM Studio `/v1/chat/completions`. Inspect the actual JSON before introducing provider abstraction (T04). Refresh this status and active release specification in cloud project sources manually.
