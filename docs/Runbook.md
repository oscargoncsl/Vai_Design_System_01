# Runbook

Operational procedures for the project. Filled in from PHASE 2 onwards and updated with every infrastructure or deployment change.

---

## Environments

| Environment | URL | Branch | Deployed by |
|---|---|---|---|
| Development | | | Agent |
| Staging | | | Agent |
| Production | | | Human |

---

## Procedures

### Deploy to staging

1.
2.
3.

### Deploy to production

1.
2.
3.

### Rollback

1.
2.
3.

---

## Agent startup prompts

### 1. Start of a working session

```
Read the following project documents in this order:
MetodoVAI.md, Mision.md, TechStack.md, Conventions.md, DoD.md, StyleGuide.md, RoadMap.md and Decisions.md.

Once read:
1. Confirm you have understood the working methodology, the system being built, and the project type (Mockup / PoC / MVP).
2. Verify the development environment is operational: dependencies installed, environment variables present, and the server starting without errors.
3. Report any issue that prevents starting work.
4. Generate or update the CLAUDE.md file in the repository root with a summary of the above points and the operating rules you will apply during this session.
```

---

### 2. Define a new spec (PHASE 3)

Invoke the `spec-requirements` skill. The skill reads the necessary context,
interviews the human, and generates `requirements.md`, `plan.md`, and `validation.md` under
`docs/specs/<ID>-<desc>/`.

```
New spec: [brief description of what is to be built].
```

---

### 3. Develop an approved spec (PHASE 4)

Invoke the `spec-build` skill. The skill reads the constitution context,
executes `plan.md`, verifies against `validation.md`, checks the DoD, and closes the spec.

```
Develop spec [ID] — [Title].
```

---

## Environment variables

| Variable | Environment | Description | Default value |
|---|---|---|---|
| | | | |

---

## Contacts and access

| Resource | Owner | How to access |
|---|---|---|
| | | |
