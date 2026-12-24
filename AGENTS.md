# AGENTS.md — ASCEND

1. Read README and docs/MASTER_BUILD_PLAN.md before work.
2. Never change another ASCEND repository without explicit authorization.
3. Keep credentials out of source, logs, screenshots and Git history.
4. Do not claim an external plugin/skill/MCP is installed merely because it appears in a registry.
5. Plan -> red test -> minimal implementation -> green test -> verify and document -> commit.
6. No paid APIs or unattended upgrades; audit licensing first.
7. ADE owns tokens, rules and motion; Figma owns layout and flows; resolve conflicts in Figma.
8. Treat original media from users as private; do not redistribute it.
9. Responsive RTL, keyboard accessible and prefers-reduced-motion modes must be tested.
10. GitHub repo stays private until approved otherwise.

## Technical-tool adoption (2026-12-24)
11. Read `registries/technical-tools.json` and `docs/TECHNICAL_TOOLCHAIN.md` before selecting animation, 3D, graph, editor, search, storage or QA tools. Match task IDs, named skills and role owners. A catalogue entry is NOT installation, activation or successful integration.
12. Reuse declared dependencies first; optional candidates require an approved isolated experiment with stable package provenance, transitive licence/security checks, exact version/lockfile, peer compatibility, regression tests, bundle/performance numbers and rollback plan. Do not use prerelease versions just because upstream source shows one. Avoid Motion/React Spring or Recharts/ECharts duplication. No paid cloud, no paid TipTap extensions, no Dexie Cloud or required hosted Storybook.
13. Maintain ADE authority, Arabic RTL, accessible static/non-WebGL fallback and low-RAM gates. No package installation, app edits or production deployment from toolkit changes. Preserve Astryx as the pinned optional reference.
14. Run baseline verifier and technical registry tests. Report metadata verification separately from package installation, integration and runtime proof; do not upgrade historical audit statuses without new evidence.
