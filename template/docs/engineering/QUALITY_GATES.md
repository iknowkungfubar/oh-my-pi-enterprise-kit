# Quality Gates

## Gate philosophy

Gates answer explicit questions with reproducible evidence. They are not rituals and they do not transfer responsibility to tools. Required gates fail closed; optional/advisory gates remain visible but do not masquerade as requirements.

Configure exact commands in `governance/project.json`. The verifier executes argv arrays without a shell unless the configuration explicitly invokes one.

## Profiles

### Quick

Purpose: fast feedback during implementation. Typical contents:

- Formatting check for touched languages.
- Static lint on affected scope.
- Type/schema compile for affected module.
- Targeted unit/regression tests.

Target duration: short enough to run repeatedly. Quick is not sufficient for merge unless the project explicitly has no broader applicable checks.

### PR

Purpose: clean-environment merge confidence. Typical contents:

- Reproducible dependency install with lock enforcement.
- Formatting, lint, type/schema checks.
- Unit and integration tests.
- Build/package validation.
- Security/dependency/license scans appropriate to the project.
- Documentation/example checks.
- Coverage or mutation thresholds only when meaningful and maintained.

### Release

Purpose: verify an exact release candidate. Include PR gates plus applicable:

- End-to-end/contract/compatibility tests.
- Migration rehearsal and recovery validation.
- Artifact integrity, SBOM, provenance, signatures.
- Vulnerability policy at release severity threshold.
- Performance/reliability budgets.
- Installation/upgrade/uninstall smoke tests.
- Operational preflight and post-deploy checks.

## Acceptance matrix

For each AC, record:

| AC | Evidence | Result | Revision/state | Notes |
| --- | --- | --- | --- | --- |
| `AC-1` | Test/check/review identifier | Pass/fail/blocked/not-run | Commit SHA or working-tree description | Limits |

An AC without evidence is unmet unless it is explicitly human-judgment-based and the authorized human accepted it.

## Required properties by risk

| Property | Tier 1 | Tier 2 | Tier 3 |
| --- | --- | --- | --- |
| Scoped diff review | Required | Required | Required |
| Targeted behavior tests | Required | Required | Required |
| Full PR profile | As applicable | Required | Required |
| Independent QA | Recommended | Required | Required |
| Security review | On trigger | On trigger | Required for security/external action |
| Rollback/recovery | Note if relevant | Required for stateful/high-blast change | Exercised or explicitly approved |
| Human approval | Only for consequential action | For exceptions/risk acceptance | Point-of-risk required |

## Test design

Use the lowest layer that proves the property:

- Unit: local invariants and edge cases.
- Component/contract: boundary semantics and producer/consumer agreement.
- Integration: real adapters, persistence, queues, files, protocols.
- End-to-end: critical user/operator journeys, kept few and stable.
- Property/fuzz/model-based: parsers, protocols, state machines, algebraic invariants.
- Security: authorization negatives, injection boundaries, unsafe deserialization, secret handling, resource abuse.
- Performance: representative workload, warmup, variance, baseline, budget.

Every test must be able to fail for the intended defect. Avoid mocks that erase the boundary under test, sleeps for synchronization, order dependence, network time dependence, and assertions that merely repeat implementation.

## Failure protocol

When a gate fails:

1. Preserve the command and relevant output.
2. Classify: product defect, test defect, environment/tooling, flaky/non-deterministic, unrelated pre-existing failure, or configuration gap.
3. Reproduce narrowly.
4. Form one root-cause hypothesis and run the cheapest discriminating experiment.
5. Fix the root cause; rerun the narrow check, then every invalidated broader gate.
6. If pre-existing/unrelated, prove that with baseline or history when feasible and report it; do not hide it.

Never respond by skipping the test, broadening an ignore, deleting an assertion, lowering a threshold, or changing expected output unless the approved contract proves the check was wrong.

## Flakes and skipped checks

- A flaky pass is not a clean pass. Record retries and quarantine only with an owner, issue, bounded scope, and removal criterion.
- “Not run” means not run. Explain environmental, credential, cost, time, or scope blockers.
- “Blocked” means a required prerequisite is unavailable.
- “Not applicable” requires a reason tied to the change.
- Local pass does not replace clean CI; CI pass does not replace relevant local diagnostics.

## Review gate

Independent review occurs after deterministic checks so reviewer time targets a viable candidate. A review passes only when:

- No unresolved P0/P1 or critical/high-confidence security finding remains.
- Lower findings are fixed, explicitly deferred with owner/rationale, or rejected with evidence.
- Review covered consumers and integration paths, not only changed lines.
- The candidate revision matches the reviewed revision or affected review is repeated.

## Quality metrics

Prefer trends and balanced measures:

- Change failure rate, escaped defects, rollback/recovery time.
- Review latency and batch size.
- Flake/skipped-test rate.
- Coverage of critical behavior plus mutation/defect detection where practical.
- Security finding age and recurrence.
- Build reproducibility and dependency freshness.

Do not optimize a single metric without a counter-metric. High coverage with weak assertions and high throughput with instability are failures, not wins.
