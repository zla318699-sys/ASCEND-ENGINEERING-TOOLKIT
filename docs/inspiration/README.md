# ASCEND Inspiration Library V1.0

Status: reference catalogue, not implementation or permission to reuse assets. 54 named products/platforms (the previous count of 52 was incorrect), 10 design sources. See [registry](../../registries/inspiration-library.json).

## Execution plan
1. Inventory references and rights; retain all existing files.
2. Map screens to original design proposals and measurable tests.
3. Verify unique catalogue entries, read back committed files and inspect draft PR changed paths.
4. Owner reviews; no merge or production deployment.

## Screen routing and acceptance
All rows are proposals, not observations of current runtime. For each row apply writing-plans, verification-before-completion, test-driven-development for implementation, figma-use and figma-generate-design for layout, ascend-design-system for ADE, ascend-learning-engine for pedagogy, ascend-motion-review and educational-motion-review for animation, arabic-ux-microcopy for RTL. Use Playwright and axe-core on all relevant screens.

| Screen | References | Candidate tools | Acceptance |
|---|---|---|---|
| Today | Things 3; Finch; Apple Fitness+ | motion; three | One next action above fold; plant reflects persisted progress, not invented metrics |
| Study | Brilliant; StudyFetch | motion; @tiptap/react | Resume exact lesson step after reload; focus mode hides secondary panels |
| Library | NotebookLM; Readwise Reader | minisearch; dexie | Search authorized Arabic sources; open correct page; deny other tenant |
| Review | Anki; RemNote; Gizmo | vitest; motion | Answer hidden until submission; review due dates 1,4,7,14,30,60 days |
| Exams | Knowt; Quizlet | vitest; echarts | Timer survives reload; rubric matches known solutions |
| Week Plan | Structured; Sunsama; Motion (planner) | dexie; motion | Reschedule missed session without exceeding availability |
| Ask | NotebookLM; Khanmigo | minisearch; vitest | Cite source page or abstain; hints before answers |
| Your Level | Apple Fitness+; Duolingo | echarts | Every metric traces to real events; unknown state explicit |
| Classes | Moodle; Wayground | @playwright/test | Teacher/student/institute permissions enforced server-side |
| Look Studio | visionOS; Figma | Storybook; motion | Six palettes and nine style previews independently selectable; RTL and reduced motion |
| Memory Palace | Rooms; Monument Valley; Muse | three; @react-three/fiber; @react-three/drei | Explore concept hotspots; equivalent keyboard-accessible 2D fallback |
| Study Settings | Linear; Things 3 | motion; @axe-core/playwright | Preferences persist; keyboard and screen reader controls |
| Concept Map | Obsidian; Heptabase | @xyflow/react | Nodes open real concepts; zoom and keyboard navigation |
| Subject Lessons | Brilliant; Mimo | @xyflow/react; minisearch | Prerequisites and resume position reflect real state |
| Lesson | Brilliant; Khanmigo | @tiptap/react; motion | Explain one chunk, stop, recall, correct, link prior concept |
| Mistake Notebook | RemNote; Anki | dexie; minisearch | Group errors by concept and reason; retry updates mastery |
| Learning Studio | Labster; PhET | three; @react-three/fiber; lottie-web | Each experiment has objective, controls and static equivalent |
| Simulation | Cisco Packet Tracer; Complete Anatomy | three; @react-three/drei; @xyflow/react | STP election uses priority and MAC tie-break; replay deterministic |
| Class Details | Moodle; Wayground | echarts; @playwright/test | Assignments and analytics respect role and tenant |
| Sign In | Finch; Headspace | motion; @playwright/test | Mobile PWA install and demo login verified before educational changes |
| Break | Endel; Forest; Calm | motion; lottie-web | Timer accurate after backgrounding; audio opt-in |
| 404 | Linear; Raycast | @playwright/test | Recovery links work and preserve authorized navigation |

