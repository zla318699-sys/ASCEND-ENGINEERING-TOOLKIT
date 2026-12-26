# 27. Motion (planner)

- Registered URL: https://www.usemotion.com/
- Public source inspected: https://www.usemotion.com/
- Evidence class: DOCUMENTED (official landing-page content); full runtime UNVERIFIED
- Audience: Individuals and teams organising projects, deadlines and tasks.

## Evidence

Official product page describes a planner that considers task duration, priority, deadlines and dependencies and automatically schedules work. The reported optimisation and AI capabilities were described by vendor, not tested.

## Original ASCEND application (PROPOSED)

Week Plan: original deterministic rescheduler respecting available study time, dependencies, fixed exam slots and review due dates. Show before/after plan and ask for confirmation before saving. This does not require the Motion planning service, which is distinct from the Motion animation library.

## Candidate tools and skills (not installation)

Dexie, Vitest and Playwright; Motion animation only for accessible UI transitions; `ascend-learning-engine` and `test-driven-development`.

## Proposed acceptance criteria (not yet executed)

Identical fixture and time input produce identical schedule; deadline/conflict shown without silently dropping tasks; unavailable prerequisite cannot be scheduled ahead; reject plan preserves prior state and no external calendar writes.

## Rights and cost

Prior proprietary service IP terms [official terms](https://www.usemotion.com/legal/terms-of-service); only a free trial advertised, not verified. No proprietary planner algorithm or visual assets copied.

## Scope and limitations

- Reviewed: 2026-12-26. Existing registry `registries/inspiration-library.json` records a prior unauthenticated direct GET of the registered URL with HTTP 200 and no guarantee of full access. This review retrieved public official page text via a web reader; it did not repeat raw HTTP status checks.
- DOCUMENTED describes public official claims; PROPOSED describes original ASCEND concepts and future acceptance gates. No visual screenshot inspection, authenticated application runtime, performance, audio playback, 2D/3D motion, loading/error/empty state, RTL, screen reader or physical mobile-device test was performed. No purchases, account or payment setup.
- Preserve existing registry rights evidence; this report authorises no asset reuse. Verify current free plan, exact package/version and license before adoption. No installation, code copy, production change or deployment.
