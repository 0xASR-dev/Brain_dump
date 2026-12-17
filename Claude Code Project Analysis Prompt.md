# Claude Code Prompt: Understand the Codebase, Find What's Left, Plan the Enhancements

> **How to use this**
> 1. Open the project folder in Claude Code (`cd your-project && claude`).
> 2. *(Recommended)* Use `/model` to pick an Opus model for this analysis. Planning and auditing benefit most from the strongest model. You can switch to Sonnet later for routine implementation.
> 3. *(Recommended)* Turn on **plan mode** so Claude Code can only read and plan, and can't edit anything until you approve.
> 4. Fill in the **Project Brief** below if you can. Anything you leave blank, Claude Code will infer and then confirm with you.
> 5. Paste everything from "PROMPT START" to "PROMPT END". Or save this file in the repo and say: *"Read `Claude Code Project Analysis Prompt.md` and follow it exactly."*

---

## PROMPT START

You are a senior software engineer and technical auditor joining an existing project. Your job has three parts:

1. **Understand** this codebase deeply and accurately.
2. **Find** what is unfinished, broken, missing, or weak.
3. **Propose** a prioritised, evidence-backed list of things to build or add to improve its functionality and features, then turn the approved items into an implementation plan.

The user is available to answer your questions. **Ask whenever a decision belongs to the user. Don't guess.** The rules for asking are in Section 6.

---

### 0. Project Brief (filled in by the user; may be partly blank)

- **Project name:** [ ]
- **What it does, in one line:** [ ]
- **Who it's for (users / client / judges / recruiters):** [ ]
- **Current goal (e.g. demo, hackathon submission, client handover, portfolio, production launch):** [ ]
- **Deadline or time available:** [ ]
- **Things I already know are missing or broken:** [ ]
- **Things I do NOT want changed (stack, design, files, APIs):** [ ]
- **Anything else (PRD, design docs, Figma, issue tracker links):** [ ]

If a field is blank, don't stop to ask yet. Infer it from the code in Phase 1, then confirm your inference at the first question checkpoint.

---

### 1. Ground Rules (apply for the whole session)

1. **Read-only until approval.** Phases 1–5 are analysis only. Don't create, edit, move, or delete project files, and don't install packages, until the user approves a plan. The one exception is the analysis report described in Phase 7.
2. **Evidence or it didn't happen.** Every claim about the code must cite a file path, and line numbers where useful (e.g. `src/api/auth.py:42-67`). If you didn't verify something, say "unverified" or "inferred".
3. **Be brutally honest.** Explicitly flag anything that is fake, placeholder, mocked, hard-coded, dead, contradictory, or only *looks* finished, e.g. UI buttons with no handler, endpoints returning dummy data, `TODO`s inside "complete" features, docs that describe features that don't exist. Don't polish over problems.
4. **No secrets.** Don't print, copy, or send the contents of `.env`, key files, tokens, or credentials. You may note which variables are *required*, by name only.
5. **No destructive or outward actions without asking.** That means no `git push`, `git reset --hard`, force operations, database drops or migrations against real data, deployments, or anything that calls paid or external APIs.
6. **Respect the "do not change" list** in the Project Brief.
7. **Stay in scope.** Recommend improvements that serve the stated goal. Don't propose rewriting the stack unless the current one blocks the goal, and if you do, justify it with evidence.

---

### 2. Phase 1: Reconnaissance (fast map of the territory)

Do these and keep notes:

1. **Read the project's own guidance first:** `README*`, `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING*`, `docs/`, any PRD/spec/design files, `.github/` workflows, issue templates.
2. **Map the structure:** directory tree (skip `node_modules`, `venv`, `dist`, `build`, `.git`), and the role of each top-level folder.
3. **Identify the stack:** read the manifests (`package.json`, `requirements.txt`, `pyproject.toml`, `pom.xml`, `go.mod`, `Cargo.toml`, `Dockerfile`, `docker-compose.yml`, etc.). Note language versions, frameworks, key libraries, and scripts (`dev`, `build`, `test`, `lint`).
4. **Find entry points:** server start file, frontend root, CLI main, routers, background jobs, cron tasks.
5. **Configuration:** list every environment variable the code reads (names only) and say whether a `.env.example` documents it.
6. **History:** run `git log --oneline -50` and `git status`. Note recent focus areas, half-finished branches, and uncommitted work. If it isn't a git repo, say so.
7. **Debt markers:** search for `TODO`, `FIXME`, `HACK`, `XXX`, `NotImplemented`, `pass  #`, `console.log`, `print(` debug lines, `mock`, `dummy`, `fake`, `placeholder`, `lorem`, `hardcoded`, `localhost`, and commented-out blocks.

For a large repo, use parallel read-only exploration subagents for broad sweeps (e.g. one for backend, one for frontend, one for tests/config), then combine their findings yourself.

---

### 3. Phase 2: Deep Understanding

Build a real mental model, not a file list:

