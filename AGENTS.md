---
description: Workspace-only authoring principles for technical study notebooks and keypoints in ai-fullstack-notes.
---

# Study Notebook Authoring Rules (Workspace-Only)

> **Scope Boundary**: These rules apply **only** to learning notes (`*.ipynb` and `keypoints.md`) inside this repository (`ai-fullstack-notes`). They are strictly project-scoped and must not be treated as global defaults or applied to unrelated production codebases.

When creating, refactoring, or summarizing course/tech-stack notebooks (`*.ipynb`) and `keypoints.md` in this repository, follow these principles:

## 1. Structure & Mental Model First
- Lead with architecture, data flow, and system boundaries (e.g., directory trees, request lifecycles, comparison tables) before showing code.
- Keep code snippets focused and minimal: every code cell should clarify a real concept or idiom, never bloat notebooks with heavy mock scaffolding, long inline-CSS demos, or fake framework simulators just to make a cell runnable.
- Every executable code cell must be self-contained and idempotent (runnable in any order and safe to re-run without relying on hidden top setup cells).

## 2. Code Retention Policy (Mainstream vs. Legacy)
- **Mainstream / high-frequency stacks & libraries** (e.g., Git branching/conflicts, Python idioms/decorators/types, SQL/ORM, FastAPI/Pydantic, JS/TS DOM/`fetch`/`async-await`, React JSX/`props`/`useState`, Docker, GitHub Actions): **retain key code patterns and core syntax** so the notes support both understanding and practical use.
- **Legacy, low-frequency, or transitional tools** (e.g., Sass, Bootstrap, verbose static HTML tables, Selenium boilerplate, CDN Babel setup): **do not include lengthy syntax blocks**; keep 1–3 concise lines explaining what problem they solved and what modern stack replaces them (e.g., native CSS / Tailwind + shadcn/ui, Playwright, Vite/Next.js).

## 3. Answer "When to Use" & Wiring Boundaries
- Highlight **when to use vs. when to avoid** (e.g., `GET` vs. `POST`, `localStorage` vs. `Session`, Django vs. FastAPI) and **how modules wire together** (e.g., `INSTALLED_APPS` + `include()`, `<input name>` ↔ backend dict, `Frontend fetch ⇄ Backend API ⇄ DB`).
- Skip memorizing one-off CLI scaffolding commands or exhaustive tag/attribute dictionaries; focus on debugging intuition and common pitfalls.

## 4. Cross-Stack Mapping & Key Q&A
- Map new concepts onto previously learned mental models (e.g., Migrations ≈ Git for schemas, `GET ?q=` ≈ SQL `WHERE`, Django Forms ≈ FastAPI Pydantic).
- Capture genuine conceptual confusion and follow-up questions in a concise **`💡 关键 Q&A 速查`** section at the end of the notebook rather than duplicating lecture transcripts.
