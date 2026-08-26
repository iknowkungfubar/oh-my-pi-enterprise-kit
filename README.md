# Oh My Pi Enterprise Engineering Kit

Version: 1.0.0  
Research cutoff: 2026-08-26  
Verified against: oh-my-pi 18.0.6 (`a4dbcda37ad3fc89b8812d08765d93d4e060101d`)

This kit turns an oh-my-pi-enabled repository into a governed engineering workspace for software development, technical research, debugging, migrations, and other long-horizon work. It emphasizes evidence, small changes, explicit state, independent verification, reversible execution, and human control over consequential actions.

It is deliberately not a single giant system prompt. In oh-my-pi, `.omp/SYSTEM.md` replaces important built-in tool and workflow guidance. This kit therefore uses:

1. `.omp/APPEND_SYSTEM.md` for a compact runtime policy that preserves oh-my-pi's native prompt.
2. `AGENTS.md` for repository-wide engineering instructions.
3. `.omp/rules/non-negotiables.md` for short always-apply invariants.
4. `.omp/skills/` for detailed workflows loaded only when relevant.
5. Deterministic scripts and CI for controls that should not depend on model compliance.

## What is included

- A setup prompt that makes the agent inspect and tailor the template to a real repository.
- A professional `AGENTS.md` contract.
- A conservative oh-my-pi project configuration.
- Risk-scaled control graph and graph-of-loops operating model.
- SDLC, QA, Git/GitHub, security, research, knowledge-graph, and approval policies.
- Read-only QA and evidence-research subagents with structured outputs.
- Specification, plan, ADR, threat-model, research-report, issue, and PR templates.
- A deterministic command runner for quick, PR, and release verification profiles.
- JSON Schemas for project verification configuration and the durable knowledge graph.

## Quick start

### 1. Install and pin oh-my-pi

For a reproducible baseline on Linux/macOS with Bun:

```bash
bun install -g @oh-my-pi/pi-coding-agent@18.0.6
omp --version
omp setup
```

Review upstream release notes before upgrading the pin. Do not run remote install scripts without inspecting or independently trusting them.

### 2. Copy the template into a repository

Copy the contents of `template/` into the repository root. Preserve existing files: merge rather than overwrite any existing `AGENTS.md`, `.omp/`, `.github/`, `CONTRIBUTING.md`, or `SECURITY.md` content.

Add the lines in `template/.gitignore.agent-additions` to the repository's `.gitignore`.

### 3. Run oh-my-pi from the repository root

oh-my-pi discovers project settings from the process working directory. Start at the root:

```bash
cd /path/to/repository
omp config list
omp
```

Paste the contents of `SETUP_PROMPT.md` into the first session. The setup agent must inspect the repository and replace every uppercase template marker such as `{{PROJECT_NAME}}`; it must preserve GitHub Actions expressions such as `${{ github.ref }}` and must not invent commands, architecture, or ownership.

### 4. Verify the tailored configuration

```bash
python3 scripts/agent/verify.py --config governance/project.json --profile quick
python3 scripts/agent/verify.py --config governance/project.json --profile pr
```

The verifier fails closed when the requested profile is absent, empty, malformed, or references an unknown gate.

### 5. Configure GitHub enforcement

Follow `docs/engineering/GIT_GITHUB_WORKFLOW.md`. At minimum, protect the default branch, require pull requests and non-stale approval, require the deterministic PR verification job, block force pushes/deletion, and restrict bypass. Copy and tailor `templates/github/ci.yml` only after repository-specific setup steps are known.

## Model and feature routing

Keep concrete model/provider choices in the user's oh-my-pi profile, not the repository. Use `omp setup` or `/model` to assign:

- `default` — primary interactive implementation model.
- `smol` — fast/low-cost read-only scouting.
- `slow` — difficult planning, QA, security, and research.
- `advisor` — optional passive second-model review.

Use `omp if-bench` and representative repository tasks before trusting a role assignment. Model reputation is not a substitute for harness-specific evaluation.

The baseline keeps the always-on advisor and prewalk handoff disabled. Enable the advisor only after assigning and evaluating an appropriate independent model; prewalk is primarily a cost/latency optimization and is not a quality default.

`eval` is prompt-gated because it can execute code outside `bash.patterns`. oh-my-pi headless subagents cannot satisfy prompt policies, so the provided subagents omit `eval` and use bounded documented commands through `bash`. If a selected code-mode-only worker requires `eval`, create a separately sandboxed profile and revise the tool policy deliberately; do not silently relax it for every repo.

Local memory is enabled as heuristic context, while experimental auto-learn is disabled to reduce stale or poisoned instruction promotion. Durable facts belong in code, tests, ADRs, runbooks, and the reviewed knowledge graph.

## Operating principle

The model proposes and executes bounded work. Code, tests, schemas, policies, CI, branch rules, and human approvals determine whether that work is accepted. A claim of completion is never a substitute for evidence.

## Important limits

- No prompt is bulletproof. Enforcement belongs in permissions, sandboxing, branch rules, CI, secret controls, and review ownership.
- Multi-agent fan-out is not automatically better. Use it only for genuinely independent work or independent criticism.
- A repository knowledge graph improves navigation and impact analysis but is not the source of truth. Current code, tests, schemas, configuration, and authoritative external sources win.
- Generated tests are evidence only when they execute and test behavior that matters. Test count and coverage alone are not correctness.
- The included configuration is a safe baseline, not a substitute for organization-specific compliance, legal, privacy, or production controls.

See `MANIFEST.md` for the complete file map and `template/docs/engineering/SOURCES.md` for the primary sources behind the design.
