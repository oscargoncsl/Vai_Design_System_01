# TechStack

## 1. Technology stack

### Frontend

| Component | Technology | Rationale |
|---|---|---|
| Framework | | |
| Language | | |
| Styles | | |
| UI components | | |

The design system is governed by `StyleGuide.md`. This document does not redefine style decisions.

### Backend

| Component | Technology | Rationale |
|---|---|---|
| Main API | | |
| Background tasks | | |
| ORM / data access | | |

The backend folder structure is governed by `Conventions.md`.

### Persistence

| Component | Technology | Use |
|---|---|---|
| Main database | | |
| Cache | | |

### Infrastructure

| Component | Technology | Use |
|---|---|---|
| Local environment | | |
| Staging / Production | | |
| Ingress / proxy | | |

---

## 2. Environments

| Environment | Where it runs | Purpose |
|---|---|---|
| Development | Local | Day-to-day work |
| Staging | Server / cloud | Pre-production validation |
| Production | Server / cloud | Only what has passed staging |

**Principles:**
- Environment parity: what runs in development runs in production, with no differences in engine or behaviour.
- The staging → production promotion requires explicit human approval.
- The development → staging promotion is automated by the CI/CD pipeline when all quality criteria are met.

---

## 3. Security

### Applicable standards

| Standard | Scope |
|---|---|
| OWASP Top 10 | Mandatory minimum for any web functionality |
| OWASP ASVS Level 2 | Authentication and authorisation |

### Fixed security decisions

- **Passwords**: slow-hashing algorithm (bcrypt or equivalent), minimum 12 rounds.
- **Session tokens**: signed with a key of at least 256 bits. The key must never be in the repository.
- **Transport**: HTTPS mandatory in all environments, including local development.
- **HTTP security headers**: `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Strict-Transport-Security`.
- **Secret management**: `.env.example` in the repository with the expected variable names. Actual values are never committed. Secret scanning on pre-commit and CI.

---

## 4. Observability

**Principles:**
1. Structure over volume: structured JSON logs instead of plain text.
2. Mandatory correlation: every incoming request carries an identifier that accompanies all its logs.
3. Non-negotiable privacy: logs never contain passwords, full tokens, or critical PII. See `Conventions.md` for the full list.

### Dimensions

| Dimension | What it answers | Implementation |
|---|---|---|
| Logs | What happened? | <!-- Tool and destination --> |
| Metrics | How is the system performing? | <!-- Tool and endpoint --> |
| Distributed traces | Where did it take time? | <!-- Defer if not MVP --> |

### Correlation ID

Every incoming request generates or inherits a unique identifier that is propagated to all logs and downstream calls within the same request.

### Minimum required metrics

| Metric | Type |
|---|---|
| Requests per endpoint and HTTP status code | Counter |
| Latency per endpoint (p50, p95, p99) | Histogram |
| Server errors (5xx) | Counter |

<!-- Add stack-specific metrics (queues, database connections, etc.) -->

---

## 5. Code quality

| Criterion | Threshold | Effect if not met |
|---|---|---|
| Test coverage | ≥ 80% | Blocks promotion to staging |
| Linting and formatting | No errors | Blocks merge |
| Cyclomatic complexity | ≤ 10 per function | Mandatory review required |
| Static typing | No errors | Blocks merge |

### Required test types

<!-- Adapt to the types that apply for the stack -->

| Type | What it covers |
|---|---|
| Unit | Every business rule in the spec |
| Integration | Every endpoint declared in the spec |
| E2E | Critical flows |

---

## 6. Data migrations

> Applies only if the project uses a relational or schema-versioned database. Remove this section if not applicable.

- The migration tool is the only admitted path for modifying the schema.
- Every migration requires human review before being applied to staging, and a verified backup before production.
- Downgrade must be functional. A migration without a valid downgrade requires a decision recorded in `Decisions.md`.
- Destructive migrations (DROP of a column or table with data) follow an incremental process: new structure → dual-write → backfill → cutover → removal. Each phase is an independent migration.
- Seed data: synthetic data only. Never real customer data.

---

## 7. CI/CD pipeline

```
Commit / PR
    │
    ▼
Automated checks
    - Linting and formatting
    - Tests (unit, integration, E2E)
    - Coverage ≥ 80%
    - Secret scanning
    - Security (OWASP)
    │ All green
    ▼
Staging
    │ Human approval + DoD verified
    ▼
Production
```

The staging → production promotion cannot be automated.

<!-- Define the CI/CD tool and stack-specific configuration -->
