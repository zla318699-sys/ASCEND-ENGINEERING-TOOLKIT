# 40 — Kahoot

Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://kahoot.com/
- Current evidence: https://kahoot.com/
- Current retrieval: public landing page text retrieved. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 200; final URL https://kahoot.com/. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

Public landing retrieval showed education/teacher/student paths and navigation to discover, study, play, make and join. It listed flashcards, study groups and exam prep. Actual interactive game and interface were not tested.

**Audience:** Classroom teachers, students, groups and organizations.

**UX principle and visual limits:** Offer a short, well-bounded class participation loop with a prominent state transition (waiting, attempting, submitted, feedback) not a cluttered screen. Preserve low-pressure and solo options.

## PROPOSED — original ASCEND adaptation

Classes / Exam Arena: a teacher-assigned single question checkpoint with protected class scope and anonymous aggregate insight after submission. Avoid public leaderboards by default, reward concept understanding over speed. Include an equal untimed individual practice mode.

**Candidate tools and skills:** Existing FastAPI/SQLAlchemy and React state; CSS/Motion only purposeful feedback; Vitest, isolated Pytest, Playwright, `ascend-learning-engine`, `ascend-motion-review`. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] Assigned learner can enter a checkpoint; unauthorized learner cannot view or submit it.
- [ ] Duplicate submit records one accepted attempt; timeout and paused/untimed states are clearly labeled.
- [ ] Learner sees own rubric and authorized aggregate; no other identifiable learner grade leaks.

## UNVERIFIED and rights

No game joined or created, no teacher or student login, no observed motion/3D, visual details, real mobile RTL, keyboard/AT or performance test.

Prior https://trust.kahoot.com/terms-and-conditions/ distinguishes service and user/marketplace rights; no blanket reuse permission. No copied Kahoot questions, presentations or brand.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.
