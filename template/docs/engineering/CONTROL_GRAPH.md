# Control Graph and Graph of Loops

## Why a graph

A single agent loop is effective for bounded work but becomes difficult to audit on long-horizon tasks. This repository uses an explicit control graph: deterministic routing between bounded nodes, with small adaptive loops inside nodes. The graph controls authority, evidence, retries, parallelism, and stopping. Prompts implement node behavior; they do not define the whole system.

“Graph of loops” is used here as an engineering pattern, not as a claim that a new industry standard exists. Its value comes from familiar controls: state machines, feedback control, separation of duties, typed interfaces, test gates, observability, and human approval.

## Primary graph

```mermaid
flowchart TD
    I["Intake"] --> R{"Risk and clarity"}
    R -->|unclear or consequential| H["Human clarification"]
    H --> I
    R -->|ready| D["Discover and specify"]
    D --> P{"Plan gate"}
    P -->|insufficient evidence| D
    P -->|approved locally| B["Implement small batch"]
    B --> V["Deterministic verification"]
    V -->|failure| T["Triage root cause"]
    T -->|bounded retry| B
    T -->|wrong assumptions or blocked| D
    V -->|pass| C["Independent critique"]
    C -->|substantiated finding| B
    C -->|pass| A{"Acceptance gate"}
    A -->|Tier 0-2 satisfied| O["Deliver evidence"]
    A -->|Tier 3 action| G["Point-of-risk human approval"]
    G -->|approved| X["Controlled action and recovery check"]
    G -->|rejected| O
    X --> O
```

## Node contracts

| Node | Required input | Output | Exit condition |
| --- | --- | --- | --- |
| Intake | User objective | Objective, non-goals, ACs, constraints, tier | Material ambiguity resolved or explicitly recorded |
| Discover/specify | Framed task | Impact map, source evidence, proposed contract | Relevant boundaries and current behavior understood |
| Plan gate | Spec and risks | Dependency plan, owners, checks, rollback | Every outcome has a verifier; no unsafe unresolved dependency |
| Implement | One bounded step | Minimal patch plus local test/update | Step acceptance criteria implemented; no unrelated diff |
| Verify | Patch and gate profile | Machine results and evidence map | Required checks pass or failure is classified |
| Triage | Failure evidence | Root-cause hypothesis and next experiment | New information expected; retry budget available |
| Independent critique | Passing candidate | Findings with severity/confidence/evidence | Findings resolved, rejected with evidence, or accepted by owner |
| Acceptance | Complete evidence packet | Accept, block, or require human gate | Definition of done evaluated explicitly |
| Controlled action | Exact approved action | Action result and recovery validation | Postconditions verified; rollback available or executed |
| Deliver | Accepted or blocked state | Self-contained handoff | Facts, limits, and next action are clear |

## Nested loops

| Loop | Local cycle | Primary signal | Counter-signal | Stop/escalation |
| --- | --- | --- | --- | --- |
| Discovery | question → search → inspect → update map | Unknowns resolved | Context growth without decision value | Reframe after two low-yield searches |
| Specification | AC → example → counterexample → refine | Ambiguity reduced | Scope creep | Human clarification for product choice |
| Build | hypothesis → minimal patch → fast check | Relevant check improvement | Diff size/complexity growth | Split or redesign after repeated failure |
| Test | reproduce → execute → diagnose → retest | Behavioral evidence | Flaky/non-deterministic results | Isolate flake; do not normalize it away |
| Review | critique → evidence → fix/disposition → re-review | Findings closed | Review churn without new evidence | Owner decision or scope reduction |
| Security | threat → control → abuse test → residual risk | Attack path blocked | Added privilege/attack surface | Security owner approval for accepted risk |
| Research | question → retrieve → appraise → triangulate → synthesize | Claim support and uncertainty | Citation count without relevance | Stop at saturation or material evidence gap |
| Release | candidate → preflight → approve → act → observe | Postconditions healthy | Error budget/rollback trigger | Roll back or halt immediately |

Each signal is paired with a counter-signal to reduce Goodhart-style optimization. Examples: speed with stability, coverage with mutation/behavior quality, ticket closure with recurrence, test pass rate with skipped/flaky counts, and agent throughput with review burden.

## Deterministic routing rules

1. Read-only/simple work uses one loop unless it encounters a risk trigger.
2. Tier 1 enters implementation after local planning; independent critique is optional unless behavior is user-facing or hard to test.
3. Tier 2 always traverses deterministic verification and independent critique. Add security critique when a trust boundary changes.
4. Tier 3 cannot enter the controlled-action node without fresh approval that names target, action, scope, and important values.
5. Parallel branches are allowed only when their outputs are independent or their write ownership is isolated. Join only after all required branches produce schema-valid outputs.
6. A failed join does not discard successful evidence. Record partial state and re-run only the failed/invalid branch.
7. The generator is never the only grader. Deterministic gates run before model review so reviewers analyze a viable candidate.
8. No node may silently broaden scope, privileges, network access, or external side effects.

## Control state invariants

- Exactly one parent owns the authoritative plan.
- Exactly one implementation step is active per shared working tree.
- Multiple read-only nodes may run concurrently.
- Multiple writer nodes require isolated worktrees or disjoint declared ownership.
- Acceptance criteria have stable identifiers and cannot be silently edited after implementation starts.
- Evidence records the code revision or working-tree state it evaluated.
- A later edit invalidates affected earlier evidence.
- Blocked, skipped, flaky, and not-run are distinct from passed.
- Retry counts and tool failures remain visible.
- Human approval is scoped and expires when target, values, revision, or risk materially changes.

## Recovery

On interruption, reconstruct from Git state, the plan/todo, command reports, PR/issue state, and durable decisions. Do not trust a prose summary alone. Re-run fast validation after resumption because the working tree or environment may have changed.
