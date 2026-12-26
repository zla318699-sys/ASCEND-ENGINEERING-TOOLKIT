# Acceptance criteria — proposed, not executed by this research

| Gate | Future measurable verification | Fail action |
|---|---|---|
| G01 source and approvals | exact baseline, current registry/license scope, approved task, no unlicensed assets/secrets/paid services; no Google Stitch | stop out-of-scope work |
| G02 data & isolation | dedicated disposable test DB rejects absent/configured app targets before connect/migration; two tenants x roles reject unauthorized API/cache | no DB integration / no release |
| G03 learning state | fixture Switching chapter: explain small chunk→stop→recall→submit→correct→link prior concept; answer hidden until attempt; source page matched | fail if unsupported claim or early reveal |
| G04 idempotence & review | same attempt ID replay produces exactly one attempt/event/review/XP; configurable due intervals 1/4/7/14/30/60 days; fake clock, no invented stats | repair before UI progress |
| G05 mobile / RTL | 320/390/392/768/1440; keyboard, 200% text, Arabic and embedded English, IME; no overflow/focus occlusion, 30-question timer readable | remediate only reproduced defects |
| G06 accessibility | axe no critical/serious violations in approved flows; normal text ≥4.5:1, keyboard and real screen reader if available; focus restored, labels, status | document physical device unavailable explicitly |
| G07 motion and simulation | deterministic synthetic STP lower priority then MAC tiebreak, ports/table/graph agree; reset/pause/step/replay; reduced motion and no-WebGL alternatives equivalent | no 3D-only or misleading effect |
| G08 performance | approved profile, initial JS ≤180KB gzip target, LCP ≤2.5s/INP ≤200ms/CLS≤0.1 targets; no idle offscreen GPU and playback optional; memory/disk gates | compare baseline and explain deviations, no hidden heavy build |
| G09 PWA / reliability | validate physical phone if available; demo login, install, offline capability accurately labeled, protected cache clears on logout; network error retry avoids duplicate attempt | not claim install equals offline |
| G10 app design | original design: ADE tokens / Figma layout; six palettes and nine styles, contrast, one primary action above fold; no copied reference scene, labels or art | refuse visual clone; maintain fallback |

For research-only delivery, required checks are 64 unique individual files, correct current classifications, valid JSON/relative links, preserved prior registry/refs including Astryx, documentation-only diff, no obvious secrets/media, private branch and Draft PR (not merged). No application acceptance test run here. Report each unmet gate honestly.
