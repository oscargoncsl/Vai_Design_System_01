# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

---

## Project

**Type:** Mockup (DoD L1)
**Goal:** Validate the Figma → Claude → GitHub pipeline using the MetodoVAI methodology. Reproduce foundational VAI design-system components (Button, Input, Select, Sidebar, Badge, Toast, Switch, Textarea) in a single showcase page, verifiable against the Figma source.
**Figma source:** https://www.figma.com/design/no2oMJd7YgIh7fEIhlShvi/DS-for-VAI-aplications
**Audience:** Internal VAI / Versia engineers and designers.
**Explicitly excluded:** auth, backend, database, dark mode, responsive beyond mobile-first, accessibility audit, deployment.

---

## Stack

Next.js · TypeScript · Tailwind CSS · shadcn/ui · Google Material Symbols (icons)

---

## Environment status

The application has not been bootstrapped yet. Once the Next.js app is created under the repo root (or `frontend/`), the standard commands will be:

```bash
npm install          # install dependencies
npm run dev          # start dev server (localhost:3000)
npm run build        # production build
npm run lint         # ESLint
npm run type-check   # tsc --noEmit
```

No `.env` variables are required for this Mockup.

---

## MetodoVAI workflow

This project follows the MetodoVAI methodology. Key rules:

1. **No code without an APPROVED spec.** Check `docs/RoadMap.md` for spec status before writing any code.
2. **Constitution documents are read-only.** Never modify files in `docs/constitution/`, `MetodoVAI.md`, or the template files in `docs/templates/`. Changes require a human decision recorded in `docs/Decisions.md`.
3. **Do not make undeclared architecture, stack, or design decisions.** Register open questions and wait for human response; record decisions in `Decisions.md` with a `D-NNN` ID.
4. **Spec lifecycle:** `PROPOSED → APPROVED → IN DEVELOPMENT → COMPLETED → IN PRODUCTION`. Update state in `RoadMap.md`. Only humans authorize `PROPOSED → APPROVED` and `COMPLETED → IN PRODUCTION`.

### Session startup
Run the startup prompt from `docs/Runbook.md` (read the eight constitution docs, confirm understanding, verify environment, update this file).

### Define a new spec (Phase 3)
Invoke the `spec-requirements` skill.

### Develop an approved spec (Phase 4)
Invoke the `spec-build` skill.

### Close a completed spec
Invoke the `spec-close-changelog` skill.

---

## Definition of Done — L1 (Mockup)

- [ ] Functionality described in `requirements.md` runs locally.
- [ ] No unhandled errors in the main flow.
- [ ] Code committed to the repository.
- [ ] `RoadMap.md` marks the spec as `COMPLETED`.

No CI pipeline, no test coverage threshold, no staging deployment required for this project type.

---

## Design system — critical rules

Style is declared once in tokens; components consume tokens, not values. **A component with a literal hex colour, hardcoded size, or arbitrary Tailwind value (`bg-[#4B96A5]`, `w-[137px]`) is written incorrectly.**

### Token layers

| Layer | File | Rule |
|---|---|---|
| Semantic CSS variables (HSL) | `app/globals.css` `:root` | Only layer components may consume |
| Tailwind mapping | `tailwind.config.ts` | Maps CSS vars to Tailwind utilities |
| Component consumption | `components/**/*.tsx` | Use utilities only: `bg-primary`, `text-muted-foreground`, etc. |

**Changing appearance = editing `app/globals.css` only.** Components are never touched to alter style.

HSL format without `hsl()` wrapper: `--primary: 190 38% 47%;` (not `#4B96A5`, not `hsl(...)`).

### Font

**Onest** (Google Fonts) loaded via `next/font/google` in `app/layout.tsx`. No other font. Allowed weights: 400, 500, 600, 700 only.

### Icons

**Google Material Symbols only.** Loaded via CDN link in `app/layout.tsx`. Do not install `lucide-react`, `heroicons`, or any other icon library.

```tsx
<span className="material-symbols-outlined" aria-hidden="true">home</span>
```

### Component hierarchy (apply in order)

1. shadcn/ui primitive — use directly.
2. Custom wrapper in `components/ui/` — use it.
3. Compose from existing primitives.
4. Only if nothing fits → create in `components/ui/` and document in StyleGuide.

Duplicating components is forbidden. If `Button` exists, do not create `PrimaryButton`.

### `data-component` contract

Every component in `components/features/` and `components/layout/` must declare a `data-component` attribute (kebab-case) on its root node.

### Forbidden

- Literal colour values in JSX/CSS.
- Arbitrary Tailwind values (`w-[137px]`, `p-[23px]`).
- Font sizes, spacing, or weights outside the defined scales.
- Inline `style={{}}` except for genuinely dynamic and justified values.
- `!important` in CSS.
- Modifying shadcn/ui source files in `components/ui/`.
- Any icon library other than Google Material Symbols.
- Importing fonts inside a component (only `layout.tsx`).

---

## Folder structure

```
app/
├── globals.css          # semantic CSS variables (:root)
└── layout.tsx           # Onest font + Material Symbols CDN

components/
├── ui/                  # shadcn/ui primitives + custom wrappers
├── layout/              # PageShell, PageHeader, AppSidebar, etc.
└── features/<domain>/   # domain-coupled components

lib/
└── utils.ts             # cn() and helpers

tailwind.config.ts       # Tailwind token mapping
components.json          # shadcn/ui config
```

React components: `PascalCase`. All other files (hooks, utils, configs): `kebab-case`. One component per file, same name as file. No `.component.tsx` or `.view.tsx` suffixes.

---

## Conventions

### Commits

Format: `<type>(<scope>): <description>`

Types: `feat`, `fix`, `refactor`, `test`, `docs`, `chore`. Present imperative, no trailing period, ≤ 72 chars. If the commit implements a spec, cite it in the body.

### Branches

`feature/<name>` · `fix/<name>` · `chore/<name>` → PR → `staging` → (human approval) → `main`. English, kebab-case, ≤ 40 chars.

### Identifiers

`D-NNN` = decision (in `Decisions.md`). `NNN` = spec (in `RoadMap.md`). Immutable once assigned; never reused.

### Code comments

Explain **why**, not what. When justifying a business rule, reference its ID: `// D-001: passwords never logged`.
