# Conventions

## Guiding principle

If an automated tool enforces it, it is not documented here. If it already lives in another document, it is referenced, not duplicated. This document contains only consistency rules that no linter enforces and that are not covered by `TechStack.md` or `StyleGuide.md`.

---

## 1. Language

| Context | Language |
|---|---|
| Code identifiers | English |
| Code comments | English |
| Project documentation (`*.md`) | English |
| Log messages | English |
| Error messages visible to the user | English |
| UI text | English |
| Commit messages | English |
| Branch names | English |
| Tests | English |

**Rule:** once the project documentation is written in English, everything follows English. Adjust this table per project if a different split is required.

---

## 2. File naming

<!-- Define naming conventions according to the project stack. -->

| File type | Convention | Example |
|---|---|---|
| Specs (folder) | `<ID>-<short-description>` | `001-authentication` |
| `requirements.md`, `plan.md`, `validation.md` | Fixed name | — |

---

## 3. Code identifier naming

<!-- Define naming conventions for variables, functions, classes, etc. according to the stack. -->

---

## 4. Code folder structure

<!-- Define the folder structure for the backend, frontend, or other modules according to the stack. See MetodoVAI.md for the docs structure. -->

---

## 5. Commits

### Format

`<type>(<scope>): <description>`

### Types

| Type | When |
|---|---|
| `feat` | New user-visible functionality |
| `fix` | Bug fix |
| `refactor` | Code change without altering behaviour |
| `test` | Adding or modifying tests |
| `docs` | Documentation changes |
| `chore` | Build, configuration, or dependency changes |

### Rules

- Present imperative: *"add endpoint"*, not *"added endpoint"*.
- No trailing period.
- ≤ 72 characters in the subject line.
- Optional body, separated by a blank line, for additional context.
- If the commit implements a spec, cite it in the body.

---

## 6. Branches

| Branch | Purpose |
|---|---|
| `main` | Reflects production. Receives merges from `staging` only. |
| `staging` | Pre-production validation. |
| `feature/<name>` | New functionality |
| `fix/<name>` | Bug fixes |
| `chore/<name>` | Operational tasks |

**No GitFlow.** The flow is: working branch → PR → `staging` → (human approval) → `main`.

Branch names: English, kebab-case, ≤ 40 characters.

---

## 7. Project identifiers

| Prefix | Meaning | Defined in |
|---|---|---|
| `D-NNN` | Technical or business decision | `Decisions.md` |
| `NNN` | Spec | `RoadMap.md` |

Identifiers are immutable once assigned. Gaps are acceptable; obsolete IDs are never reused.

---

## 8. Tests

<!-- Define test naming and location conventions according to the stack. -->

The minimum required coverage is defined in `DoD.md`.

---

## 9. Code comments

Comments explain **why**, not **what**. If you need to comment on what a function does, rename it.

When a comment justifies a business rule or a decision, reference its ID:

```
// D-001: passwords never logged, even hashed
// CA-03: session expires after 30 min of inactivity
```

---

## 10. Logging

- Format: structured JSON, one line per entry.
- Required fields: `timestamp` (ISO 8601 UTC), `level`, `message`, `correlation_id`.
- **Forbidden in logs:** passwords, full tokens, critical PII (card number, official ID, full address).

Levels:

| Level | When |
|---|---|
| `DEBUG` | Development detail. Disabled in production. |
| `INFO` | Normal business events |
| `WARNING` | Unusual but recoverable situation |
| `ERROR` | Operation failure; the system keeps running |
| `CRITICAL` | Failure that affects the service |

---

## 11. User-facing messages

- User-visible errors (4xx): literal defined in the spec, direct tone.
- Server errors (5xx): the client receives `"Internal server error."`; details go to the log only.
- UI text: direct. *"Email required"*, not *"Please enter your email address"*.

---

## 12. Where to look when a rule is missing

1. Does an automated tool enforce it? → No need to document it.
2. Is it in `TechStack.md`? → Lives there.
3. Is it in `StyleGuide.md`? → Lives there.
4. If it is not anywhere and it solves a real problem → add it here and record the decision in `Decisions.md`.
