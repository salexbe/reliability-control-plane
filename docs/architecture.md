# Architecture — Reliability Control Plane

- **Status:** Initial logical architecture
- **Style:** Modular monolith, API-first
- **Deployment target for MVP:** Local development

## 1. Architecture goals

The architecture should be small enough for a focused MVP, while keeping boundaries clear so additional integrations and modules can be added later.

Start with a modular monolith rather than distributed microservices. Separate modules in code and contracts first; introduce independently deployed services only when scale or operational needs justify them.

## 2. Logical flow

```mermaid
flowchart LR
    subgraph Sources["External sources"]
      Prom["Prometheus"]
      OTel["OpenTelemetry"]
      CI["GitHub Actions / CI"]
      K8s["Kubernetes"]
    end

    subgraph Ingestion["Integration layer"]
      Connectors["API connectors and adapters"]
      Normalize["Validation and normalization"]
    end

    subgraph Core["Reliability Control Plane"]
      Registry["Service Registry"]
      SLO["SLO and Error Budget Engine"]
      Changes["Change Intelligence"]
      Risk["Explainable Risk Engine"]
    end

    DB[("PostgreSQL")]
    API["FastAPI"]
    UI["Initial dashboard / Grafana"]

    Prom --> Connectors
    OTel --> Connectors
    CI --> Connectors
    K8s --> Connectors
    Connectors --> Normalize
    Normalize --> SLO
    Normalize --> Changes
    Registry --> SLO
    Registry --> Changes
    Registry --> Risk
    SLO --> Risk
    Changes --> Risk
    Core --> DB
    API --> Core
    API --> UI
```

The diagram is conceptual. It does not imply that every connector or component exists in the current codebase.

## 3. Proposed module boundaries

### Service Registry
Owns service identity, ownership, environment, criticality, and declared dependencies.

### Telemetry adapters
Translate source-specific telemetry into validated internal inputs. The first implementation should avoid building a general-purpose telemetry ingestion platform.

### SLO engine
Owns SLI aggregation, SLO evaluation, measurement windows, and error-budget calculations. It should be deterministic and independently testable.

### Change intelligence
Owns deployment/change event ingestion, normalization, and service/time-based retrieval.

### Risk engine
Consumes versioned policy and evidence from the registry, SLO engine, and change intelligence. Produces explainable assessments. It should not directly execute production actions.

### API layer
Exposes versioned HTTP contracts, validation, and consistent error responses. Business logic remains in modules rather than route handlers.

### Persistence
PostgreSQL is the initial persistence choice. Modules should own their data access boundaries and avoid coupling business logic to database implementation details.

## 4. Data and trust boundaries

- External telemetry and CI events are untrusted inputs and must be validated.
- Source timestamps should be normalized to UTC while retaining source context.
- Missing, stale, or partial data must be represented explicitly.
- Synthetic/demo data must be distinguishable from observed production data.
- Credentials should be supplied through local environment configuration or secret stores; never committed.
- The application should use least-privilege integration credentials.

## 5. Initial API resources

Proposed resource families (not implemented yet):
- `/api/v1/services`
- `/api/v1/slos`
- `/api/v1/deployments`
- `/api/v1/reliability/assessments`

Exact schemas and endpoint methods will be defined before implementation.

## 6. Initial technology choices

- Python and FastAPI for the API and core modules.
- PostgreSQL for persistence.
- Docker Compose for a repeatable local environment.
- Prometheus and OpenTelemetry for metrics and instrumentation integration.
- Grafana for initial operational visualisation.
- GitHub Actions for CI.

Add each dependency only when the relevant milestone needs it.

## 7. Quality attributes

- **Explainability:** store assessment evidence, rule identifiers, and policy version.
- **Testability:** keep SLO and risk calculations pure where possible.
- **Extensibility:** define adapter interfaces around external systems.
- **Resilience:** surface timeouts, unavailable sources, and stale data.
- **Security:** protect credentials and validate data at all boundaries.

## 8. Architecture decisions to record

Material changes should be captured in `docs/decisions/` using short Architecture Decision Records (ADRs). Initial decisions include modular monolith, API-first, local-first development, deterministic risk scoring, and advisory-only deployment assessments.
