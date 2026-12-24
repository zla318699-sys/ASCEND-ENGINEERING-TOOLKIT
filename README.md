# ASCEND Engineering Toolkit

> Private tooling repository for **ASCEND STUDY** (Botanical Luxury / Quiet Premium UI, Arabic RTL, Web + PWA).

**Owner:** zla318699-sys  ·  **Created:** 2026-12-23  ·  **Status:** bootstrap configuration and design reference — **not an installed toolchain**.

## Contents
- `registries/repositories.json`: 43 curated upstream repository references; **not forks or vendored source**.
- `registries/technical-tools.json`: 15 visual/learning/QA tools mapped to npm packages, licences, adoption gates, skills, agents and 75-task plan IDs.\n- `docs/TECHNICAL_TOOLCHAIN.md`: adoption guide and upstream evidence; no npm installation or runtime verification.\n- `registries/skills.json`: 15 candidate skills; host-specific installation required.
- `registries/plugins.json`: 9 plugin references, never copied access tokens.
- `registries/mcp-servers.json`: 11 MCP references (disabled until individually configured).
- `design-tokens/palettes.json`: six user-supplied palette systems.
- `design-preview/index.html`: interactive standalone **concept**, not application runtime.
- `docs/VIDEO_DESIGN_NOTES.md`: analysis of six uploaded inspiration videos.
- `docs/MASTER_BUILD_PLAN.md`: sequential phase/task blueprint.
- `skills/`: four original project-specific skill documents.
- `scripts/`: conservative, opt-in PowerShell utilities.
- `agents/engineering/`: fourteen role definitions, each with its responsibilities, inputs, outputs, tools, model needs, failure handling, evaluation and handoff.
- `docs/TOOLCHAIN_AUDIT.md`: what of all this was really available, called and proven on 2026-12-23. The same facts are in the `audit` part of each registry entry.
- `scripts/verify.py`: checks the registries, the agents and the absence of secrets with Python alone (read-only).

## Workflow
Run `powershell -File scripts/verify.ps1` to validate registry JSON and file presence (read-only). Where there is no PowerShell, `python3 scripts/verify.py` does the same and also refuses an entry that claims to be used without evidence. `scripts/install.ps1` defaults to dry-run and never installs network dependencies. For actual deployment, review each catalog item, licenses and official instructions separately. For the requested 15 tools see [technical toolchain](docs/TECHNICAL_TOOLCHAIN.md); run `python3 scripts/verify.py` and `python3 -m unittest discover -s scripts -p 'test_technical_tools.py'` before proposing changes.

## Astryx
`meta/astryx` is included in the upstream registry as a **MIT-licensed optional React 19 design-system candidate**, not automatically installed. Compare its StyleX styling with our Tailwind v4 and ADE constraints before adoption. Reference: https://github.com/meta/astryx

## Engineering rules
- Keep existing React 19, TS, Vite, Tailwind v4, FastAPI, SQLAlchemy, Alembic, PostgreSQL 17, Vitest and Pytest stack unchanged unless approved.
- No paid subscriptions, paid API use, automatic downloads, tracking secrets, or unauthorized changes.
- Test-first, evidence-first and small scoped commits; default no code execution or network from registry files.
- Preserve Arabic RTL, accessibility and reduced-motion support; 110–240ms UI transitions only when appropriate.
- Keep user-uploaded media private: this repo documents video themes but intentionally does not publish original uploaded recordings or images.

The six-theme interactive preview is an **original reference mockup** with sample data. It is not the completed ASCEND application.

## Optional Astryx submodule
The pinned Git submodule now lives at `external/astryx` (upstream `meta/astryx` commit `451e6df8ff6cb5f3d0a2627bbdf8fb2922cde01b`). It is **not downloaded by default**. This upstream repository is large; check disk space, RAM, upstream license and compatibility before optionally running:

```bash
git submodule update --init external/astryx
```

Do not run `--recursive` or initialize all 43 upstream references automatically. The toolkit is intended to stay lightweight.
