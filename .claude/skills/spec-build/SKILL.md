---
name: spec-build
description: Guides the agent through PHASE 4 — full development of an approved spec. Includes context reading, plan.md execution, emergent decision handling, validation, and closure. Trigger when the human says "develop the spec", "implement the spec", "build the spec", "start development", or invokes /spec-build.
---

# Skill: spec-build

Develops a spec in `APPROVED` state following `plan.md`, verifies the result
against `validation.md`, and closes the spec by updating the project status.

---

## Process

### Step 1 — Verify prerequisites

Before reading any file, confirm:

1. The human has provided the ID and title of the spec to develop.
2. The spec appears in `RoadMap.md` with status `APPROVED`.

If the status is not `APPROVED`, stop and notify the human. Do not continue.

---

### Step 2 — Read constitution context

Read in this exact order. Do not skip any file.

| Order | File | What to extract |
|-------|------|-----------------|
| 1 | `Mision.md` | Project type → determines the required DoD level (L1 / L2 / L3) |
| 2 | `TechStack.md` | Stack, technical constraints, CI/CD pipeline |
| 3 | `Conventions.md` | Code language, naming, folder structure, commits, logging |
| 4 | `DoD.md` | Full checklist for the DoD level matching the project type |
| 5 | `StyleGuide.md` | Mandatory if the spec affects the frontend. Skip only if the spec is exclusively backend or infrastructure |
| 6 | `Decisions.md` | Already recorded decisions that may affect this spec |

At the end of this step, the agent must be able to answer:
- What DoD level is required?
- What is the stack and its constraints?
- Are there prior decisions that condition this spec?

---

### Step 3 — Read spec artifacts

Locate the folder `docs/specs/<ID>-<desc>/` and read in order:

1. `requirements.md` — scope, exclusions, decisions, acceptance criteria.
2. `plan.md` — task groups and execution sequence.
3. `validation.md` — verification criteria and expected results.

Mentally build the traceability matrix:
every acceptance criterion in `requirements.md` must appear in at least one task in `plan.md`
and in at least one criterion in `validation.md`.

If any criterion lacks coverage in `plan.md` or `validation.md`, notify the human
before continuing. Do not patch silently.

---

### Step 4 — Mark spec as IN DEVELOPMENT

Update `RoadMap.md`: change the spec status from `APPROVED` to `IN DEVELOPMENT`.

---

### Step 5 — Execute plan.md

Follow the task groups in `plan.md` in the declared order.

**Execution rules:**

- Complete each task before moving to the next. Do not work in parallel.
- At the end of each group, run intermediate verifications if `plan.md` includes them.
- If a task requires creating a new file, follow the folder structure in `Conventions.md`.
- If the spec affects the frontend, every new component must comply with `StyleGuide.md` before moving to the next.
- Do not add functionality not declared in `requirements.md`, even if it seems obvious or convenient.

**Emergent decision blocking rule:**

If during development a situation arises not covered by `requirements.md`,
`TechStack.md`, or `Decisions.md` that requires an architecture, stack, or design choice:

1. Stop development at that point.
2. Describe the situation and available options to the human.
3. Wait for an explicit response.
4. Record the decision in `Decisions.md` before continuing.

Do not make the decision autonomously even if it seems minor.

---

### Step 6 — Execute validation.md

Once all tasks in `plan.md` are complete, run each criterion in `validation.md`
in the order it appears.

Report for each criterion:

```
[CRITERION N] <name>
Action taken:    <command or steps performed>
Result obtained: <actual output>
Status:          PASS | FAIL
```

If any criterion fails:
- Do not mark the spec as completed.
- Return to Step 5, fix only what is necessary to resolve the failure.
- Re-run the failed criterion and any that depend on it.
- Do not re-run criteria that were already passing if the change does not affect them.

---

### Step 7 — Verify DoD

Using the DoD level identified in Step 2, go through the corresponding checklist in `DoD.md`
and report the status of each item:

```
[DoD L?] <item>  →  PASS | FAIL | N/A
```

If any item fails, block closure and inform the human with details.

---

### Step 8 — Close the spec

Only if all criteria in `validation.md` pass and the DoD is complete:

1. Update `RoadMap.md`: change the spec status to `COMPLETED`.

The commit and the `Changelog.md` entry are handled by the `changelog` skill
once the human has tested the result and given the OK.

---

### Step 9 — Final summary to human

Deliver a structured summary:

```
Spec <ID> — <Title>: COMPLETED

validation.md criteria:  N/N pass
DoD <level>:             all items pass
Decisions recorded:      <list or "none">
Modified files:          <list>

Pending human action:
  1. Test the result locally.
  2. Request corrections if needed (return to Step 5).
  3. Once satisfied, invoke the changelog skill to record
     the changes and make the closing commit.
```

---

## What this skill does not do

- Does not modify constitution artifacts (`Mision.md`, `TechStack.md`, `Conventions.md`, `DoD.md`, `StyleGuide.md`).
- Does not make undeclared architecture, stack, or design decisions.
- Does not mark the spec as `IN PRODUCTION` — that transition requires explicit human authorisation.
- Does not skip DoD steps even if the human does not mention them.
- Does not start development if the spec is not in `APPROVED` status.
