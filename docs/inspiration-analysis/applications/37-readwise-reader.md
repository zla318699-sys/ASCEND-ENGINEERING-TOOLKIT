# 37 — Readwise Reader

Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://readwise.io/read
- Current evidence: https://readwise.io/read
- Current retrieval: public landing page text retrieved. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 200; final URL https://readwise.io/read. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

The product page describes consolidating web and ebook reading, annotation/highlighting, PDF imports, feed subscriptions and transcript highlighting. The landing includes named inbox/mobile image links; these images and the reading application were not viewed.

**Audience:** Researchers, students and heavy readers.

**UX principle and visual limits:** Keep reading, highlighting and source navigation in one place, with resumable progress and a distraction-light reading mode. Actual styling, animation/3D and cross-device sync are untested.

## PROPOSED — original ASCEND adaptation

Library / Study: operate only on approved existing Drive documents. Store note and highlight offsets with stable learner, source file and page identifiers, preserve original file and distinguish PDF page from extracted OCR passage. Use a highlight-to-recall proposal that a student can edit; refuse to invent citation pages.

**Candidate tools and skills:** PDF.js if justified after current reader inventory, MiniSearch, Dexie for approved local metadata, TipTap notes; `source-evidence-guard`, `ascend-learning-engine`, `ascend-toolkit-governance`. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] Duplicate annotation save remains idempotent; original PDF hash identical before/after.
- [ ] Open a note and recover exact file/page; unreadable OCR is marked uncertain rather than generating unsupported text.
- [ ] A removed/unauthorized source fails safely and cached index respects learner permissions.

## UNVERIFIED and rights

No user data imported, no Reader account, no runtime annotation/reader test, no motion/3D/mobile/RTL/a11y or performance benchmark.

The prior registry records https://readwise.io/terms-of-service restrictions on commercial exploitation/resale of service material. No source extracts, UI, images, or Reader assets copied.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.
