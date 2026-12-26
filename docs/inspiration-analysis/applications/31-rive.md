# 31. Rive

- Registered URL: https://rive.app/
- Public source inspected: https://rive.app/
- Evidence class: DOCUMENTED (official landing-page content); full runtime UNVERIFIED
- Audience: Designers and developers creating responsive interactive graphics.

## Evidence

Official site describes vector editor, state machines and data binding, timeline and responsive layouts. It also documents semantics for accessibility, RTL localisation and 3D GPU canvas. These are documented capabilities only; renderer, asset authoring, pricing and accessibility not exercised.

## Original ASCEND application (PROPOSED)

Lesson/Mistake Notebook: original state machine idle → submitted → evaluated → retry/next; provide subtle 2D feedback and same textual result in static mode. UI state never controls answer correctness; backend evaluation and attempt events do. Do not reveal answer or animate success before evaluation.

## Candidate tools and skills (not installation)

CSS/SVG and Motion first; consider Rive only after targeted bundle, license and offline measurements. Vitest and Playwright, `ascend-learning-engine`, `ascend-motion-review` and `educational-motion-review`.

## Proposed acceptance criteria (not yet executed)

Keyboard submission transitions exactly once per valid attempt, answer hidden in idle state, retry reuses documented concept. Reduced-motion and screen reader expose same result. No duplicate animation on replay; measured animation package cost within approved baseline.

## Rights and cost

Prior scoped MIT runtime license [runtime LICENSE](https://github.com/rive-app/rive-runtime/blob/main/LICENSE), separate [editor terms](https://rive.app/docs/legal/terms-of-service) and community asset rights. Vendor says open source runtimes, but no actual package/license installation tested. No marketplace or example art used.

## Scope and limitations

- Reviewed: 2026-12-26. Existing registry `registries/inspiration-library.json` records a prior unauthenticated direct GET of the registered URL with HTTP 200 and no guarantee of full access. This review retrieved public official page text via a web reader; it did not repeat raw HTTP status checks.
- DOCUMENTED describes public official claims; PROPOSED describes original ASCEND concepts and future acceptance gates. No visual screenshot inspection, authenticated application runtime, performance, audio playback, 2D/3D motion, loading/error/empty state, RTL, screen reader or physical mobile-device test was performed. No purchases, account or payment setup.
- Preserve existing registry rights evidence; this report authorises no asset reuse. Verify current free plan, exact package/version and license before adoption. No installation, code copy, production change or deployment.
