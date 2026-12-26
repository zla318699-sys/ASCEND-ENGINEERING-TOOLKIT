# 23. Anki

- Registered URL: https://apps.ankiweb.net/
- Public source inspected: https://apps.ankiweb.net/
- Evidence class: DOCUMENTED (official landing-page content); full runtime UNVERIFIED
- Audience: Students and other people memorising difficult material.

## Evidence

Decks group cards; learners rate recall to schedule future reviews. Media and layout customisation are available; desktop and AnkiDroid are described as free, while iOS is a purchase. Public page describes a deck and review graphic; neither image nor card interaction was inspected.

## Original ASCEND application (PROPOSED)

Review, Mistake Notebook and Library: show a single source-linked Arabic recall prompt, then wait for an actual answer before evaluation and a configurable next due date (defaults 1/4/7/14/30/60 days where applicable). Keep source links and mistakes tied to the verified concept. Anki's scheduling method is not being replicated or claimed.

## Candidate tools and skills (not installation)

Dexie for local state, Vitest for scheduler/state tests and Playwright for keyboard flow; `ascend-learning-engine`, `ascend-design-system`, `test-driven-development` as guidance.

## Proposed acceptance criteria (not yet executed)

Using a seeded item, prove answer hidden before submission, source opens correct page, chosen rating produces exactly one durable schedule update, reload restores due cards, replay of same attempt does not double-count XP. Fake clock tests exact ASCEND-configured intervals; test mixed Arabic/English RTL and keyboard.

## Rights and cost

Scoped license: AGPL-3.0-or-later core with BSD-3-Clause contributions and other component-specific licenses; documentation and logo have distinct conditions. No reuse of its code, logo or decks proposed. [Official license](https://github.com/ankitects/anki/blob/main/LICENSE), read directly.

## Scope and limitations

- Reviewed: 2026-12-26. Existing registry `registries/inspiration-library.json` records a prior unauthenticated direct GET of the registered URL with HTTP 200 and no guarantee of full access. This review retrieved public official page text via a web reader; it did not repeat raw HTTP status checks.
- DOCUMENTED describes public official claims; PROPOSED describes original ASCEND concepts and future acceptance gates. No visual screenshot inspection, authenticated application runtime, performance, audio playback, 2D/3D motion, loading/error/empty state, RTL, screen reader or physical mobile-device test was performed. No purchases, account or payment setup.
- Preserve existing registry rights evidence; this report authorises no asset reuse. Verify current free plan, exact package/version and license before adoption. No installation, code copy, production change or deployment.
