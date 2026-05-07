---
name: changelog
description: Closes a completed spec — updates CHANGELOG.md with the branch commits, runs git add and git commit. Invoke after the human has tested the spec-build result and given the OK. Also invocable manually with /changelog.
---

# Skill: changelog

Closing point of a spec: updates `CHANGELOG.md` with the branch commits
and makes the definitive commit of all pending changes.

---

## When to invoke this skill

After `spec-build` has finished **and** the human has tested the result
locally and is satisfied. Do not invoke during development or between correction iterations.

---

## Invocation

```bash
# Recommended: with the spec ID
python3 <skill-dir>/scripts/changelog.py --spec 001

# Without spec ID
python3 <skill-dir>/scripts/changelog.py

# Compare against a branch other than main
python3 <skill-dir>/scripts/changelog.py --spec 001 --base staging
```

Always run from the repository root (where `.git/` lives).

---

## Full process

### Step 1 — Run the script

Run the script with the spec ID. The script:
- Reads the commits on the current branch that are not in `main` (or `--base`).
- Categorises them by commit type and inserts them into `CHANGELOG.md`.
- Reports the entries added.

If the script reports no new commits, notify the human and stop.

### Step 2 — Review the result

Show the human the entries added to `CHANGELOG.md` and ask for confirmation
before continuing. If the human wants to adjust the text, edit the file
according to their instructions.

### Step 3 — Closing commit

Once the changelog is confirmed:

```bash
git add -A
git commit -m "feat(<scope>): <description>

Implements spec <ID> — <Title>."
```

The commit message must follow the conventions in `Conventions.md`:
type and present imperative in English, ≤ 72 characters in the subject line.

---

## Script behaviour

| Situation | Result |
|---|---|
| `CHANGELOG.md` does not exist | Created from template and entries inserted |
| `## [Unreleased]` does not exist | Section created at the top of the file |
| Empty subsection (only `-`) | Replaced by the new entries |
| Subsection with existing entries | New entries are prepended |
| No new commits | Script reports and exits without modifying the file |
| Commits without conventional format | Silently ignored |

---

## Commit type mapping

| Commit type | CHANGELOG section |
|---|---|
| `feat` | `### Added` |
| `fix` | `### Fixed` |
| `refactor`, `docs` | `### Changed` |
| `test`, `chore` | Not recorded (internal changes) |

---

## Output format

```markdown
## [Unreleased]

### Added
- [001] new feature X

### Changed
-

### Fixed
- [001] (auth) fix email validation
```

- Entries include the `[ID]` prefix if `--spec` is passed.
- The commit scope is included in parentheses if present.

---

## Notes

- The release closure (`[Unreleased]` → version and date) is a manual operation
  as described in `CHANGELOG.md` itself.
- The `COMPLETED → IN PRODUCTION` transition in `RoadMap.md` requires explicit
  human authorisation and is independent of this skill.
