# ADR 0001: Start with a modular monolith

- **Status:** Accepted
- **Date:** 2026-12-07

## Context

The MVP needs several related capabilities: service registry, SLO evaluation, deployment change records, and reliability risk assessment. Starting with separate deployable services would add operational and development overhead before module boundaries and workload requirements are understood.

## Decision

Implement the first release as a modular monolith with explicit internal module boundaries and API contracts.

## Consequences

Positive:
- Easier local setup and debugging.
- Simpler deployment and testing.
- Business capabilities can still be developed and tested independently.
- Module boundaries can inform future service extraction if justified.

Trade-offs:
- Modules share a deployment lifecycle.
- Care is required to prevent unwanted cross-module coupling.
- Future extraction will require deliberate API and data ownership work.

We will revisit this decision only when measured scaling, availability, team ownership, or deployment requirements justify it.
