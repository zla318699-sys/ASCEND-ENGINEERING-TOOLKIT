# 42 — Moodle

Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://moodle.org/
- Current evidence: https://moodle.org/
- Supplementary official documentation: https://docs.moodle.org/502/en/Teaching_with_Moodle
- Current retrieval: public landing page text retrieved. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 403; final URL https://moodle.org/. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: scoped_license_identified.

## DOCUMENTED / OBSERVED

Current public homepage text and official teacher quick guide were retrieved despite prior automated HTTP 403. The guide describes teacher responsibilities, weekly/topic course sections, authentication/enrollment, course gradebooks, completion conditions and access restrictions. Not a live course test.

**Audience:** Teachers, learners, institute administrators and LMS developers.

**UX principle and visual limits:** Make course structure, enrollment, grading criteria and learning progression explicit, with permissions enforced by the underlying data model. Avoid hiding the prerequisite reason. No visual style or motion inspection.

## PROPOSED — original ASCEND adaptation

Classes / Class Details / Subject Lessons: original week/topic arrangement and server-side role scopes; sequential prerequisites, immutable learning event records, source-grounded grade explanations, an audited override where authorized. Keep chosen ASCEND stack; do not add Moodle as dependency.

**Candidate tools and skills:** Existing FastAPI/SQLAlchemy/Alembic/Postgres app, dedicated isolated test database only after safety gate, Playwright/Pytest; `ascend-learning-engine`, `security-best-practices`, `verification-before-completion`. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] Synthetic student sees only enrolled class; teacher only assigned classes; institute only tenant; direct API denied if unauthorized.
- [ ] Completion is based on approved rubric or explicit audited override, not merely page view unless specified.
- [ ] Locked activities explain prerequisites without leaking data, and all grading events have stable attempt IDs.

## UNVERIFIED and rights

No course login, role changes, live grade edits or security tests. Prior 403 does not establish site outage. No visual/motion/3D/RTL/a11y/mobile/performance test.

Registry identifies GPL for Moodle source https://github.com/moodle/moodle/blob/main/COPYING.txt; if code were reused, comply with exact version license, notices, source and derivative obligations. Branding/course material separate. No code reuse proposed.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.
