# Reusable Cloud Chat Prompts

Copy only the prompt needed. No integrations, local access, or Codex are assumed.

## Start / resume a release

> We are developing LLM Wrangler in cloud chat only. Review the available PROJECT_OVERVIEW, ROADMAP, PROJECT_STATUS, and active release specification. Treat them as snapshots; ask for the smallest missing file or evidence. Identify the next unfinished task, any unresolved scope decisions, and the expected verification. Do not assume local access, run status or implementation progress. Use guided pair programming; I know JS and Apex, so teach Python-specific concepts when needed. Keep changes small and give exact file paths and test steps. Wait for my actual results before marking work verified.

## Share current file context

> Release/task: [version / ID]. Snapshot date/revision: [if known]. I am sharing [paths and files/diff]. Goal: [expected behavior]. Actual behavior: [observed]. Tests run: [command/result or not run]. Please review only relevant changes, identify the cause or next step, and propose precise edits. Do not assume other files match unless I share them.

## End-of-session checkpoint

> Review the work and evidence shared in this chat against the active release scope. Draft the complete updated PROJECT_STATUS.md (or a precise patch if large) and changes to the affected release/decision/learning documents only. Record completed vs tested vs verified work, actual test commands/results, blockers, open decisions, file paths and exact next step. Identify which cloud source snapshots I should replace. Do not claim that you updated my local files or cloud sources. I will apply and share the updates manually.

## Review release readiness

> Compare the current release spec with the shared implementation and test evidence. Make a criterion-by-criterion pass/fail/unverified table. Identify blocking Must/safety failures, deferred Should/Could items and known limitations. Draft changelog and final release checklist only if justified. Do not mark released or assume a Git tag exists. Recommend next action and wait for my approval of the release.

## Approve / change scope

> Evaluate this new feature or architectural change against our active release. Explain benefit, complexity, dependencies, safety implications and alternatives. Recommend current scope or backlog. Do not modify the approved plan until I decide. After approval, draft the affected roadmap, release and decision-log updates.
