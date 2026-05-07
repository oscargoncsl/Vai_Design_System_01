# MetodoVAI

VAI's AI-assisted development methodology. Defines the process, artifacts, and working rules for any software project.

---

## Project types

| Type | Goal | Required DoD level |
|---|---|---|
| Mockup | Validate an idea with minimum effort | L1 |
| PoC | Demonstrate technical or functional feasibility under controlled conditions | L2 |
| MVP | Functional, production-maintainable software | L3 |

The type is declared in `Mision.md` and does not change during the project. A type change is an explicit decision recorded in `Decisions.md`.

---

## Phases

```
PHASE 0  Methodology & stack         (once, reusable across projects)
PHASE 1  Vision & scope              (once per project)
PHASE 2  Sprint 0 — environment      (once per project)
  └─ iteration ───────────────────────────────────────────────────────────┐
PHASE 3  Sprint planning — spec      (once per sprint)                    │
PHASE 4  Sprint — development        (once per sprint)                    │
  └──────────────────────────────────────────────────────────────────────┘
PHASE 5  Go to production            (when the MVP is ready)
```

### PHASE 0 — Methodology & stack
Selection of the technology stack and setup of the constitution documents. Produces the constitution artifacts that apply to all projects using that stack.

### PHASE 1 — Vision & scope
Definition of the system to be built: mission, actors, scope, and first identified specs.

### PHASE 2 — Sprint 0
Setup of the development and staging environment. Initial draft of `Runbook.md`.

### PHASE 3 — Sprint planning
The agent interviews the human and writes `requirements.md`, `plan.md`, and `validation.md` in a single run. The human reviews all three artifacts and gives the OK in chat. The agent marks the spec as `APPROVED` in `RoadMap.md`.

### PHASE 4 — Sprint
1. The agent implements the spec following `plan.md`.
2. The agent runs `validation.md` and reports results.
3. If static validators pass → integration. Otherwise → back to step 1.

### PHASE 5 — Go to production
Follow the procedure in `Runbook.md`.

---

## Artifacts

| Artifact | Purpose | Folder | Agent-editable | Phase |
|---|---|---|---|---|
| `MetodoVAI.md` | This methodology | `/` | N | 0 |
| `TechStack.md` | Reference stack and technical decisions | `/docs/constitution/` | N | 0 |
| `Conventions.md` | Code and repository conventions | `/docs/constitution/` | N | 0 |
| `DoD.md` | Definition of Done by level | `/docs/constitution/` | N | 0 |
| `StyleGuide.md` | Frontend design system | `/docs/constitution/` | N | 0 |
| `requirements.md` | Base template for spec requirements | `/docs/templates/` | N | 0 |
| `plan.md` | Base template for the task plan to develop a spec | `/docs/templates/` | N | 0 |
| `validation.md` | Base template for spec validation criteria | `/docs/templates/` | N | 0 |
| `Mision.md` | What is built, for whom, and with which project type | `/docs/constitution/` | N | 1 |
| `RoadMap.md` | Living inventory of specs and their status | `/docs/` | Y | 1 |
| `Runbook.md` | Operational procedures | `/docs/` | Y | 2 |
| `requirements.md` | Specification of a delivery | `/docs/specs/<ID>-<desc>/` | Y | 3 |
| `plan.md` | Task plan to implement the delivery | `/docs/specs/<ID>-<desc>/` | Y | 3 |
| `validation.md` | Acceptance and verification criteria | `/docs/specs/<ID>-<desc>/` | Y | 3 |
| `Decisions.md` | Decisions that refine or extend the constitution | `/docs/` | Y | 3+ |
| `Changelog.md` | Change log per completed spec | `/` | Y | 4+ |

Artifacts marked `N` are the project constitution: the agent reads them but does not modify them. Any change requires an explicit human decision recorded in `Decisions.md`.

---

## Folder structure

```
/
├── docs/
│   ├── constitution/        ← non-editable artifacts
│   └── specs/
│       └── <ID>-<desc>/     ← requirements.md, plan.md, validation.md
├── backend/
├── frontend/
└── infra/
```

---

## Spec states

`PROPOSED` → `APPROVED` → `IN DEVELOPMENT` → `COMPLETED` → `IN PRODUCTION`

The agent updates the state in `RoadMap.md`. The human is the one who authorizes the transitions `PROPOSED → APPROVED` and `COMPLETED → IN PRODUCTION`.

---

## Coding agent rules

1. Does not write code without a spec in `APPROVED` state.
2. Does not modify constitution artifacts.
3. Does not make undeclared architecture, stack, or design decisions. Registers them as open questions and waits for a human response.
4. Does not advance to the next sprint if the current sprint's DoD is not closed.
