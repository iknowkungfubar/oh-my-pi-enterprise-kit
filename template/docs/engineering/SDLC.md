# Software Development Life Cycle

## 1. Intake and triage

Create a problem statement, not a solution-shaped request. Capture:

- Desired outcome and affected user/operator.
- Current behavior and evidence.
- Acceptance criteria and explicit non-goals.
- Constraints: compatibility, time, data, performance, privacy, platforms.
- Risk tier and escalation triggers.
- Dependencies and known unknowns.

Reject false precision. If product behavior is genuinely undecided, ask before implementation.

## 2. Discovery and specification

Inspect the existing implementation, tests, schemas, config, recent relevant history, open issues/PRs when authorized, and durable decisions. Trace both producers and consumers across interfaces. Identify trust boundaries, lifecycle, failure behavior, observability, migration/rollback needs, and affected documentation.

For Tier 2/3 work, create or update `docs/templates/SPEC.md`. Express acceptance criteria as observable examples and counterexamples. Mark compatibility and data semantics explicitly.

Exit when the impact map is adequate to predict which components and tests should change. Do not demand exhaustive understanding of unrelated code.

## 3. Design

Prefer the least complex design that meets the contract. Evaluate:

- Correctness invariants and invalid states.
- Interface/schema evolution and compatibility.
- Ownership and dependency direction.
- Failure, timeout, retry, idempotency, cancellation, and concurrency semantics.
- Security/privacy and data lifecycle.
- Performance budgets and operational observability.
- Rollout, migration, recovery, and removal plan.

Record decisions with material, durable tradeoffs as ADRs. Do not create an ADR for routine local implementation choices.

## 4. Plan

Build a dependency-ordered plan. Each step includes:

- Outcome and owned paths/components.
- Acceptance criteria served.
- Preconditions and risk.
- Verification command or review method.
- Rollback or safe abort point where relevant.

Separate investigation, implementation, validation, and consequential action. Mark human gates before the action, not after it.

## 5. Implementation

Use test-driven or reproduction-first work when it clarifies behavior:

1. Reproduce the bug or define the new observable contract.
2. Make the smallest production change.
3. Run the narrowest relevant check.
4. Refactor only while checks remain green and the refactor is necessary for the change.
5. Repeat in small coherent batches.

Respect current style, central helpers, and dependency boundaries. Avoid mixed-purpose diffs. Generated, vendored, lock, snapshot, and migration files receive deliberate review appropriate to their role.

## 6. Verification

Run `scripts/agent/verify.py` with the appropriate profile. In addition:

- Map each AC to a test, deterministic inspection, or explicit human acceptance.
- Validate negative, boundary, failure, and recovery behavior proportional to risk.
- Inspect warnings, skipped tests, flaky retries, snapshots, coverage deltas, and artifact output.
- Verify docs/examples when they are executable.
- For bug fixes, show that the old behavior fails and the new behavior passes when feasible.
- For migrations, test forward, partial failure, retry/idempotency, compatibility window, and rollback/recovery.

A green profile means only that its configured gates passed. Check that the profile itself is complete for the change.

## 7. Independent review

Tier 2/3 candidates receive:

- QA verification against ACs and actual execution.
- Code review for patch-introduced correctness and maintainability.
- Security review when trust boundaries, auth, input, data, dependencies, or execution change.

Reviewers are read-only. Findings include location, trigger, impact, evidence, severity, confidence, and concrete remediation. The implementer fixes substantiated findings; the parent records dispositions. Rerun invalidated gates after any edit.

## 8. Integration and pull request

Prepare a small PR with:

- Problem and outcome.
- Scope/non-goals.
- AC-to-evidence map.
- Risk and security notes.
- Migration/rollback and operational impact.
- Exact verification results.
- Screenshots/traces only when they add evidence.

CI runs in a clean environment. Required checks, required review, ownership, conversation resolution, and branch freshness are enforced in GitHub, not by prompt.

## 9. Release and deployment

Release/deploy is always a separate Tier 3 action unless the user's current instruction explicitly authorizes it. Confirm exact artifact, revision, environment, version, target, values, approvals, change window, monitoring, and rollback.

Prefer immutable artifacts promoted across environments. Generate provenance/SBOM where the project requires it. Validate health and business/technical postconditions. Roll back or halt on defined triggers rather than improvising under pressure.

## 10. Operate and learn

Observe errors, latency, saturation, security signals, user impact, and rollback conditions. Capture incident lessons as tests, controls, runbooks, or ADRs—not only memory. Update the knowledge graph for durable component/interface/decision relationships. Remove temporary flags and compatibility paths on an owned schedule.

## Change-type overlays

| Change | Additional minimum controls |
| --- | --- |
| Bug fix | Reproduction/regression; adjacent-path review |
| Public API/schema | Compatibility matrix; consumer trace; versioning/migration |
| Dependency | Need, source, license, maintainer health, vulnerabilities, lock diff |
| Auth/security | Threat model; negative tests; secret/data review; security reviewer |
| Data migration | Backup/recovery, dry run, idempotency, partial failure, metrics |
| Concurrency | Race/deadlock reasoning, deterministic stress or model-based tests |
| Performance | Before/after benchmark with representative workload and variance |
| UI | States, responsive behavior, accessibility, visual evidence |
| CI/build | Clean-run proof, least permissions, pinned actions, cache threat review |
| Research-only | Research protocol, citations, contradiction and uncertainty analysis |
