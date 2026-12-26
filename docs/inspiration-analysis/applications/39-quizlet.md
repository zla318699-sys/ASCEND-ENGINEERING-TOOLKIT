# 39 — Quizlet

Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://quizlet.com/
- Current evidence: https://help.quizlet.com/hc/en-us/articles/360030841732-Studying-on-Quizlet
- Current retrieval: official help/documentation fallback. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 200; final URL https://quizlet.com/. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

The homepage failed in the web retrieval despite historical HTTP 200. Official help was accessible and documents flashcards, progressively challenging Learn questions, Test, several practice activities and material-derived practice tests. Many features have subscription limits; no live set was opened.

**Audience:** School/college learners, teachers preparing practice materials.

**UX principle and visual limits:** Give each mode a distinct purpose (retrieval, guided practice, timed exam). Prioritize understanding and spaced review rather than only speed or streaks; actual visual transitions and question UI were not observed.

## PROPOSED — original ASCEND adaptation

Review / Exam Arena / Mistake Notebook: build original prompt sets only from authorized subject PDFs. Recall starts with a question and no answer; wrong attempts queue a targeted retry after feedback with configurable 1/4/7/14/30/60-day intervals and a written or multiple-choice format. Separate graded exams from forgiving review mode.

**Candidate tools and skills:** `ascend-learning-engine`, `active-recall-spaced-repetition`, `source-evidence-guard`, answer evaluator; Vitest and isolated Pytest for deterministic scheduling/grading; no Quizlet API or copied deck. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] One incorrect response records source/concept/mistake and schedules a targeted retry; replay does not grant extra XP or review.
- [ ] Answer and rubric are undisclosed until submission; submitted grade matches approved source evidence.
- [ ] Exam timer and progress survive reload; review mode is not forced timed; duplicate attempts do not distort mastery.

## UNVERIFIED and rights

Homepage retrieval failure is tool-specific, not proof service offline. No logged-in live activity or visual/motion/3D/mobile/RTL/a11y tests. No subscription or content copying.

Prior https://quizlet.com/tos restricts premium redistribution and access; no copying third-party decks, questions or graphics. Existing rights audit only.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.