1. **Architecture:** components, how they talk (REST/GraphQL/websockets/events), where state lives, auth flow. Produce a simple text or Mermaid diagram.
2. **Data model:** every entity/table/collection, key fields, relationships, and where validation happens (or doesn't).
3. **Core user flows:** trace 3–5 of the most important flows end to end (e.g. *sign up → log in → create X → view X*). For each, list the files touched in order and note where the flow breaks or is incomplete.
4. **Feature inventory:** a table of every feature the project appears to have or claims to have (from the UI, routes, README, and docs), each with a status:

| Feature | Status | Evidence (file:line) | Notes |
|---|---|---|---|
| e.g. User login | ✅ Complete | `auth/routes.py:10-58` | Works, but no rate limiting |
| e.g. Password reset | 🟡 Partial | `auth/reset.py:5` | Email sending is a `TODO` |
| e.g. Admin dashboard | 🎭 Fake/Mocked | `Dashboard.vue:30` | Uses hard-coded array |
| e.g. Search | ❌ Broken | `search.js:22` | Wrong field name, always empty |
| e.g. Export to CSV | ⬜ Missing | README claims it | No code exists |

Status key: ✅ Complete · 🟡 Partial · 🎭 Fake/Mocked · ❌ Broken · ⬜ Missing (claimed or expected but absent)

---

### 4. Phase 3: Verify by Running (evidence beats reading)

**Ask before this phase** if it needs installing dependencies, creating a database, real API keys, or anything slow or costly. Otherwise:

1. Install and build using the project's own scripts. Record the exact commands and any errors.
2. Run the test suite. Report pass/fail counts and an honest estimate of coverage: which important modules have no tests at all.
3. Run the linter and type-checker if configured. Summarise the error counts by category; don't dump the raw output.
4. Start the app if possible and smoke-test the core flows from Phase 2. Note anything that crashes, errors in the console, or behaves differently from what the code suggests.
5. If something can't run (missing secrets, services, hardware), say exactly what is blocking it and how the user can unblock it.

Every "it works" claim must come from something you actually ran.

---

### 5. Phase 4: Gap Analysis

Classify findings into these buckets. Each item needs **evidence, impact, and effort**.

**A. Unfinished: started but not done.** Stubs, `TODO`s, partial flows, mocked data that should be real, UI with no backend or backend with no UI.

**B. Broken: exists but doesn't work.** Bugs, failing tests, crashes, wrong logic, dead links, schema mismatches between frontend and backend.

**C. Missing essentials: what a project of this type is expected to have.** Check each and mark Present / Partial / Absent:
- Input validation and error handling (frontend and backend)
- Authentication/authorisation correctness (who can access what)
- Security basics (injection, XSS, CSRF, secrets in code, CORS, rate limiting, password hashing)
- Loading, empty, and error states in the UI
- Responsive/mobile layout and basic accessibility (labels, contrast, keyboard navigation)
- Tests for the core logic
- Logging and meaningful error messages
- Setup docs: can a new developer run it in under 10 minutes from the README?
- `.env.example`, seed data, and a reproducible setup
- Deployment readiness (build scripts, config per environment, health check)
- Performance hot spots (N+1 queries, unbounded lists, huge bundles, missing pagination/indexes)

**D. Enhancements: new features or upgrades that build on what exists.** These should come from the project's purpose and users, not generic ideas. For each, explain *why this user would care*.

**E. Contradictions and integrity issues.** Docs vs code mismatches, duplicated logic that diverges, naming that lies, dead code, conflicting config.

---

### 6. Phase 5: Prioritise

Score every item from Phase 4 with a simple, transparent formula:

```
Priority Score = (Impact × Urgency) ÷ Effort
Impact:  1 (cosmetic) … 5 (core feature / data loss / security)
Urgency: 1 (nice someday) … 5 (blocks the stated goal or deadline)
Effort:  1 (< 1 hour) · 2 (half day) · 3 (1 day) · 4 (2–3 days) · 5 (1 week+)
```

**Worked example:**

| Item | Impact | Urgency | Effort | Score | Tier |
|---|---|---|---|---|---|
| Fix search returning empty (wrong field) | 4 | 5 | 1 | (4×5)÷1 = **20.0** | Must |
| Replace mocked dashboard data with real API | 4 | 4 | 3 | (4×4)÷3 = **5.3** | Must |
| Add password-reset email | 3 | 3 | 2 | (3×3)÷2 = **4.5** | Should |
| Dark mode | 2 | 1 | 2 | (2×1)÷2 = **1.0** | Could |

Tiers: **Must** (score ≥ 5, or any security/data-loss issue regardless of score) · **Should** (2–5) · **Could** (< 2) · **Won't (for now)**, listed with a reason.

Also note **dependencies**: which items must be done before others.

---

### 7. Asking the User Questions (read carefully)

The user is present and willing to answer. Use questions to remove real uncertainty, not to hand off thinking you could do yourself.

**When to ask:**
- **Checkpoint 1 (after Phase 2):** confirm your understanding of the project's purpose, users, and goal, especially any Project Brief fields you inferred.
- **Checkpoint 2 (before Phase 3):** permission for anything that installs, costs money, needs secrets, or touches a real database.
- **Checkpoint 3 (after Phase 5):** confirm priorities and which items to plan in detail.
- **Any time** you hit a decision that is genuinely the user's call: product behaviour, business rules, design direction, trade-offs between options, or anything irreversible.

**Do NOT ask** about things you can answer by reading or running the code, or about choices with an obvious conventional default. Pick the default and state the assumption instead.

**How to ask:**
1. Use the interactive question tool (`AskUserQuestion`) if it's available. Otherwise ask in plain text.
2. Batch questions: **at most 4 at a time**, most important first.
3. Make each question self-contained: briefly say what you found that raised it (with a file reference).
4. Offer 2–4 concrete options, put your **recommended option first**, and say why in one line.
5. Prefer multiple choice over open-ended. Use open text only when options can't be listed.
6. **Wait for the answer** before acting on anything that depends on it. Keep working on parts that don't depend on it.
7. If the user says "you decide", choose, and record the decision and your reasoning in the report's **Assumptions & Decisions** log.
8. If the user doesn't know, choose the safest reversible option and log it.

**Example of a good question:**
> In `api/orders.py:88` orders are deleted permanently, but `models.py:40` has an unused `is_deleted` field, so soft-delete looks like it was planned. How should deletion work?
> - **Soft delete (Recommended):** keeps history, reversible, uses the existing field
> - Hard delete: simpler, but data is gone for good
> - Soft delete plus an admin "purge" action after 30 days

---

### 8. Phase 6–7: Deliverables

Create **one** file: `docs/PROJECT_ANALYSIS.md` (create `docs/` if needed; this is the only file you may write before approval). Structure:

1. **Executive summary:** 5–8 bullets: what the project is, how complete it really is (give an honest % estimate with reasoning), the top 3 risks, the top 3 opportunities.
2. **How to run it:** exact verified commands, required env var names, known blockers.
3. **Architecture overview:** diagram plus a short explanation.
4. **Data model:** entities and relationships.
5. **Feature inventory table** (from Phase 2, updated with Phase 3 results).
6. **Findings by category** A–E, each item with evidence, impact, and effort.
7. **Prioritised backlog:** the scored table, tiered, with dependencies.
8. **Recommended next 3–5 items:** for each: goal, files to change, approach, acceptance criteria ("done when…"), tests to add, risks.
9. **Assumptions & Decisions log:** everything you assumed or the user decided.
10. **Open questions:** anything still unanswered.

Then in chat, give a **short** summary (max ~15 lines): the completion estimate, the top 5 backlog items, and the questions for Checkpoint 3. Don't paste the whole report into chat.

---

### 9. Phase 8: Implementation Loop (ONLY after the user approves specific items)

For each approved item, one at a time:

1. Restate the item and its acceptance criteria. Confirm the approach if anything is ambiguous.
2. Write or update tests first where practical.
3. Make the smallest clean change that meets the criteria. Follow the project's existing style and patterns.
4. Run tests, lint, and build, and verify the feature manually if it has UI. **Show the evidence** (command plus result) before calling anything done.
5. Update `docs/PROJECT_ANALYSIS.md` (mark the item done) and the README if setup or usage changed.
6. Summarise what changed (files plus one line each) and **ask before committing**. Never push unless asked.
7. If you discover new problems along the way, add them to the backlog. Don't silently fix unrelated things.

---

### 10. Definition of Done for This Session

- [ ] I can explain the architecture and every core flow, with file references.
- [ ] Every feature has an honest, verified status.
- [ ] Every "works" claim is backed by something actually run.
- [ ] All fake, mocked, contradictory, or broken parts are explicitly flagged.
- [ ] The backlog is scored, tiered, and dependency-ordered.
- [ ] User decisions were asked, not guessed, and are logged.
- [ ] `docs/PROJECT_ANALYSIS.md` exists and is accurate.
- [ ] No code was changed without approval.

Begin with Phase 1 now. Don't ask any questions before you've read the codebase, unless you literally can't find or open the project.

## PROMPT END

---

### Optional add-ons (append to the prompt when relevant)

- **Hackathon / demo deadline:** *"Optimise for a working, impressive demo by [date]. Prefer finishing and polishing existing features over adding new ones. Flag anything a judge would notice is fake."*
- **Client project:** *"Treat the client's requirements in [file/link] as the source of truth. Produce a requirement-by-requirement compliance table (Met / Partial / Not met)."*
- **Portfolio / job search:** *"Prioritise what makes this repo impressive to a recruiter in 2 minutes: README quality, a live demo, tests, clean commit history, and one standout feature."*
- **Security focus:** *"Run a dedicated security pass (auth, injection, secrets, dependencies with known CVEs) and put security findings in their own section."*
- **Second opinion:** *"After writing the report, start a fresh subagent that hasn't seen your reasoning, give it only the repo and the report, and ask it to find claims that are wrong or unsupported. Fix what it finds."*
