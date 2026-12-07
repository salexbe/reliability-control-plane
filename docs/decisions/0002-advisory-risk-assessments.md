# ADR 0002: Keep deployment risk assessments advisory in the MVP

- **Status:** Accepted
- **Date:** 2026-12-07

## Context

The risk engine will initially combine service criticality, SLO state, error-budget context, data freshness, and deployment history. Early policies and data quality need validation before any automated control is trusted.

## Decision

The MVP will produce explainable deployment risk assessments and recommendations, but will not automatically block, approve, deploy, or roll back production changes.

## Consequences

- Engineers retain control over deployment decisions.
- The system can be validated against synthetic and later carefully approved real-world scenarios.
- Each result must include evidence, contributing factors, and policy/rule version.
- Any future enforcement capability requires a separate design, explicit opt-in, safeguards, and auditability.
