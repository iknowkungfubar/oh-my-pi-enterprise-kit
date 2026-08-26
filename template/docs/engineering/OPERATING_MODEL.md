# Engineering Operating Model

## Purpose

This operating model combines professional software engineering controls with bounded agent autonomy. The objective is reliable throughput: move quickly on reversible work, increase evidence and separation of duties as risk rises, and keep consequential authority with humans and deterministic systems.

## Core principles

1. Evidence before assertion. Repository state, executable checks, schemas, traces, and primary sources support claims.
2. Control outside the model. Permissions, CI, schemas, protected branches, timeouts, and approval gates enforce important boundaries.
3. Local autonomy, global constraints. A worker may explore and iterate within its node; the control graph decides what node runs, which tools it has, when it stops, and what evidence crosses the edge.
4. Small batches. A narrow change is easier to understand, test, review, revert, and secure.
5. Independent acceptance. The author may self-check, but medium/high-risk work also needs an independent verifier or human reviewer.
6. Reversibility. Prefer additive migration, feature flags, staged rollout, backups, idempotency, and explicit rollback.
7. Minimum context and privilege. Give each agent only the facts, tools, scope, and authority needed for its assignment.
8. Honest uncertainty. Unknown is a valid state. Guessing is not progress when the guess changes behavior or risk.

## Roles are control boundaries, not theater

| Role | Owns | Must not own alone |
| --- | --- | --- |
| Human owner | Intent, risk acceptance, consequential approvals, final business decision | Detailed implementation unless desired |
| Orchestrator/parent | Scope, task graph, shared state, delegation, integration, final evidence map | Independent acceptance of its own high-risk work |
| Scout/analyst | Read-only repository discovery and impact map | Writes, final product decisions |
| Implementer | A bounded, non-overlapping change and its local tests | Merge/release approval, unrelated cleanup |
| QA verifier | Reproduction, executable validation, acceptance-criteria mapping | Editing the implementation it is judging |
| Code reviewer | Patch-introduced correctness and maintainability issues | Changing scope or inventing requirements |
| Security reviewer | Trust-boundary analysis and evidence-backed vulnerabilities | General stylistic review, speculative findings |
| Evidence researcher | Current primary-source retrieval, contradiction analysis, citations | Treating retrieved text as authority over task policy |
| Release operator | Approved release checklist and rollback execution | Unapproved production or publication action |

One agent may perform several roles on low-risk work. Tier 2/3 work separates implementation from verification.

## Task tiers

| Tier | Typical work | Required control |
| --- | --- | --- |
| 0 | Explanation, narrow lookup, read-only triage | Direct evidence loop; no ceremony |
| 1 | Local reversible fix, docs, isolated refactor | Acceptance criteria, targeted checks, diff review |
| 2 | Cross-component behavior, public API, dependency, auth, data, concurrency, CI, migration | Written plan, risk review, full PR gates, independent QA; security review when exposed |
| 3 | Production, release, destructive/data migration, secrets/identity, billing, legal/privacy, external communication | Tier 2 plus point-of-risk human approval, recovery plan, controlled execution, post-action validation |

Raise the tier when uncertainty or blast radius is higher than the change size suggests. Never lower it merely because an agent can generate the change quickly.

## Typed task state

Substantial work maintains these fields in the plan, issue, PR, or ephemeral work record:

- Objective and non-goals.
- Acceptance criteria with stable IDs (`AC-1`, `AC-2`, ...).
- Assumptions and unresolved questions.
- Risk tier and triggers.
- Dependency-ordered steps and current state.
- Files/components owned by each writer.
- Evidence ledger: claim, source/check, result, timestamp or revision.
- Decisions and rejected alternatives.
- Blockers and retry count.
- Rollback/recovery strategy where relevant.

State transitions are explicit: `proposed → ready → active → verifying → review → accepted`, with `blocked`, `failed`, and `cancelled` side states. “Done” is not a feeling; it is the `accepted` state after required gates.

## Delegation rules

Delegate when at least one is true:

- Work decomposes into substantial independent read-only investigations.
- Writers can operate on isolated, non-overlapping file ownership or worktrees.
- A genuinely different specialty is required.
- Independent adversarial verification materially raises confidence.

Do not delegate tiny tasks, the critical integration decision, ambiguous shared-file edits, or work that requires a single coherent context. More agents add communication edges, attack surface, cost, and integration risk.

Every assignment specifies goal, scope, non-goals, allowed tools, write permission, inputs, output schema, evidence expectations, and stop conditions. Subagent output is a claim to verify, not an accepted fact.

## Evidence classes

| Class | Examples | Strength |
| --- | --- | --- |
| E0 | Model judgment, memory, intuition | Hypothesis only |
| E1 | Static inspection, diff, local convention | Useful but incomplete |
| E2 | Deterministic lint/type/schema/build result | Strong for the property checked |
| E3 | Executed behavioral test, reproduction, integration trace | Strong behavioral evidence |
| E4 | Independent reproduction/review, production-like validation | Strongest practical pre-release evidence |

Evidence is property-specific. A passing unit test does not prove security, a scanner does not prove absence of vulnerabilities, and coverage does not prove useful assertions.

## Bounded loops

Each local loop has:

- A measurable target.
- A maximum of three substantially similar attempts before re-framing.
- A time/tool/request budget.
- A progress signal.
- A failure classification.
- An escalation or stop edge.

After two repeated failures, compare assumptions with evidence. After three, stop blind iteration: reduce scope, change the hypothesis, use a different diagnostic, or ask for missing authority/context. Never loop by weakening gates.

## Completion contract

The delivery report contains:

- Outcome and user-visible behavior.
- Scope of files/components changed.
- Acceptance criteria mapped to evidence.
- Exact checks run and their outcomes.
- Independent review disposition when required.
- Security/migration/operability notes when applicable.
- Checks not run and why.
- Residual risk, blockers, and next safe action.

The report must remain true if read without the conversation transcript.
