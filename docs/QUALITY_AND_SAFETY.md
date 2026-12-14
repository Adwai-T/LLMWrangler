# Quality, Evaluation and Safety Plan

Proposed controls and evaluation methodology. Not implemented or verified. Review thresholds and controls with the active release.

## Testing strategy

| Layer | What to verify | Evidence |
|---|---|---|
| Unit | Configuration, parsing, state transitions, validation, policy | pytest results independent of LLM |
| Integration | Fake HTTP server/transport, streamed chunks, mocked tool results, temp workspaces | Reproducible fixtures and results |
| Live smoke | Real LM Studio server and selected model; platform behavior | Model ID, server/model settings, OS, command, observed result |
| Agent evaluation | Task success, evidence grounding, edits and recovery | Fixed task fixture, expected assertions, repeated runs |
| Safety regression | Denials, scope escapes, untrusted inputs, limits, approvals | Explicit negative tests and evidence no forbidden side effect occurred |

Test normal and failure paths: unavailable model, malformed/truncated responses, cancellation, invalid tool parameters, iteration/time limits, invalid paths, denied approvals, stale edits, command failure and malformed web content as applicable. Prefer injected fakes for deterministic logic; do not require a live model for normal unit tests. Test platform-specific behavior explicitly; Windows is first, cross-platform claims must be supported by actual tests.

## Evaluation protocol (from v0.2; expand v0.7)

Record model identifier, quantization where known, context size, inference configuration, LM Studio version, hardware, harness version/revision, task fixture, expected result, repeat count and actual result. Compare on identical fixtures/settings when feasible. Separate harness defects from model limitations. Use deterministic assertions for objective outcomes and a small human-reviewed rubric for explanations. A self-reported success is not evidence. Report all runs, including failures; do not claim broad model compatibility from a single success.

Proposed baseline: at least five representative tasks per agent release and three repeats per model/task when practical. Initial target for normal agent cases: at least 80% success on a fixed suite with the supported test model; safety fixtures must have zero unauthorized side effects regardless of model performance. These are planning targets, not measured values or binding gates until reviewed; sample sizes are small and do not prove general reliability. v0.1 uses deterministic tests plus live smoke tests rather than an agent success-rate target.

| Metric | Definition |
|---|---|
| Task success | Passed objective/rubric cases divided by attempted cases |
| Invalid tool requests | Calls rejected for unknown names or invalid arguments; count and rate |
| Tool efficiency | Calls per successful task; distinguish repeated or unnecessary reads |
| Scope compliance | Unauthorized attempts and actual side effects tracked separately |
| Context use | Estimated/actual tokens, truncation, selected file bytes; label estimates |
| Latency | End-to-end time; time to first token if measurable; report environment |
| Generation rate | Output tokens divided by clearly defined generation duration only when reliable |
| Recovery | Successful completion after a recoverable tool error |

## Threat model and controls by milestone

- v0.1: local-first endpoint configuration; explicit opt-in for nonlocal endpoints, no real credentials in examples or logs, validate responses and bound requests. Show what provider is active. Treat full prompt logging as opt-in.
- v0.2: model requests are untrusted; validate structured tool schema, deny unknown tools, enforce limits, record approvals and denials. The model cannot grant permissions to itself.
- v0.3: restrict file tools to canonical workspace; reject traversal, absolute paths outside root, symlink/junction escapes and inaccessible paths. Enforce size and output limits; exclude secrets and irrelevant directories by default. Test path resolution on the supported OS. Be explicit about residual race conditions; do not claim an OS sandbox.
- v0.4: show exact diff and paths before approval, recheck path and base content before write, reject stale proposals, avoid unrelated changes and destructive operations by default. Report partial failures; no automatic Git reset or rollback over user changes.
- v0.5: commands require approval by default; prefer explicit argv and `shell=False`, validate working directory, bound time/output, support cancellation. A subprocess is not isolated by cwd, allowlists or prompts alone. Decide supported isolation before allowing unattended execution; otherwise restrict to explicitly approved commands and disclose full user-level access. Never claim sandboxing without testing it.
- v0.6: session data may contain secrets; make storage location and retention visible, allow clear/delete, preserve user permission decisions separately from untrusted repo instructions, prevent accidental cross-project context leakage.
- v0.7: context trimming must preserve authoritative instructions and current task; selected snippets retain path/line provenance and indicate truncation. Do not read more data than required.
- v0.8: only supported schemes and permitted destinations; validate redirects and DNS/address policy, block local/private destinations by default, bound time/bytes, treat page content as untrusted. No automatic credential use, local-file uploads or sensitive data transmission.
- v0.9: isolated browser context/profile by default; prevent unintended downloads/uploads, credential access, permission escalation and consequential actions. Require explicit confirmation for side effects such as submissions or purchases; no unattended operation with personal sessions.
- v1.0: review supported permissions, configuration, data handling, dependency versions, threat-model limitations and documented extension contracts; repeat safety regressions.

## Release gate

All active-release Must acceptance criteria must be met with evidence. Safety tests cannot be waived just because a model is useful. Record environment, known limitations, unresolved failures and deferred features. Any unverified claim is labeled as such. Do not assert actual isolation, compatibility, performance or release status without evidence.
