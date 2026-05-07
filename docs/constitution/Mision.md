# \# Mission

# 

# \## What is being built

# 

# A mockup that validates the end-to-end pipeline Figma → Claude → GitHub

# following the MetodoVAI methodology. The system reproduces the foundational

# UI components defined in the VAI design system and exposes them in a single

# showcase page so the output can be visually verified against the Figma source.

# 

# \## For whom

# 

# Internal VAI / Versia team. Primary actors: engineers and designers who need

# to validate that the Figma-to-code pipeline produces faithful, token-compliant

# components before adopting it on real projects.

# 

# \## Project type

# 

# Mockup

# 

# \## Scope

# 

# \*\*Includes:\*\*

# \- Reproduction of the following foundational components from the VAI Figma

# &#x20; design system: Button (all variants), Input, Select, Sidebar, Badge, Toast,

# &#x20; Switch, Textarea.

# \- A single showcase / gallery page that renders all components side by side.

# \- Strict adherence to design tokens (colours, typography, spacing, radius)

# &#x20; defined in StyleGuide.md and sourced from the Figma file.

# \- Implementation with Next.js + TypeScript + Tailwind CSS + shadcn/ui.

# \- Google Material Symbols (Google Fonts) for all iconography.

# 

# \*\*Explicitly excludes:\*\*

# \- Authentication or any user management.

# \- Backend, API, or database of any kind.

# \- Dark-mode variants and responsive breakpoints beyond mobile-first defaults.

# \- Accessibility audit beyond what shadcn/ui provides by default.

# \- Deployment to staging or production (local run only — DoD L1).

# 

# \## Relevant context

# 

# \- Design source: https://www.figma.com/design/no2oMJd7YgIh7fEIhlShvi/DS-for-VAI-aplications

# \- Stack: Next.js + TypeScript + Tailwind CSS + shadcn/ui.

# \- No hardcoded colour, spacing, or typography values — only tokens mapped

# &#x20; in tailwind.config.ts and consumed via Tailwind utilities.

# \- Icons: Google Material Symbols (https://fonts.google.com/icons).

# \- Primary goal is pipeline validation; fidelity to the Figma source takes

# &#x20; priority over feature completeness.

