# Continuous Engineering Improvement System

## Objective
Improve correctness, security, reliability, maintainability, and agent effectiveness through evidence-based cycles. Optimize outcomes, not edit volume.

## Operating Cycle
1. Observe relevant code, tests, CI, GitHub issues/PRs, Linear, Sentry, dependency/security reports, and research where available.
2. Verify findings; label unverified claims as hypotheses.
3. Capture candidates in IMPROVEMENT_BACKLOG.md with evidence and impact.
4. Prioritize by user impact, security risk, likelihood, recurrence, confidence, and effort.
5. Select a bounded improvement within current authority.
6. Implement the smallest coherent change and add regression coverage where appropriate.
7. Validate using QUALITY_GATES.md; unavailable checks remain unverified.
8. Record reusable lessons in AGENT_RETROSPECTIVES.md.
9. Append adopted improvements to IMPROVEMENT_HISTORY.md.

## Review Triggers
At task start inspect relevant backlog items and discover integrations. During work capture recurring/high-impact problems. At completion review reusable lessons. Periodic reviews occur only when requested or an actual scheduled process is configured; do not claim background automation exists unless configured.

## Evidence Sources
Use source, deterministic tests, CI, issues/PRs, Linear, Sentry, security findings, official docs, and community research as relevant. Follow service skills and protect sensitive data.

## Prioritization
Prioritize critical security/data-loss risks, correctness, user-visible reliability, repeated defects, maintainability, and workflow friction. Consider confidence and cost. No arbitrary quotas.

## Autonomy Boundaries
The agent may investigate, propose, and implement low-risk reversible improvements within authorized scope. Explicit approval is required for material product/architecture changes, security-policy changes, risky dependency changes, destructive operations, permission changes, production configuration, pushes, merges, releases, and external publication.

Never silently weaken AGENTS.md, security standards, quality gates, approval boundaries, or privacy requirements. Changes to safeguards require explicit approval.

## Completion Criteria
An improvement is complete only when behavior is implemented, relevant validation is observed, documentation synchronized, and remaining risks stated.
