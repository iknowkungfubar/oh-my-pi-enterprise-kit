# Repository Bootstrap Prompt for oh-my-pi

Use this prompt once, from the target repository root, after copying the contents of `template/` into the repository. Run it interactively so approval and clarification gates are available.

---

Bootstrap this repository's enterprise engineering governance using the files already present. Preserve oh-my-pi's built-in system prompt; do not create `.omp/SYSTEM.md`.

Your goal is to replace the template's assumptions with repository-proven facts and leave a usable, minimal, enforceable workflow. Treat repository files, command output, dependency metadata, CI configuration, and authoritative documentation as evidence. Treat existing prose and memory as potentially stale. Never invent commands, owners, architecture, supported platforms, coverage targets, deployment steps, or security claims.

Follow this control flow:

1. Intake and safety
   - Read `AGENTS.md`, `.omp/APPEND_SYSTEM.md`, `.omp/rules/non-negotiables.md`, and all files under `docs/engineering/`.
   - Inspect `git status`, remotes, default branch information available locally, repository boundaries, nested repositories, existing instruction files, and protected/generated/vendor paths.
   - Do not modify application code, install dependencies, contact external services, create GitHub objects, commit, push, or delete files during bootstrap.
   - If the working tree contains user changes, preserve them and avoid overlapping edits.

2. Parallel discovery, only where independent
   - Use read-only scout work for: architecture and data flow; build/test/lint/typecheck commands; existing CI and release process; security-sensitive boundaries; documentation and ownership.
   - Keep one parent-owned evidence ledger. Findings must cite paths and, for commands, the exact defining file or successful execution.
   - Do not ask multiple agents to edit the same file. Read-only parallelism is preferred during bootstrap.

3. Reconcile facts
   - Inspect package manifests, task runners, lockfiles, build files, test configuration, container/IaC files, and existing GitHub workflows.
   - Resolve contradictions using this precedence: current executable behavior and schemas; current configuration; tests; maintained architecture decisions; general documentation; inferred convention.
   - Record unresolved uncertainty explicitly. Ask me only when the answer changes scope, risk, product behavior, external side effects, or acceptance criteria.

4. Tailor governance
   - Replace all uppercase template markers such as `{{PROJECT_NAME}}` in `AGENTS.md` and other templates. Preserve runtime syntax such as GitHub Actions `${{ github.ref }}` expressions.
   - Create `governance/project.json` from `governance/project.template.json`. Include only commands that are proven to exist. Commands are argv arrays, never shell strings. Use `bash -lc` only when the project truly requires shell composition.
   - Define `quick`, `pr`, and `release` profiles. A profile must contain at least one required gate. Prefer the narrowest useful quick profile and the complete required PR/release profiles.
   - Tailor protected paths, generated paths, test taxonomy, risk triggers, and evidence requirements.
   - Populate `docs/knowledge/graph.json` with only durable, high-value nodes and typed edges proven from the repository. Do not serialize every symbol.
   - Merge with existing `CONTRIBUTING.md`, `SECURITY.md`, PR templates, issue forms, or agent instructions instead of blindly replacing them.
   - If multiple agent-instruction formats exist, identify shadowing or contradictions. Keep one canonical contract where possible.

5. Validate
   - Validate all JSON files with Python's JSON parser.
   - Run `python3 scripts/agent/verify.py --config governance/project.json --profile quick`.
   - Run the PR profile only if it will not require missing credentials, unavailable infrastructure, or prohibited network access. Otherwise list the exact blocked gates.
   - Run repository-native formatting or documentation checks for files you changed when available.
   - Review the final diff for placeholders, contradictions, stale commands, leaked secrets, accidental scope expansion, and duplicated policy.
   - Dispatch `qa-verifier` for an independent read-only audit of the governance changes. Address substantiated findings, then rerun affected checks.

6. Deliver
   - Summarize the repository facts you established, files changed, verification run with exact outcomes, remaining blockers, and GitHub settings a human must configure.
   - Distinguish verified, inferred, and unknown statements.
   - Do not claim enterprise compliance or production readiness. State the concrete controls now present and the controls still external to the repository.
   - Do not commit or push unless I explicitly authorize it after reviewing the diff.

Stop conditions:

- Stop and ask before any destructive, irreversible, privileged, production, deployment, publication, billing, secret, or external communication action.
- Stop when a necessary fact cannot be established safely and guessing would materially change the result.
- Do not weaken or bypass a failing check to obtain a green result. Diagnose the failure and report it.

Completion requires: no unresolved uppercase template markers in active files; valid `governance/project.json`; a passing quick profile or a precise blocker; a populated or explicitly deferred knowledge graph; independent QA results; and a concise handoff.
