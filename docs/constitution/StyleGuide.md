# StyleGuide

## 1. Purpose

Defines the frontend design system as an **architectural rule**, not an aesthetic suggestion. Functional specs reference it by name and do not redefine anything established here.

The goal is for any agent coding any part of the system to produce the same look & feel without coordination across threads.

> **Design source of truth:** [DS for VAI Applications — Figma](https://www.figma.com/design/no2oMJd7YgIh7fEIhlShvi/DS-for-VAI-aplications)

---

## 2. Guiding principle

> **Style is declared once, in tokens. Components consume tokens, not values.**

If a component contains a literal hex colour, a hardcoded size, or a Tailwind class with an arbitrary value (`bg-[#4B96A5]`, `w-[137px]`), it is by definition written incorrectly.

---

## 3. Theming model

Semantic CSS variables mapped to Tailwind utilities, compatible with the native **shadcn/ui** and Radix UI convention.

```
Layer 1 — Primitive tokens (hex palette)   →  reference only, never used directly in code
Layer 2 — Semantic CSS variables (HSL)     →  app/globals.css  (:root)
Layer 3 — Tailwind mapping                 →  tailwind.config.ts
Layer 4 — Consumption in components        →  components/**/*.tsx
```

**Changing the style = modifying Layer 2 only.** Components are never touched to alter appearance.

HSL format without prefix, to allow dynamic opacity from Tailwind:

```css
/* Correct */
--primary: 190 38% 47%;
/* Usage: bg-primary/80 → hsl(190 38% 47% / 0.8) */

/* Incorrect */
--primary: #4B96A5;
--primary: hsl(190, 38%, 47%);
```

> **Dark theme:** Not defined in the current design system. Only the light theme is implemented. Dark mode support will be added as a separate decision recorded in `Decisions.md`.

---

## 4. Design tokens

### 4.1 Primitive colour palette

These are the raw colour values. **Never reference them directly in code.** Use the semantic tokens in §4.2.

#### Primary — Teal

| Token | Hex |
|---|---|
| `primary/50` | `#EDF9FB` |
| `primary/100` | `#D9EEF2` |
| `primary/200` | `#B2D9E0` |
| `primary/300` | `#8BC3CE` |
| `primary/400` | `#64AEBC` |
| `primary/500` | `#4B96A5` |
| `primary/600` | `#327D8E` |
| `primary/700` | `#196477` |
| `primary/800` | `#004A5F` |
| `primary/900` | `#002F3D` |
| `primary/950` | `#001E28` |

#### Secondary — Amber

| Token | Hex |
|---|---|
| `secondary/50` | `#FFF8EB` |
| `secondary/100` | `#FFEDCC` |
| `secondary/200` | `#FFD699` |
| `secondary/300` | `#FFB84D` |
| `secondary/400` | `#F28E00` |
| `secondary/500` | `#DD7700` |
| `secondary/600` | `#CC6100` |
| `secondary/700` | `#A34D00` |
| `secondary/800` | `#7A3900` |
| `secondary/900` | `#522600` |
| `secondary/950` | `#331800` |

#### Neutral — Grey

| Token | Hex |
|---|---|
| `neutral/0` | `#FFFFFF` |
| `neutral/25` | `#FEFEFE` |
| `neutral/50` | `#FAFAFA` |
| `neutral/100` | `#F5F5F5` |
| `neutral/200` | `#EDEDED` |
| `neutral/300` | `#E0E0E0` |
| `neutral/400` | `#BDBDBB` |
| `neutral/500` | `#999797` |
| `neutral/600` | `#706F6F` |
| `neutral/700` | `#575555` |
| `neutral/800` | `#474646` |
| `neutral/900` | `#383737` |
| `neutral/950` | `#242323` |
| `neutral/975` | `#1A1919` |
| `neutral/1000` | `#000000` |

#### Status

| Palette | Key shades (hex) |
|---|---|
| Success | `/500` `#22C55E` · `/600` `#16A34A` · `/100` `#DCFCE7` |
| Warning | `/500` `#F59E0B` · `/700` `#B45309` · `/100` `#FEF3C7` |
| Error | `/500` `#EF4444` · `/600` `#DC2626` · `/100` `#FEE2E2` |
| Info | `/500` `#3B82F6` · `/700` `#1D4ED8` · `/100` `#DBEAFE` |

---

### 4.2 Semantic CSS variables — light theme

These are the only values components may consume. Declared in `app/globals.css` as HSL without the `hsl()` wrapper.

#### Backgrounds & surfaces

| CSS variable | Maps to | HSL | Use |
|---|---|---|---|
| `--background` | `neutral/100` | `0 0% 96%` | Page background |
| `--card` | `neutral/0` | `0 0% 100%` | Elevated card/dialog surfaces |
| `--card-foreground` | `neutral/900` | `0 0% 22%` | Text on cards |
| `--popover` | `neutral/0` | `0 0% 100%` | Dropdowns, popovers |
| `--popover-foreground` | `neutral/900` | `0 0% 22%` | Text on popovers |
| `--muted` | `neutral/200` | `0 0% 93%` | Subtle backgrounds, dividers |
| `--surface-hover` | `neutral/300` | `0 0% 88%` | Hover state on list items |

#### Text / Foreground

| CSS variable | Maps to | HSL | Use |
|---|---|---|---|
| `--foreground` | `neutral/900` | `0 0% 22%` | Primary body text |
| `--muted-foreground` | `neutral/600` | `0 0% 44%` | Secondary text, labels, metadata |
| `--subtle-foreground` | `neutral/500` | `0 0% 60%` | Placeholder text, subtle labels |
| `--disabled-foreground` | `neutral/400` | `0 0% 74%` | Disabled text |
| `--inverse-foreground` | `neutral/50` | `0 0% 98%` | Text on dark/filled surfaces |

#### Primary (teal) — main CTAs

| CSS variable | Maps to | HSL | Use |
|---|---|---|---|
| `--primary` | `primary/500` | `190 38% 47%` | Primary buttons, active states, focus rings |
| `--primary-hover` | `primary/600` | `191 48% 38%` | Primary button hover |
| `--primary-active` | `primary/700` | `192 65% 28%` | Primary button pressed |
| `--primary-foreground` | `neutral/50` | `0 0% 98%` | Text/icon on primary |

#### Secondary / shadcn default

| CSS variable | Maps to | HSL | Use |
|---|---|---|---|
| `--secondary` | `neutral/50` | `0 0% 98%` | Secondary button background (shadcn convention) |
| `--secondary-foreground` | `neutral/900` | `0 0% 22%` | Text on secondary buttons |
| `--accent` | `neutral/300` | `0 0% 88%` | Hover state on ghost/nav items |
| `--accent-foreground` | `neutral/900` | `0 0% 22%` | Text on accent |

#### Brand secondary (amber) — use via component tokens

| CSS variable | Maps to | HSL | Use |
|---|---|---|---|
| `--brand-secondary` | `secondary/500` | `32 100% 43%` | Amber brand accent |
| `--brand-secondary-soft` | `secondary/400` | `35 100% 47%` | Softer amber (decorative) |
| `--brand-secondary-foreground` | `neutral/25` | `0 0% 99%` | Text on amber |

#### Status colours

| CSS variable | Maps to | HSL | Use |
|---|---|---|---|
| `--success` | `success/500` | `142 71% 45%` | Success states, positive indicators |
| `--success-foreground` | `neutral/0` | `0 0% 100%` | Text on success |
| `--warning` | `warning/500` | `38 92% 50%` | Warning states |
| `--warning-foreground` | `neutral/900` | `0 0% 22%` | Text on warning |
| `--destructive` | `error/500` | `0 84% 60%` | Destructive actions, critical errors |
| `--destructive-foreground` | `neutral/0` | `0 0% 100%` | Text on destructive |
| `--info` | `info/500` | `217 91% 60%` | Informational states |
| `--info-foreground` | `neutral/0` | `0 0% 100%` | Text on info |

#### Borders & inputs

| CSS variable | Maps to | HSL | Use |
|---|---|---|---|
| `--border` | `neutral/400` | `0 0% 74%` | Default border for cards, inputs, separators |
| `--border-hover` | `neutral/800` | `0 0% 28%` | Border on hover |
| `--input` | `neutral/400` | `0 0% 74%` | Form input border |
| `--ring` | `primary/500` | `190 38% 47%` | Focus ring (accessibility) |
| `--radius` | — | `0.5rem` | Base border radius (8px) |

---

### 4.3 Type scale

Default typeface: **Onest** (Google Fonts). Import via `next/font/google` in `app/layout.tsx`.

The scale has two responsive modes: **Desktop** and **Mobile**.

| Style | Desktop size / lh | Mobile size / lh | Letter-spacing | Tailwind class |
|---|---|---|---|---|
| `display/xl` | 64px / 72px | 40px / 48px | −1.5px | `text-[64px] md:text-[64px]` + custom |
| `heading/h1` | 48px / 56px | 32px / 40px | −1px | `text-3xl md:text-5xl` |
| `heading/h2` | 36px / 44px | 28px / 36px | −0.5px | `text-2xl md:text-4xl` |
| `heading/h3` | 28px / 36px | 24px / 32px | −0.25px | `text-xl md:text-3xl` |
| `heading/h4` | 24px / 32px | 20px / 28px | −0.15px | `text-lg md:text-2xl` |
| `heading/h5` | 20px / 28px | 18px / 24px | −0.1px | `text-base md:text-xl` |
| `body/lg` | 18px / 28px | 18px / 28px | 0 | `text-lg` |
| `body/md` | 16px / 24px | 16px / 24px | 0 | `text-base` |
| `body/sm` | 14px / 20px | 14px / 20px | 0 | `text-sm` |
| `label/md` | 16px / 24px | 16px / 24px | +0.1px | `text-base` |
| `label/sm` | 14px / 20px | 14px / 20px | +0.1px | `text-sm` |
| `label/xs` | 12px / 16px | 12px / 16px | +0.1px | `text-xs` |
| `caption/md` | 12px / 16px | 12px / 16px | +0.2px | `text-xs` |
| `caption/sm` | 10px / 14px | 10px / 14px | +0.3px | `text-[10px]` |

Allowed weights: `font-normal` (400), `font-medium` (500), `font-semibold` (600), `font-bold` (700). **Any other weight is forbidden.**

Heading tracking utilities (add to `tailwind.config.ts`):

| Token | Value | Use |
|---|---|---|
| `tracking-display` | −0.023em | display/xl |
| `tracking-heading` | −0.02em | h1–h2 |
| `tracking-subheading` | −0.009em | h3–h5 |
| `tracking-label` | 0.006em | labels |
| `tracking-caption` | 0.013em | captions |

---

### 4.4 Spacing scale

The spacing scale maps directly to **Tailwind's default numeric scale** (1 unit = 4px). No custom spacing values are needed.

| Figma token | px | Tailwind utility | Typical use |
|---|---|---|---|
| `space/0` | 0 | `p-0` / `gap-0` | Reset |
| `space/1` | 4px | `p-1` / `gap-1` | Gaps between inline elements |
| `space/2` | 8px | `p-2` / `gap-2` | Small icon padding |
| `space/3` | 12px | `p-3` / `gap-3` | Compact input padding |
| `space/4` | 16px | `p-4` / `gap-4` | Default input padding, list gaps |
| `space/6` | 24px | `p-6` / `gap-6` | Card padding (mobile), section gaps |
| `space/8` | 32px | `p-8` / `gap-8` | Card padding (desktop) |
| `space/12` | 48px | `p-12` / `gap-12` | Section padding |
| `space/16` | 64px | `p-16` / `gap-16` | Hero, major block separation |

**Mandatory defaults:**

- Cards: `p-6` mobile, `p-8` desktop.
- Sections: `py-12 md:py-16`.
- Main container: `max-w-6xl mx-auto px-4 md:px-8`.
- Forms: `space-y-6` between fields.
- Lists: `gap-4` mobile, `gap-6` desktop.
- Buttons: `px-6 py-3` (target height `h-11` = 44px).
- Inputs: `px-4 py-2.5` (target height `h-11` = 44px).

---

### 4.5 Border radii

| Figma token | px | CSS variable / Tailwind | Use |
|---|---|---|---|
| `radius/zero` | 0 | `rounded-none` | Flat borders |
| `radius/sm` | 4px | `rounded` | Chips, tags |
| `radius/md` | 8px | `rounded-lg` (`var(--radius)`) | Inputs, buttons, cards |
| `radius/lg` | 16px | `rounded-2xl` | Feature cards, hero elements |
| `radius/xl` | 32px | `rounded-[32px]` | Pill-shaped large elements |
| `radius/full` | 9999px | `rounded-full` | Avatars, badge pills |

Base variable: `--radius: 0.5rem` (8px = `radius/md`).

Shadcn/ui derivation in `tailwind.config.ts`:
```ts
borderRadius: {
  lg: "var(--radius)",          // 8px — default for most components
  md: "calc(var(--radius) - 4px)",  // 4px
  sm: "calc(var(--radius) - 6px)",  // 2px (minimal, avoid when possible)
  xl: "1rem",                   // 16px
  "2xl": "2rem",                // 32px
}
```

---

### 4.6 Elevation / Shadows

| Figma token | Tailwind | Use |
|---|---|---|
| `shadow/xs` | `shadow-none` | Flat surfaces |
| `shadow/sm` | `shadow-sm` | Cards at rest |
| `shadow/md` | `shadow-md` | Card hover, dropdowns |
| `shadow/lg` | `shadow-lg` | Dialogs, sheets |
| `shadow/xl` | `shadow-xl` | Featured floating elements |

Card shadow colour: `rgba(36, 35, 35, 0.10)` (`neutral/950` at 10% opacity).

---

### 4.7 Animation durations

| Token | Value | Use |
|---|---|---|
| `duration-fast` | 150ms | Hovers, focus |
| `duration-base` | 250ms | Element appearance |
| `duration-slow` | 400ms | Page transitions, dialogs |

---

### 4.8 Breakpoints

Default Tailwind breakpoints, unmodified: `sm` 640, `md` 768, `lg` 1024, `xl` 1280, `2xl` 1536.

**Mobile-first strategy is mandatory.** Base style for mobile, overridden upward with prefixes.

---

## 5. Files where tokens live

| File | Content |
|---|---|
| `app/globals.css` | CSS variables (`:root`) with HSL literal values |
| `tailwind.config.ts` | Mapping of CSS variables to Tailwind utilities |
| `components.json` | shadcn/ui configuration |

**No component may contain hardcoded colour, spacing, or typography values.** Everything is consumed via Tailwind utilities mapped to tokens.

---

## 6. Icons

**Library:** [Google Material Symbols](https://fonts.google.com/icons)

Load via Google Fonts CDN in `app/layout.tsx`:

```tsx
<link
  rel="stylesheet"
  href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200"
/>
```

Usage in components:

```tsx
<span className="material-symbols-outlined">home</span>
```

**No other icon library is permitted.** Do not install `lucide-react`, `heroicons`, or similar packages.

---

## 7. Component catalogue

### 7.1 Decision hierarchy

When a visual component is needed, apply **in order**:

1. Does a **shadcn/ui** primitive solve it? → Use it directly.
2. Does a custom wrapper exist in `components/ui/`? → Use it.
3. Can it be composed from existing primitives? → Compose.
4. If nothing above fits → Create a new component in `components/ui/` and document it in this guide.

**Duplicating components is forbidden.** If `Button` exists, do not create `PrimaryButton` or parallel variants.

### 7.2 Mandatory shadcn/ui primitives

| Component | Use |
|---|---|
| `Button` | All actions. Variants: `default`, `secondary`, `outline`, `ghost`, `destructive`, `link` |
| `Card` | Containers with elevation or border |
| `Input`, `Textarea`, `Label` | Form fields |
| `Select`, `Checkbox`, `RadioGroup`, `Switch` | Form controls |
| `Dialog`, `Sheet`, `Popover` | Modal overlays |
| `DropdownMenu`, `ContextMenu` | Contextual menus |
| `Toast` (`Sonner` / `useToast`) | Transient notifications |
| `Alert` | Persistent inline messages |
| `Badge` | Status labels, counters |
| `Avatar` | User representation |
| `Separator` | Visual dividers |
| `Table` | Data tables |
| `Tabs` | Secondary navigation |
| `Tooltip` | Brief contextual help |
| `Progress` | Progress indicators |
| `Skeleton` | Loading placeholders |
| `Form` (react-hook-form) | All forms |

### 7.3 Layout components (custom)

Live in `components/layout/`:

| Component | Use |
|---|---|
| `PageShell` | Root page container (container, paddings, max-width) |
| `PageHeader` | Title + description + primary actions |
| `ContentSection` | Section within a page |
| `AppHeader` | Global header |
| `AppSidebar` | Side navigation |
| `EmptyState` | Standard empty state |
| `ErrorState` | Standard error state |

---

## 8. Folder structure and naming

```
app/
├── globals.css                # ← Layer 2 (semantic CSS variables)
└── layout.tsx                 # font import (Onest + Material Symbols)

components/
├── ui/                        # shadcn/ui primitives + custom wrappers
├── layout/                    # Structural components
└── features/<domain>/         # Domain-coupled components

lib/
└── utils.ts                   # cn() and helpers

tailwind.config.ts             # ← Layer 3 (Tailwind mapping)
components.json                # shadcn/ui configuration
```

Conventions:
- React components: `PascalCase`.
- All other frontend files (hooks, utils, configs): `kebab-case`.
- One component per file, same name as the file.
- No suffixes like `.component.tsx` or `.view.tsx`.

---

## 9. `data-component` contract

Every component with its own identity declares a `data-component` attribute on its root node.

```tsx
export function EntityCard({ entity }: Props) {
  return (
    <Card data-component="entity-card" className="...">
      ...
    </Card>
  );
}
```

- Value in `kebab-case`, matching the component name.
- **Required** on every component in `components/features/` and `components/layout/`.
- Optional on custom wrappers in `components/ui/`.
- Not declared on pure shadcn/ui primitives.

---

## 10. Composition patterns

Reserved names. Specs invoke them by name without redefining them.

### 10.1 `BasePage`

```tsx
<PageShell>
  <PageHeader title="..." description="..." actions={<Button>...</Button>} />
  <ContentSection>
    {/* content */}
  </ContentSection>
</PageShell>
```

### 10.2 `ListPage`

Entity listings with filters and pagination.

- `PageShell > PageHeader (primary creation action) > ContentSection`
- Inside `ContentSection`: filter bar + `Table` or `Card` grid + pagination.
- Empty state via `EmptyState`. Loading via `Skeleton`.

### 10.3 `DetailPage`

Entity detail view.

- `PageShell > PageHeader (breadcrumb + contextual actions) > Tabs > ContentSection[]`

### 10.4 `FormPage`

Dedicated form (create / edit).

- `PageShell > PageHeader > ContentSection > Card`
- Inside the `Card`: `Form` (react-hook-form) + footer with primary and secondary buttons.
- Field separation: `space-y-6`.

### 10.5 `ConfirmDialog`

Every destructive or irreversible action goes through this pattern.

- `Dialog` with a descriptive title.
- Body with a description of consequences.
- Footer: `Button variant="destructive"` + `Button variant="outline"` (cancel).

---

## 11. Standardised UI states

Every view with asynchronous data **must** cover all four states:

| State | Component |
|---|---|
| Loading | `Skeleton` (content) / spinner on buttons |
| Empty | `EmptyState` (icon + title + description + optional CTA) |
| Error | `ErrorState` (message + "Retry" button) |
| Success | `Toast` (transient; never a persistent `Alert`) |

Building these states ad-hoc per screen is forbidden.

---

## 12. Accessibility — non-negotiable requirement

Minimum **WCAG 2.1 level AA**.

- **Contrast:** normal text ≥ 4.5:1; large text (≥18px or ≥14px bold) ≥ 3:1.
- **Visible focus:** every interactive element shows `ring-2 ring-ring ring-offset-2`.
- **Labels:** every form control has an associated `Label` (placeholder is not a label).
- **Keyboard:** dialogs, menus, and popovers are navigable and closable with `Esc` (Radix handles this by default; do not override).
- **ARIA:** use the roles already provided by Radix; do not add them manually except in custom components.
- **Toasts:** `aria-live="polite"` (informational), `assertive` (errors).
- **Images:** descriptive `alt`; decorative images use `alt=""`.
- **Headings:** a single `h1` per page, no skipped levels.
- **Icons:** Material Symbols used decoratively must have `aria-hidden="true"`. Standalone icon buttons need `aria-label`.

---

## 13. Anti-drift rules

### Forbidden

- Literal colour values in JSX or CSS: `style={{ color: '#4B96A5' }}`, `text-[#DD7700]`.
- Tailwind classes with arbitrary values: `w-[137px]`, `p-[23px]`.
- Font sizes outside the scale (§4.3).
- Spacing values outside the Tailwind scale (§4.4).
- Font weights other than 400/500/600/700.
- Redefining components that already exist in the catalogue.
- Inline styles with `style={{}}` except for genuinely dynamic and justified values.
- Importing fonts directly in a component (loaded from `layout.tsx`).
- Using `!important` in CSS.
- Modifying tokens defined in §4 from application code.
- Modifying the source code of shadcn/ui components installed in `components/ui/`.
- Using any icon library other than Google Material Symbols.

### Required

- Consume tokens via mapped Tailwind utilities: `bg-primary`, `text-muted-foreground`, `border-border`, `bg-destructive`.
- Declare `data-component` on the root node of every component in `components/features/` and `components/layout/`.
- Start from a shadcn/ui primitive whenever possible.
- Cover all four UI states in every view with asynchronous data.
- Use `react-hook-form` + shadcn `Form` for all forms.
- Follow the folder structure (§8).
- Write mobile-first.
- Use `material-symbols-outlined` for all iconography.

---

## 14. How to apply a style change

1. Edit **only** `app/globals.css`: modify values inside `:root`.
2. If a new token is added (exceptional): declare it in `:root`, map it in `tailwind.config.ts`, and document it in §4 as a new version of this document.
3. Do not touch components. Ever.

---

## 15. How a spec references this guide

Every spec that affects the frontend includes in its technical decisions:

```
- Applies StyleGuide.md.
- New components in components/features/<domain>/ with data-component declared.
- Patterns invoked: [ListPage | FormPage | DetailPage | ConfirmDialog].
- Loading, empty, error, and success states covered where there is asynchronous data.
- Icons: Google Material Symbols (material-symbols-outlined).
```

The spec does not repeat style decisions. It only names existing patterns and lists the domain components to be created.

---

## Appendix A: `app/globals.css` template

```css
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  :root {
    /* ── Backgrounds & Surfaces ─────────────────────────── */
    --background: 0 0% 96%;           /* neutral/100 — page background */
    --card: 0 0% 100%;                /* neutral/0   — elevated surface */
    --card-foreground: 0 0% 22%;      /* neutral/900 */
    --popover: 0 0% 100%;             /* neutral/0 */
    --popover-foreground: 0 0% 22%;   /* neutral/900 */
    --muted: 0 0% 93%;                /* neutral/200 */
    --surface-hover: 0 0% 88%;        /* neutral/300 */

    /* ── Foreground / Text ──────────────────────────────── */
    --foreground: 0 0% 22%;           /* neutral/900 */
    --muted-foreground: 0 0% 44%;     /* neutral/600 */
    --subtle-foreground: 0 0% 60%;    /* neutral/500 */
    --disabled-foreground: 0 0% 74%;  /* neutral/400 */
    --inverse-foreground: 0 0% 98%;   /* neutral/50  */

    /* ── Primary (teal) ─────────────────────────────────── */
    --primary: 190 38% 47%;           /* primary/500 */
    --primary-hover: 191 48% 38%;     /* primary/600 */
    --primary-active: 192 65% 28%;    /* primary/700 */
    --primary-foreground: 0 0% 98%;   /* neutral/50  */

    /* ── Secondary / shadcn buttons ────────────────────── */
    --secondary: 0 0% 98%;            /* neutral/50  — secondary button bg */
    --secondary-foreground: 0 0% 22%; /* neutral/900 */
    --accent: 0 0% 88%;               /* neutral/300 — hover on ghost items */
    --accent-foreground: 0 0% 22%;    /* neutral/900 */

    /* ── Brand secondary (amber) ─────────────────────── */
    --brand-secondary: 32 100% 43%;   /* secondary/500 */
    --brand-secondary-soft: 35 100% 47%; /* secondary/400 */
    --brand-secondary-foreground: 0 0% 99%; /* neutral/25 */

    /* ── Status ─────────────────────────────────────────── */
    --success: 142 71% 45%;           /* success/500 */
    --success-foreground: 0 0% 100%;
    --warning: 38 92% 50%;            /* warning/500 */
    --warning-foreground: 0 0% 22%;   /* neutral/900 */
    --destructive: 0 84% 60%;         /* error/500   */
    --destructive-foreground: 0 0% 100%;
    --info: 217 91% 60%;              /* info/500    */
    --info-foreground: 0 0% 100%;

    /* ── Borders & Inputs ───────────────────────────────── */
    --border: 0 0% 74%;               /* neutral/400 */
    --border-hover: 0 0% 28%;         /* neutral/800 */
    --input: 0 0% 74%;                /* neutral/400 */
    --ring: 190 38% 47%;              /* primary/500 */

    /* ── Radius ─────────────────────────────────────────── */
    --radius: 0.5rem;                 /* 8px = radius/md */
  }

  body {
    @apply bg-background text-foreground font-sans antialiased;
  }
}
```

---

## Appendix B: `tailwind.config.ts` template

```ts
import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: ["class"],
  content: [
    "./app/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        background: "hsl(var(--background))",
        foreground: "hsl(var(--foreground))",

        card: {
          DEFAULT: "hsl(var(--card))",
          foreground: "hsl(var(--card-foreground))",
        },
        popover: {
          DEFAULT: "hsl(var(--popover))",
          foreground: "hsl(var(--popover-foreground))",
        },
        muted: {
          DEFAULT: "hsl(var(--muted))",
          foreground: "hsl(var(--muted-foreground))",
        },
        "subtle-foreground": "hsl(var(--subtle-foreground))",
        "disabled-foreground": "hsl(var(--disabled-foreground))",
        "inverse-foreground": "hsl(var(--inverse-foreground))",

        primary: {
          DEFAULT: "hsl(var(--primary))",
          hover: "hsl(var(--primary-hover))",
          active: "hsl(var(--primary-active))",
          foreground: "hsl(var(--primary-foreground))",
        },
        secondary: {
          DEFAULT: "hsl(var(--secondary))",
          foreground: "hsl(var(--secondary-foreground))",
        },
        accent: {
          DEFAULT: "hsl(var(--accent))",
          foreground: "hsl(var(--accent-foreground))",
        },

        "brand-secondary": {
          DEFAULT: "hsl(var(--brand-secondary))",
          soft: "hsl(var(--brand-secondary-soft))",
          foreground: "hsl(var(--brand-secondary-foreground))",
        },

        success: {
          DEFAULT: "hsl(var(--success))",
          foreground: "hsl(var(--success-foreground))",
        },
        warning: {
          DEFAULT: "hsl(var(--warning))",
          foreground: "hsl(var(--warning-foreground))",
        },
        destructive: {
          DEFAULT: "hsl(var(--destructive))",
          foreground: "hsl(var(--destructive-foreground))",
        },
        info: {
          DEFAULT: "hsl(var(--info))",
          foreground: "hsl(var(--info-foreground))",
        },

        border: "hsl(var(--border))",
        "border-hover": "hsl(var(--border-hover))",
        input: "hsl(var(--input))",
        ring: "hsl(var(--ring))",
        "surface-hover": "hsl(var(--surface-hover))",
      },

      borderRadius: {
        lg: "var(--radius)",                   /* 8px  */
        md: "calc(var(--radius) - 4px)",       /* 4px  */
        sm: "calc(var(--radius) - 6px)",       /* 2px  */
        xl: "1rem",                            /* 16px */
        "2xl": "2rem",                         /* 32px */
      },

      fontFamily: {
        sans: ["Onest", "system-ui", "sans-serif"],
      },

      letterSpacing: {
        display: "-0.023em",
        heading: "-0.02em",
        subheading: "-0.009em",
        label: "0.006em",
        caption: "0.013em",
      },

      transitionDuration: {
        fast: "150ms",
        base: "250ms",
        slow: "400ms",
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
};

export default config;
```

---

## Appendix C: `app/layout.tsx` font setup

```tsx
import { Onest } from "next/font/google";

const onest = Onest({
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"],
  variable: "--font-onest",
  display: "swap",
});

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={onest.variable}>
      <head>
        <link
          rel="stylesheet"
          href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@20..48,100..700,0..1,-50..200"
        />
      </head>
      <body>{children}</body>
    </html>
  );
}
```

And update `tailwind.config.ts` fontFamily:

```ts
fontFamily: {
  sans: ["var(--font-onest)", "system-ui", "sans-serif"],
},
```
