# Contributing

Thank you for improving `{{PROJECT_NAME}}`. Contributions from humans and AI-assisted workflows follow the same evidence and review requirements; the accountable contributor remains responsible for the change.

## Before starting

- Check existing issues, discussions, ADRs, and open PRs for overlap.
- For security vulnerabilities, follow `SECURITY.md`; do not open a public issue.
- For material behavior/architecture changes, agree on scope and acceptance criteria before a large implementation.
- Read `AGENTS.md` and applicable directory guidance.

## Development

1. Create a short-lived branch from the protected default branch.
2. Keep the change small and focused; preserve compatibility unless explicitly approved otherwise.
3. Add/update tests and documentation with behavior.
4. Run the configured quick profile during development:

   ```bash
   python3 scripts/agent/verify.py --config governance/project.json --profile quick
   ```

5. Before a PR, run the PR profile and inspect the complete diff:

   ```bash
   python3 scripts/agent/verify.py --config governance/project.json --profile pr
   ```

If a check cannot run, explain the exact blocker. Do not disable or weaken checks to obtain a passing result.

## Pull requests

Complete the PR template. Include the problem/outcome, scope/non-goals, acceptance-criteria evidence, risks, migration/rollback, verification, and focused review requests. Disclose meaningful AI assistance when organization/project policy requires it, but do not paste private prompts, credentials, or sensitive transcripts.

PRs must satisfy configured required checks, ownership, review, and protected-branch policy. Review feedback is resolved with code/evidence or a documented disposition. Material new changes invalidate stale approval and verification.

## Commits

Use coherent commits with clear outcome-oriented messages. Do not include unrelated formatting, generated scratch data, secrets, personal information, or agent session artifacts. Commit/push actions by an agent require explicit user authorization.

## Design and security

Use ADRs for durable decisions with meaningful tradeoffs. Threat-model changes to trust boundaries, authorization, sensitive data, parsers/execution, dependencies, or production infrastructure. Dependency changes require need, source, license, maintenance, vulnerability, transitive, and lockfile review.

## Conduct

Be precise, respectful, evidence-led, and constructive. Critique the change, not the person. Follow the repository's code of conduct if present.
