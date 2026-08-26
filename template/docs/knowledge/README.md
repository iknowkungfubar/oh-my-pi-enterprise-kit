# Repository Knowledge Graph

`graph.json` is the small, durable, evidence-backed graph described in `../engineering/KNOWLEDGE_GRAPH.md`. Validate it against `../../governance/knowledge-graph.schema.json`.

During bootstrap, copy `graph.template.json` to `graph.json`, replace placeholders, and add only proven high-value nodes/edges. Remove the template from the active repository after tailoring if project policy does not keep templates.

The graph is a navigation/impact-analysis aid. Current code, schemas, configuration, tests, and authoritative sources remain the source of truth.
