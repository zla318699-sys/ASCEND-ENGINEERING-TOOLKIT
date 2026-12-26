# 44 — ChatGPT

Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://chatgpt.com/
- Current evidence: https://chatgpt.com/
- Current retrieval: public landing page text retrieved. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 200; final URL https://chatgpt.com/. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

OBSERVED public page text/controls only: composer inputs, login/signup prompts, controls marked as requiring login, retry and clear-chat options. This confirms a dialogue-oriented entry point; no prompt was submitted and no live output was observed. Rendered colors or visual hierarchy not inspected.

**Audience:** General users, students, professionals.

**UX principle and visual limits:** A single conversational entry action with recoverable failure and visible context controls; scope each tutoring turn instead of filling a lesson screen with excessive actions. Actual tool availability, response quality and animation behavior not proven.

## PROPOSED — original ASCEND adaptation

Ask / Study: original guided tutor preserves current authorized lesson step, explains a small source-grounded chunk, waits for student's recall answer, corrects it and links prior concept before moving forward. Provide explicit retry for response failure without duplicate attempt; never expose hidden answers.

**Candidate tools and skills:** Existing React state, FastAPI source/attempt events, optional TipTap rich source excerpts, `source-evidence-guard`, `active-recall-spaced-repetition`, answer evaluator; Playwright/Vitest. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] Reload preserves only authorized thread/lesson and pending question; response failure recovers with one event per attempt.
- [ ] Answer remains inaccessible before submission; source mismatch handled via abstention and prompt feedback.
- [ ] 392 px Arabic/Latin technical text, keyboard controls and IME function without clipped composer; empty and error states preserve usable next action.

## UNVERIFIED and rights

No live response, file upload, model or account access, paid API, visual screenshot, motion, 3D, accessibility, RTL or phone/performance test.

Existing official source https://openai.com/policies/terms-of-use/ reserves service ownership separately from output rights; no assumption of UI, logos or third-party content rights. No design or branding copied.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.
