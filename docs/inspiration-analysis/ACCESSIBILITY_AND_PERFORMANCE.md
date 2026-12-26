# Accessibility and performance — proposed release gates

**Not measured in this review.** Current app 0.3.1 manifest and changelog read only; changelog documents sticky/focus, exam and lesson fixes. Revalidate fresh baseline before any patch. Reference product claims not benchmarks.

- Responsive 320, 390/392, 768 and 1440px, Arabic RTL-first with LTR English terms/code via semantic direction; no horizontal overflow at 200% text or IME; focus stays visible and logical; sticky bars respect safe area.
- WCAG AA 4.5:1 normal text, 3:1 large/icon controls where applicable; semantic headings, names and focus-visible; axe and keyboard manual checks, real Android TalkBack if available. Do not claim screen reader from automated audit alone. No color-only meaning; no gesture-only actions. Status/errors live region; autocomplete/dialog combobox keyboard and focus return.
- Reduced motion and pause/step/replay for educational animation; no automatic audio. Static equivalence and GPU unavailable fallback. No idle/offscreen draws; flush resources on route exit; lazy-load 3D and do not make it required.
- Initial JS target ≤180 KB gzip (verify current baseline rather than claiming met); target LCP ≤2.5s, INP ≤200ms, CLS ≤0.1 under agreed mobile/lab profile; document hardware, viewport, CPU/network and exact run. Real timings not collected here. Targets subject to baseline/owner approval.
- Limited Windows RAM: available ≥1.5 GiB before any build/test, disk capacity verified, no user apps closed, no heavy downloads. Use synthetic data/isolated test DB fail-closed before any DB connection or migration; no normal DB fallback.
- PWA: demo account isolation, login/install tested on real Android if possible; offline capability explicit (installable ≠ offline); cache only authorized content, logout clears protected local cache; distinguish app runtime tests from simulated browser.
- No paid tooling or vendor synchronous service required. Log dependencies/unavailable tools, exact license/size/version/fallback, approvals; no unverified tests. See [Gates](ACCEPTANCE_CRITERIA.md).
