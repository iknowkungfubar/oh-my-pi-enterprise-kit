# Repository Knowledge Graph

## Purpose

The durable knowledge graph records high-value relationships that are expensive to rediscover: which component owns a capability, which interface connects components, which decision constrains an implementation, which test verifies an invariant, and which risk is mitigated by which control.

It is not a symbol index, vector database, replacement for code search, or authority over current code. A small accurate graph is better than an exhaustive stale graph.

Canonical artifact: `docs/knowledge/graph.json`  
Schema: `governance/knowledge-graph.schema.json`

## Node types

| Type | Meaning | Examples |
| --- | --- | --- |
| `requirement` | Durable product/engineering obligation | Offline operation, response SLO |
| `component` | Deployable/module/domain boundary | API, worker, CLI, database adapter |
| `interface` | Contract crossing a boundary | REST endpoint, event, schema, public function |
| `invariant` | Property that must remain true | Idempotency, tenant isolation |
| `decision` | Accepted architectural constraint | ADR reference |
| `risk` | Credible failure or threat | Replay, data loss, prompt injection |
| `control` | Preventive/detective/recovery mechanism | Authorization check, backup, CI gate |
| `test` | Executable evidence for a property | Contract suite, migration test |
| `runbook` | Operational procedure | Rollback, incident response |
| `external` | Important external dependency/standard | Protocol, service, library |

## Edge types

Use a directed, semantically precise edge:

- `owns`, `depends_on`, `calls`, `publishes`, `consumes`.
- `implements`, `constrained_by`, `supersedes`.
- `verifies`, `mitigates`, `monitors`, `recovers`.
- `exposes`, `stores`, `authenticates`, `authorizes`.
- `documented_by`, `operated_by`.

Avoid vague edges such as `related_to` unless no meaningful relation can be established.

## Evidence and freshness

Every node and edge has:

- Stable ID with a type prefix, for example `component:api` or `invariant:idempotent-create`.
- Human-readable name/description.
- At least one evidence path or authoritative URL.
- Status: `active`, `deprecated`, or `proposed`.
- Last verified repository revision/date when known.
- Optional confidence for inferred relationships.

Facts copied from memory or old documentation must be reverified. When graph and code conflict, code/schema/config/test behavior wins and the graph is corrected in the same change.

## Update triggers

Update the graph when a change:

- Adds/removes/renames a component or durable interface.
- Changes dependency direction, ownership, data flow, or trust boundary.
- Creates/supersedes an ADR.
- Adds/removes a critical invariant, risk, control, or verification suite.
- Changes a migration, recovery, or operational responsibility.

Do not update it for routine internal symbols, file moves without architectural impact, transient incidents, or speculative future design.

## Agent use

1. Use the graph to seed an impact-analysis query.
2. Verify traversed nodes/edges against current repository evidence.
3. Expand through code search, LSP, tests, and Git history.
4. Record newly proven durable relationships after the change.
5. Never feed the entire graph into every task; retrieve the subgraph relevant to the objective.

Useful traversals:

- Requirement → implemented component/interface → verifying test.
- Changed interface → producers/consumers → compatibility tests.
- Risk → mitigating controls → monitoring/recovery runbook.
- Decision → constrained components → superseding ADR.
- Component → external dependencies → supply-chain/security gates.

## Review

Graph changes are reviewed like code. Reject unsupported edges, duplicate IDs, stale evidence, accidental secrets, excessive granularity, and claims that merely restate filenames. Validate JSON against the schema in CI.
