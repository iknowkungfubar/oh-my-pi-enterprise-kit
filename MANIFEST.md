# Manifest

## Root

- `README.md` — installation, layering rationale, and quick start.
- `SETUP_PROMPT.md` — one-time prompt that tailors the template to a repository.
- `template/` — files copied into the target repository.

## Core repository governance

- `template/AGENTS.md` — canonical repository contract.
- `template/.omp/APPEND_SYSTEM.md` — compact extension of the native oh-my-pi prompt.
- `template/.omp/config.yml` — conservative project settings.
- `template/.omp/rules/non-negotiables.md` — always-apply hard invariants.
- `template/CONTRIBUTING.md` — human and agent contribution workflow.
- `template/SECURITY.md` — vulnerability reporting and secure-change policy.

## Skills and agents

- `template/.omp/skills/enterprise-sdlc/SKILL.md` — risk-scaled delivery workflow.
- `template/.omp/skills/deep-research/SKILL.md` — evidence-led technical research workflow.
- `template/.omp/agents/qa-verifier.md` — independent read-only execution verifier.
- `template/.omp/agents/evidence-researcher.md` — read-only source researcher with structured output.

## Engineering handbook

- `OPERATING_MODEL.md` — roles, authority, evidence, state, and complexity tiers.
- `CONTROL_GRAPH.md` — explicit state graph and nested feedback loops.
- `SDLC.md` — end-to-end professional delivery process.
- `QUALITY_GATES.md` — deterministic completion and release gates.
- `RESEARCH_PROTOCOL.md` — source, citation, contradiction, and synthesis rules.
- `KNOWLEDGE_GRAPH.md` — durable repository knowledge model.
- `GIT_GITHUB_WORKFLOW.md` — small-batch Git and protected GitHub flow.
- `SECURITY_ENGINEERING.md` — threat-driven secure development and agent controls.
- `HUMAN_APPROVALS.md` — point-of-risk approval matrix.
- `SOURCES.md` — authoritative and primary-source design basis.

## Templates and automation

- `template/docs/templates/` — specification, plan, threat-model, and research-report templates.
- `template/docs/adr/0000-template.md` — architecture decision record.
- `template/.github/` — PR and issue templates.
- `template/governance/*.schema.json` — machine-readable contracts.
- `template/governance/project.template.json` — verifier configuration template.
- `template/docs/knowledge/graph.template.json` — durable knowledge graph template.
- `template/scripts/agent/verify.py` — deterministic verification runner.
- `template/scripts/agent/validate_knowledge_graph.py` — no-dependency graph validator.
- `template/templates/github/ci.yml` — CI example that must be tailored before activation.
- `template/.gitignore.agent-additions` — ephemeral agent-state ignore rules.
- `tests/test_kit.py` — fail-closed and referential-integrity tests for the kit's validators.
