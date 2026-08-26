# Git and GitHub Workflow

## Branching

Use trunk-based development with short-lived branches from the current protected default branch. Prefer one coherent outcome per branch/PR. Large features use incremental vertical slices, feature flags, or compatibility stages rather than long-lived integration branches.

Suggested names: `feat/<issue>-<slug>`, `fix/<issue>-<slug>`, `docs/<slug>`, `chore/<slug>`.

Before editing:

- Confirm repository root, current branch, status, and remotes.
- Identify user changes, ignored/generated/vendor paths, nested repositories, and worktrees.
- Synchronize only when authorized and safe; do not discard local work.

## Commits

Each commit should be independently understandable and buildable where practical:

- One purpose; no unrelated formatting or cleanup.
- Tests and docs travel with behavior.
- Generated/lockfile diffs are intentional and reviewed.
- Message states the outcome/why, not a transcript.
- Never include secrets, credentials, personal data, debug dumps, or agent scratch artifacts.

Before an authorized commit, inspect the staged diff and staged filenames. The working tree may contain files the user did not authorize you to stage.

Commit, amend, rebase, tag, push, force-push, PR creation, review comments, merge, and release are external/history-changing actions. Perform only those explicitly authorized. Never force-push a shared/protected branch.

## Pull requests

A PR includes:

- Problem, outcome, scope, and non-goals.
- Linked work item/spec/ADR where applicable.
- Acceptance-criteria evidence map.
- Risk tier, security/privacy/data/operability impact.
- Compatibility, migration, and rollback notes.
- Exact verification results and not-run checks.
- Review focus areas.

Keep PRs small enough to review promptly. If a PR mixes independent purposes, split it. Use draft PRs for early CI/design feedback; draft does not lower quality requirements.

## Review

- Require a human reviewer for protected-branch changes unless the organization explicitly permits a narrow exception.
- Require code-owner/security/data/platform review for owned sensitive paths.
- Dismiss stale approvals after material changes.
- Resolve conversations with code/evidence or an explicit disposition.
- Review the final revision, not only an earlier diff.
- AI review is additive. It does not replace accountable human approval where policy requires it.

## Recommended GitHub ruleset

Configure the default branch or organization ruleset to:

- Require pull requests; block direct pushes.
- Require at least one non-author approval; more only where risk/ownership justifies it.
- Require Code Owner review for sensitive areas.
- Dismiss stale approvals or require approval of the most recent push.
- Require conversation resolution.
- Require branches to be current or use a merge queue when CI semantics require it.
- Require uniquely named status checks for PR verification, security, and policy.
- Block force pushes and branch deletion.
- Restrict bypass to a small, audited emergency group.
- Require signed commits/tags only if the organization has a workable identity/key lifecycle.
- Require code scanning/dependency/license/quality thresholds when the relevant GitHub plan and project tooling support them.

Rulesets are external controls; repository files cannot prove they are enabled. Record the configured settings in an administrative checklist and periodically audit them.

## GitHub Actions security

- Use least `GITHUB_TOKEN` permissions; default to `contents: read`.
- Pin third-party actions to reviewed full commit SHAs and document the corresponding release tag.
- Treat PR code and metadata as untrusted. Avoid privileged `pull_request_target` execution of untrusted checkout.
- Do not expose secrets to forked/untrusted code.
- Protect environments with reviewers for production.
- Use OIDC short-lived cloud credentials rather than long-lived secrets where possible.
- Separate build from deploy; deploy an immutable, verified artifact.
- Enforce lockfiles and review dependency changes.
- Generate and verify provenance/SBOM/signatures according to release risk.

## Merge and release

Use the repository's chosen merge strategy consistently. Squash is suitable when PR commits are exploratory; rebase/merge preserves intentionally structured commits. The accepted history must map to the reviewed, green candidate.

Tags/releases are created from a protected, verified revision. Version, changelog, artifacts, provenance, signatures, release notes, and rollback instructions must agree. Publishing or deployment requires a fresh explicit approval for the exact candidate and target.

## Emergency changes

Break-glass is narrow, logged, time-bounded, and reviewed after the fact. It does not mean “skip tests.” Run the fastest risk-relevant verification before action, define rollback, monitor postconditions, and create follow-up work for any deferred control.
