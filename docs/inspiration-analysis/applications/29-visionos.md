# 29. visionOS

- Registered URL: https://developer.apple.com/visionos/
- Public source inspected: https://developer.apple.com/visionos/
- Evidence class: DOCUMENTED (official landing-page content); full runtime UNVERIFIED
- Audience: Developers designing spatial computing experiences.

## Evidence

Apple describes separate windows, volumetric 3D content and transitions between shared and more immersive spaces. Documentation illustrates the concepts with linked images; hardware/live interaction not tested.

## Original ASCEND application (PROPOSED)

Look Studio and Simulation: distinct original visual layers for information depth, with clear primary reading panel and optional isolated spatial content. Do not make depth required to navigate lesson controls; ADE owns visual tokens and Figma owns layout. CSS/SVG first.

## Candidate tools and skills (not installation)

CSS/Motion; Three, React Three Fiber and Drei only lazy-loaded with measured need; `ascend-design-system`, `ascend-motion-review` and `educational-motion-review`.

## Proposed acceptance criteria (not yet executed)

All learning tasks and hotspots available in semantic 2D controls without 3D; 320–1440px responsive, keyboard and screen reader navigation, static fallback in reduced motion and unsupported GPU. UI transitions 110–240ms; no offscreen 3D frame processing.

## Rights and cost

Scoped Apple Design Resources license is limited to mockups for named Apple operating systems, not permission to reuse those assets in a web PWA. [License PDF](https://developer.apple.com/support/downloads/terms/apple-design-resources/Apple-Design-Resources-License-20230621-English.pdf) from prior audit; no Apple assets, icon set or code copied.

## Scope and limitations

- Reviewed: 2026-12-26. Existing registry `registries/inspiration-library.json` records a prior unauthenticated direct GET of the registered URL with HTTP 200 and no guarantee of full access. This review retrieved public official page text via a web reader; it did not repeat raw HTTP status checks.
- DOCUMENTED describes public official claims; PROPOSED describes original ASCEND concepts and future acceptance gates. No visual screenshot inspection, authenticated application runtime, performance, audio playback, 2D/3D motion, loading/error/empty state, RTL, screen reader or physical mobile-device test was performed. No purchases, account or payment setup.
- Preserve existing registry rights evidence; this report authorises no asset reuse. Verify current free plan, exact package/version and license before adoption. No installation, code copy, production change or deployment.
