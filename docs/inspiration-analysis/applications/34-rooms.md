# 34 — Rooms

Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://rooms.xyz/
- Current evidence: https://rooms.xyz/help
- Current retrieval: official help/documentation fallback. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 200; final URL https://rooms.xyz/. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

The public homepage retrieval exposed room/user search and image/feature links, but not useful detailed product text. The official help article was readable; it describes room geometry, object positioning across three axes, a model editor, coded movement/animation frames and preview/edit modes. It also documents desktop web and iOS workflows; Android and mobile browsers are not recommended/supported in that article. These are documented features only, not observed scene rendering.

**Audience:** Spatial creators, casual game/room builders, and people exploring programmable spaces.

**UX principle and visual limits:** A compact place to explore contextual objects instead of a menu full of unrelated activities. Separate inspection/preview from editing. Actual colors, typography, render style, motion behavior and WebGL frame rates were not visually inspected.

## PROPOSED — original ASCEND adaptation

Memory Palace / Learning Studio / Look Studio: design an original Botanical room with a switch, router, desk and server cabinet mapped to syllabus concept IDs. Selecting a hotspot shows a short source-grounded prompt; the student predicts an outcome, submits an answer, and receives feedback. Keep settings separate from actual curriculum state. Use a semantic 2D hotspot list as the default mobile path; never require a 3D scene for the lesson.

**Candidate tools and skills:** Three.js / React Three Fiber / Drei only after a measured, lazy-loaded trial; Motion/CSS for accessible focus and panel state; `ascend-learning-engine`, `ascend-motion-review`, `educational-motion-review`, `ascend-design-system`. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] Every hotspot is reachable and operable by keyboard, touch and screen reader in the 2D equivalent.
- [ ] Both variants resolve the same concept ID and attempt; reloading/replaying does not add mastery or rewards twice.
- [ ] Reduced motion disables decorative movement; the scene is lazy loaded, pauses offscreen, and has zero idle draws in the static fallback.

## UNVERIFIED and rights

No room was opened or edited, no animation/3D runtime sampled, no account used, and no asset copied. No actual mobile, Arabic RTL, accessibility or performance tests. The source's Android caveat is a design warning, not an independent test.

Service and community works remain protected. The terms link in the existing registry is https://rooms.xyz/terms; do not transfer room designs, models, code or artwork.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.
