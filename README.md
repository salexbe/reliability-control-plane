# Reliability Control Plane

**Engineering intelligence for reliable software delivery.**

Reliability Control Plane is an open-source, API-first platform concept that helps engineering teams make evidence-based reliability decisions across services, telemetry, and software delivery.

It aims to bring service ownership, SLOs, error budgets, deployment change context, and explainable reliability risk into one coherent control plane.

> **Project status:** Early design and foundation. Features described in the roadmap are planned, not yet implemented.

## Why this project?

Engineering organisations often have monitoring, deployment pipelines, incident systems, and service metadata spread across separate tools. Teams can struggle to answer practical questions:

- Which services are at risk of breaching their SLOs?
- How much error budget remains, and how quickly is it being consumed?
- What changed before reliability degraded?
- Should a proposed deployment receive additional review?
- Which reliability improvements should be prioritised?

Reliability Control Plane is intended to connect this context and present transparent, actionable engineering intelligence.

## Initial scope

The first milestone focuses on five capabilities:

1. **Service Registry** — services, ownership, environment, and dependencies.
2. **SLO Engine** — availability and latency objectives, SLIs, and error-budget calculations.
3. **Change Intelligence** — deployment events and service change history.
4. **Explainable Risk Engine** — deterministic, inspectable deployment risk assessments.
5. **Reliability API and Dashboard** — service scorecards, risk context, and recommended actions.

The initial implementation will be local-first and API-first. Deployment assessments are advisory; the MVP will not automatically block or roll back production deployments.

## Design principles

- **Reliability first:** operational outcomes matter more than dashboard volume.
- **Explainable decisions:** every risk result should show the rules and evidence behind it.
- **Open integrations:** use established telemetry and delivery standards.
- **API-first:** keep core capabilities consumable by dashboards and external tools.
- **Secure by default:** never commit credentials, tokens, customer data, or corporate information.
- **Incremental delivery:** build and test one capability at a time.

## Initial technology direction

| Area | Planned technology |
|---|---|
| API | Python, FastAPI |
| Data store | PostgreSQL |
| Local environment | Docker Compose |
| Metrics | Prometheus |
| Instrumentation | OpenTelemetry |
| Visualisation | Grafana initially |
| CI | GitHub Actions |
| Later deployment | Kubernetes and Terraform |

These are initial design choices and may be refined as implementation requirements become clear.

## Roadmap

- [ ] M0 — Product requirements and architecture
- [ ] M1 — Repository, development environment, and engineering standards
- [ ] M2 — Service registry and persistence
- [ ] M3 — SLO and error-budget engine
- [ ] M4 — Prometheus and OpenTelemetry integration
- [ ] M5 — Deployment change intelligence
- [ ] M6 — Explainable reliability risk engine
- [ ] M7 — API and dashboard
- [ ] M8 — Testing, security, and documentation
- [ ] M9 — Optional cloud/Kubernetes deployment

## Repository structure

The repository will grow incrementally. Planned documentation and code areas:

- `docs/` — product, architecture, and design decisions
- `src/` — application source code
- `tests/` — automated tests
- `examples/` — sample configurations and demo scenarios
- `diagrams/` — architecture and workflow diagrams

## Getting involved

Read [CONTRIBUTING.md](CONTRIBUTING.md) for the project workflow and contribution expectations. Read the [product requirements](docs/product-requirements.md) and [architecture](docs/architecture.md) for the initial design.

## Security

Please do not commit secrets, access tokens, personal data, production telemetry, or proprietary corporate material. See [SECURITY.md](SECURITY.md) for reporting guidance.

## License

This project is intended to be released under the Apache License 2.0. The license file will be added as part of the repository foundation.