## Technical governance
Read AGENTS.md, docs/MASTER_BUILD_PLAN.md and registries/skills.json on main. Technical extension source: [PR #3](https://github.com/zla318699-sys/ASCEND-ENGINEERING-TOOLKIT/pull/3), [pinned registry](https://github.com/zla318699-sys/ASCEND-ENGINEERING-TOOLKIT/blob/aad82d6e7d0f553b290674bf1e6f5c6d9bbf2c49/registries/technical-tools.json). Do not assume merged or installed. Motion primary; React Spring only measured alternative; ECharts only if Recharts insufficient. Storybook dev-only. TipTap OSS, Dexie local, no paid cloud. Astryx remains optional reference. Context7 for API docs, Figma for layouts, GitHub for evidence, Playwright/Chrome DevTools for runtime, Mobbin for licensed reference browsing only. Verify host availability before use. No new dependencies in this PR.

## Rights and source evidence
The owner chose to complete this review without waiting for provider replies. RemNote and Focus To-Do remain partial, while LifeAt and Recent remain unresolved; these references are for inspiration only and no asset reuse is approved. See the [direct HTTP and rights audit](DIRECT_HTTP_AND_RIGHTS_AUDIT_2026-12-26.md), prior [follow-up](SOURCE_AUDIT_FOLLOWUP_2026-12-26.md) and [initial audit](SOURCE_AUDIT_2026-12-26.md), and the [registry](../../registries/inspiration-library.json). All 64 original URLs received an unauthenticated direct GET: 60 HTTP 200, 1 HTTP 202, 3 HTTP 403; see the report for the test context and limitations. Rights evidence: 9 scoped licenses, 51 official terms or rights evidence reviewed, 2 partial, and 2 unresolved. These categories are not permission to reuse assets. Godly redirects to Recent, which its official information page identifies as the successor; the original URL remains recorded. Lottie, Figma, PhET, Refero, Landbook and other sources have material asset-specific restrictions. Preserve original URLs; do not copy third-party screenshots, logos, audio, models or source code without separately verified rights.

## Global acceptance gates
ADE owns tokens and motion; Figma owns layout/flows. Botanical Luxury default; six palettes and nine style previews. Arabic RTL and English LTR; 320–1440px responsive, no horizontal overflow; WCAG AA contrast, keyboard access, reduced motion. Motion 110–240ms typical, pause/replay educational motion; lazy 3D and static fallback. Verify no idle render and no regression in measured bundle; initial JS target 180KB gzip subject to baseline and approval. Free-only, source-grounded learning, no fabricated stats, isolated demo, tenant isolation. Run Vitest, Pytest, Playwright, axe-core and record actual outputs; measure mobile PWA and low-RAM performance. Preserve existing architecture and approval gates. No deployment or merge without owner approval.

## Comparative research extension

See [ASCEND Inspiration Analysis Library](../inspiration-analysis/README.md) for 64 individual documentary analyses, exact evidence/limitations, the expanded [22 screen matrix](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md), and original, unimplemented proposals. This supplements the prior rows and rights audit without replacing them.

## قرارات الشاشات بعد فحص V4

يتبع هذا الجدول المكمّل ترتيب الصفوف الأصلية أعلاه. يفتح رقم المسار المبادئ وتبرير الاختيار والسلوك المقترح واختبار القبول. كل أولوية **PROPOSED**، والوصول إلى مرجع أو إطار لا يثبت تشغيل ميزة. راجع [سجل الفحص](../inspiration-analysis/ACCESS_LEDGER.md) قبل استعمال دليل قديم. أُضيفت الملاحظات بعد التحقق من إطاريها في ملف التصميم.

| المسار | الشاشة | المراجع الأقرب للمهمة | الأولوية |
|---|---|---|---|
| [R01](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r01) | اليوم · Today / Home | Things 3 · Apple Fitness+ · Finch · Todoist | P0 |
| [R02](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r02) | بيئة المذاكرة · Study Environment | Brilliant · StudyFetch · Khanmigo · Arc | P0 |
| [R03](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r03) | المكتبة · Library | NotebookLM · Readwise Reader · Goodnotes · Heptabase | P0 |
| [R04](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r04) | المراجعة المتباعدة · Review | Anki · RemNote · Gizmo · Duolingo | P0 |
| [R05](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r05) | الامتحانات · Exams | Knowt · Quizlet · Wayground · Kahoot | P0 |
| [R06](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r06) | خطة الأسبوع · Weekly Plan | Structured · Sunsama · Motion (planner) · Things 3 | P1 |
| [R07](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r07) | اسأل · Ask / AI Tutor | NotebookLM · Khanmigo · Perplexity · ChatGPT | P0 |
| [R08](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r08) | مستواك · Your Level | Apple Fitness+ · Finch · Habitica · Anki | P1 |
| [R09](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r09) | الفصول والمؤسسة · Classes | Moodle · Wayground · Notion · Kahoot | P0 |
| [R10](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r10) | استوديو الشكل · Look Studio | Figma · visionOS · Rive · Craft | P1 |
| [R11](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r11) | قصر الذاكرة · Memory Palace | Rooms · Muse · Monument Valley · Obsidian | P2 |
| [R12](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r12) | إعدادات المذاكرة · Study Settings | Structured · Motion (planner) · Endel · Focus To-Do | P0 |
| [R13](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r13) | خريطة المفاهيم · Concept Map | Obsidian · Heptabase · Milanote · NotebookLM | P1 |
| [R14](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r14) | دروس المادة · Subject Lessons | Brilliant · Duolingo · Mimo · Moodle | P0 |
| [R15](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r15) | الدرس · Lesson | Brilliant · Khanmigo · Mimo · Craft | P0 |
| [R16](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r16) | دفتر الأخطاء · Mistake Notebook | RemNote · Duolingo · Gizmo · Stoic | P1 |
| [R17](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r17) | استوديو التعلّم · Learning Studio | Labster · PhET · Complete Anatomy · Mimo | P1 |
| [R18](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r18) | المحاكاة · Simulation | Cisco Packet Tracer · PhET · Rive · Spline | P1 |
| [R19](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r19) | تفاصيل الفصل · Class Details | Moodle · Wayground · Kahoot · Notion | P0 |
| [R20](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r20) | الدخول والتثبيت · Sign In / PWA | Finch · Headspace · Linear · Raycast | P0 |
| [R21](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r21) | الاستراحة · Break | Focus To-Do · Calm · Endel · Forest | P2 |
| [R22](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r22) | صفحة غير موجودة · 404 | Raycast · Linear · Obsidian | P0 |
| [R23](../inspiration-analysis/SCREEN_BY_SCREEN_ANALYSIS.md#r23) | الملاحظات · Notes | Craft · Goodnotes · Readwise Reader · RemNote | P1 |
