# Definition of Done

The required level for each project is declared in `Mision.md`.

---

## Levels

### L1 — Mockup

- [ ] The functionality described in `requirements.md` runs locally.
- [ ] No unhandled errors occur in the main flow.
- [ ] Code is committed to the repository.
- [ ] `RoadMap.md` marks the spec as `COMPLETED`.

---

### L2 — PoC

Everything in L1, plus:

- [ ] Main flows have smoke tests that pass.
- [ ] The CI pipeline runs tests automatically.
- [ ] No secret is hardcoded in the code or the repository.
- [ ] Relevant technical decisions are recorded in `Decisions.md`.

---

### L3 — MVP

Everything in L2, plus:

- [ ] Test coverage ≥ 80% on new or modified code.
- [ ] Stack linters and static validators pass with no errors.
- [ ] Basic security controls pass with no high-severity findings.
- [ ] `Changelog.md` has an entry for this spec.
- [ ] The responsible human signs off: *"DoD verified — [name] [date]"*.

---

## What does not count as Done

| Phrase | Why it does not qualify |
|---|---|
| *"Works on my machine."* | Only CI counts. |
| *"Coverage is close to 80%."* | The threshold is a hard limit. |
| *"The linter fails but it's just a minor warning."* | No exceptions. |
| *"The flaky tests — I disabled them."* | Disabled tests do not exist. |
| *"I'll update the CHANGELOG later."* | Later is not Done. |
