# 43 — Perplexity

Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://www.perplexity.ai/
- Current evidence: https://www.perplexity.ai/help-center/en/articles/10354917-what-is-an-answer-engine-and-how-does-perplexity-work-as-one
- Current retrieval: official help/documentation fallback. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 403; final URL https://www.perplexity.ai/. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

Homepage current retrieval was one image (not inspected); earlier automated HTTP 403. Official help was retrievable and describes searching information, synthesizing responses and making sources available; it encourages independent source verification. No query was run.

**Audience:** Researchers and general information-seekers.

**UX principle and visual limits:** Make evidence visible alongside claims so users can independently inspect a source. Do not turn a citation into proof by appearance alone. Citation UI/visual styles and motion unverified.

## PROPOSED — original ASCEND adaptation

Ask / Library: original source-grounded tutor restricted to authorized StudyGuide/Exams/ExamsSolutions. Inline source/page references, compact evidence drawer and a clear unsupported/conflicting-source state. Explain one chunk then ask for recall. No paid external API or default public-web substitute.

**Candidate tools and skills:** MiniSearch/approved source index and `source-evidence-guard`, `ascend-learning-engine`, `ascend-design-system`; Vitest/Pytest and Playwright for evidence and access checks. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] Supported seeded claim resolves correct authorized file and exact page; conflicting or absent evidence yields explicit abstention.
- [ ] Citation links are keyboard reachable and accessible; no cross-tenant source is indexed or exposed.
- [ ] A question follow-up keeps source context without exposing answers before submission.

## UNVERIFIED and rights

No search or live answer test, paid API not used. Homepage sparse/previous 403 are retrieval constraints only. Motion/3D/visual/mobile/RTL/a11y and performance untested.

Registry https://www.perplexity.ai/en-GB/hub/legal/terms-of-service records limited service access/display rights, not wholesale UI/content reuse; independent source rights also apply.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.
