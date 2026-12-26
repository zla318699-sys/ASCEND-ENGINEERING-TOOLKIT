# 38 — Goodnotes

Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://www.goodnotes.com/
- Current evidence: https://www.goodnotes.com/
- Current retrieval: public landing page text retrieved. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 200; final URL https://www.goodnotes.com/. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

Retrieved public navigation and feature labels identify handwriting, whiteboards, typed documents, PDF annotation, search, and collaboration. The site describes students/education and tablet-dependent work. Actual renders of editor tools were not inspected.

**Audience:** Students and educators, tablet-first professionals.

**UX principle and visual limits:** Keep an annotation spatially associated with its document rather than detached from its evidence. Make writing, typing and reviewing clear distinct modes. No observed visual design/animation claims.

## PROPOSED — original ASCEND adaptation

Library / Learning Studio / Mistake Notebook: a page-first PDF viewer with selection/keyboard annotations and optional pen drawing. Maintain immutable originals and a separate annotation layer; support a plain text alternative to drawing. Do not require large infinite canvas or 3D for note taking.

**Candidate tools and skills:** PDF viewer after dependency check, SVG/standard CSS annotations, existing TipTap for text, `ascend-design-system`, `ascend-learning-engine`, `source-evidence-guard`. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] At 392 px Arabic RTL, page and selection survive reload and annotation is keyboard accessible.
- [ ] Create, edit and remove only an owned annotation; original file contents remain unmodified.
- [ ] Store and retrieve by learner/file/page, deny cross-tenant access, retain a text representation for assistive technology.

## UNVERIFIED and rights

The visual UI, live handwriting, PDF annotation, collaboration, responsive layouts, motion/3D, screen-reader behavior and performance were not tested.

Prior https://www.goodnotes.com/terms-and-conditions addresses user content and an app license subject to marketplace/platform terms; individual templates and third-party content require rights review. No asset redistribution.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.
