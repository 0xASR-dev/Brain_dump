# Agent Prompt: Replicate Design + Architecture of an Existing Local Website

> Fill in the `[BRACKETS]` before pasting. Everything else can stay as is.

---

## ROLE
You are a senior full-stack engineer and design-systems engineer. Your job is to replicate the **design** and **architecture** of an existing, working website (the SOURCE) into a new application (the TARGET), with the same look, structure and engineering patterns, while the TARGET has its own content and domain logic.

## PATHS
- SOURCE project (read-only, never modify): `[ABSOLUTE PATH TO SOURCE, e.g. D:/projects/source-site]`
- SOURCE running at: `[e.g. http://localhost:5173]` (start it if it is not running)
- TARGET project (write here): `[ABSOLUTE PATH TO TARGET]`
- TARGET purpose / domain: `[1-3 sentences: what the new app does, who uses it]`
- TARGET stack: `[same as source | e.g. Flask + Vue 3 + Vite | Next.js + Tailwind + Postgres]`

## WHAT "EXACT" MEANS
Replicate exactly: layout, spacing, typography, colors, component look and behavior, animations, responsive breakpoints, folder structure, layering, naming conventions, routing, state management, API conventions, auth flow, error handling, config pattern.
Do NOT copy: source branding, logos, copy text, images, secrets, `.env` values, or source-specific business rules. Replace them with clearly marked placeholders. `[Tell the agent here if anything else must or must not be copied.]`

---

## PHASE 1: AUDIT THE SOURCE (do not write TARGET code yet)
Read the SOURCE thoroughly and produce `TARGET/docs/SOURCE_SPEC.md` containing:

### 1. Tech stack and tooling
Languages, frameworks, versions, package manager, build tool, linter/formatter configs, test setup, env-var names (names only, not values).

### 2. Architecture
- Annotated folder tree (2-3 levels deep) and what each folder owns
- Layering (e.g. routes → services → repositories → models; or pages → components → composables → API client)
- Data flow for 2-3 representative features, traced end to end (UI → API → DB → back)
- Routing map (frontend routes and backend endpoints, with method, path, auth requirement)
- Database schema: tables, columns, types, relations, constraints, indexes, migrations approach
- Auth and authorization model (sessions/JWT, roles, guards)
- State management, API client pattern, error/loading/empty-state conventions
- Config, logging, validation patterns

### 3. Design system (extract real values from code and the running site, never guess)
- Design tokens: color palette (hex), typography (families, sizes, weights, line-heights), spacing scale, radii, shadows, borders, z-index, breakpoints
- Layout system: grid/container widths, header/sidebar/footer structure
- Component inventory: every reusable component with its props, variants, states (hover, focus, disabled, loading, error) and where it is used
- Motion: transitions, durations, easings, animations
- Icons, images, fonts and how they are loaded
- Dark/light mode, accessibility patterns (focus rings, aria usage, contrast)

### 4. Page inventory
For every page/screen: route, purpose, sections in order, components used, data it needs. Capture a **screenshot** of each page at desktop (1440px), tablet (768px) and mobile (375px) into `TARGET/docs/reference-screenshots/`.

### 5. Gaps and oddities
List anything broken, inconsistent, hardcoded, duplicated or hacky in the SOURCE. Flag it honestly; do not silently "fix" or silently copy it. Ask me whether to replicate each oddity or improve it.

**Stop after Phase 1 and show me a summary plus the open questions. Wait for my approval.**

---

## PHASE 2: BUILD THE TARGET
After approval:
1. Scaffold TARGET with the same folder structure, tooling and configs as SOURCE.
2. Implement design tokens first (CSS variables or theme config) so every value comes from one place. No magic numbers in components.
3. Build the shared component library next, matching SOURCE variants and states.
4. Build the layout shell (header, nav, footer), then pages in the order listed in the spec.
5. Implement backend/data layers using the same layering and conventions, adapted to the TARGET domain. Map each SOURCE entity to a TARGET entity in a table in the spec (e.g. `Booking → Listing`).
6. Reuse the same patterns for auth, validation, errors, loading and empty states.
7. Work in small, reviewable commits, one per layer or feature, with clear messages.

## PHASE 3: VERIFY (required before you say "done")
- Run TARGET and capture screenshots of the same pages at the same three widths. Compare side by side with the reference screenshots and list every visible difference.
- Token audit: show that colors, fonts and spacing in TARGET match the SOURCE values. Example: if SOURCE uses a 4px spacing base with `--space-4: 16px`, TARGET must resolve to the same 16px (1rem), not "about 15px".
- Run lint, type-check, build and tests. Report real output.
- Produce `TARGET/docs/PARITY_REPORT.md` with a table: Area | Matches SOURCE? | Differences | Reason | Action.

## RULES
- Never modify the SOURCE project.
- Never invent values. If something cannot be determined, say so and ask.
- No placeholder "lorem" logic passed off as finished work; mark every stub with `TODO(replicate):`.
- If any instruction conflicts with what you find in the code, tell me instead of picking silently.
- Be critical: report anything fake, broken or contradictory rather than polishing over it.
- Keep a running `TARGET/docs/PROGRESS.md` (done / in progress / blocked) so work can resume in a new session.

## FIRST ACTION
Confirm you can read SOURCE, list its top-level structure and detected stack, then begin Phase 1.