---
name: spec-requirements
description: Interviews the human and writes requirements.md, plan.md, and validation.md for a new spec under docs/specs/<ID>-<desc>/. Trigger when the human wants to define a new delivery: "I want to build X", "write the spec for X", "new spec", "prepare the requirements for X".
---

# Skill: spec-requirements

Gather the necessary information and write the three sprint artifacts under
`docs/specs/<ID>-<desc>/`: `requirements.md`, `plan.md`, and `validation.md`.

---

## Process

### Step 1 — Read context

Read in order: `Mision.md`, `RoadMap.md`, `TechStack.md`.

Note:
- Project type (Mockup / PoC / MVP).
- The next available ID for the new spec.
- Existing specs that may have a dependency or overlap.

### Step 2 — Create working branch

```bash
git checkout -b feature/<kebab-desc>
```

`<kebab-desc>`: English, kebab-case, ≤ 40 characters, derived from the spec title.
Do not create the spec folder yet.

### Step 3 — Interview the human

**Do not write any file until all questions have been answered.**

Group all questions not resolved by `Mision.md` or the conversation into **a single message**.
Do not make more than one round of questions.

| Block | Focus |
|-------|-------|
| **Scope** | What is being built? What specific problem does it solve? |
| **Exclusions** | What is explicitly out of scope for this delivery? |
| **Decisions** | Are there any technical or business decisions the agent must respect? |
| **Criteria** | How will we know it is done? List concrete, verifiable criteria. |
| **Context** | Are there relevant dependencies, constraints, or related systems? |

### Step 4 — Assess size

Before writing, estimate whether the scope is manageable in a single delivery.

If any of the following conditions are met, propose splitting the spec before continuing:
- More than 10 acceptance criteria.
- More than 5 distinct flows or capabilities.

**Do not write until the human has decided.**

### Step 5 — Create directory and write the three artifacts

Create the folder `docs/specs/<ID>-<desc>/` and write the three files in order.
Do not move to the next file if the previous one contains errors or incomplete sections.

#### `requirements.md`

Use the project template. Do not add sections. Do not invent decisions or criteria
the human has not declared. If information is missing to complete a section,
mark it as `<!-- PENDING -->`.

Reference `TechStack.md` and `StyleGuide.md` in the Decisions section when the spec
affects the stack or frontend, instead of transcribing their contents.

#### `plan.md`

Derive tasks directly from the acceptance criteria in `requirements.md`.
Organise into named logical groups (e.g. Database → Business logic →
API → Frontend → Tests). Each group must be independently implementable.
Number tasks continuously across groups.
Interleave verification tasks within the flow; do not group them at the end.

#### `validation.md`

Derive one validation criterion for each acceptance criterion in `requirements.md`.
Each criterion must be verifiable via a concrete command or a manually described
step-by-step action. Include the exact expected result.
Add a `## Not required in this spec` section at the end listing what is out of scope.

### Step 6 — Update RoadMap.md

Add the spec to the inventory with status `APPROVED` and the branch created in Step 2.

### Step 7 — Deliver

Present the three generated files.
List all points marked `<!-- PENDING -->` in any of them.
Tell the human they can start development or request corrections.

---

## Writing rules

**Forbidden:**
- Ambiguous language: `should`, `could`, `ideally`, `appropriate`, `clear`, `standard`, `etc.`, `among others`.
- Delegating decisions to the agent: `use the most suitable library`, `implement in the most convenient way`.
- Hiding uncertainty: if something has not been decided, mark it as `<!-- PENDING -->`, do not invent it.

**Required:**
- Use `must` / `must not` for rules the agent must respect.
- Write error messages literally, in quotes.
- Formulate each acceptance criterion in GWT format:
  `GIVEN [context] WHEN [action] THEN [verifiable result]`.
- Explicitly declare what is out of scope. An empty section is an error.
- Maintain direct traceability between criteria in `requirements.md`, tasks in `plan.md`,
  and verifications in `validation.md`. Every criterion must be traceable across all three files.
