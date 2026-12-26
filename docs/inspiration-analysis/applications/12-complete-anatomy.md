# 12. Complete Anatomy

[A12 · سجل الفحص](../ACCESS_LEDGER.md#a12) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Learning** · لطالب ومدرّس يحتاجان فحص بنية مكانية معقدة. [المدخل المسجّل](https://3d4medical.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://3d4medical.com/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (125، 220) بحجم 140×21، خط 18px، محاذاة `center`، لون `#ffffff` | 15 منها 9 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (540، 254) بحجم 200×30، خط 25.6px، محاذاة `center`، لون `#ffffff` | 16 منها 10 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en-US`. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[أقسام النموذج ثلاثي الأبعاد وحركة أجزاء الجسم والمقررات](https://3d4medical.com/)

يُقدّم الموقع النموذج والحركة والدرس كوسائل مختلفة للفهم. هذا توثيق لقدرة معلنة.

[دليل الحقوق أو حدود الاستعمال](https://3d4medical.com/terms) · تصنيف السجل السابق «مصدر حقوق». وجود وصف نموذج أو عرض اشتراك لا يمنح حق نسخ هندسة أو حركة.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R17 استوديو التعلّم](../SCREEN_BY_SCREEN_ANALYSIS.md#r17) · [R18 المحاكاة](../SCREEN_BY_SCREEN_ANALYSIS.md#r18)

فسّر مكان الذاكرة على لوحة حاسب برسم أصلي، ثم اسمح بعزل الجزء مكانيًا فقط إذا كانت علاقة الاتجاه ضرورية للسؤال.

- **الوسيلة** · Three.js وReact Three Fiber مؤجلان للعمق، مع SVG مسمّى. مهارة ascend-motion-review لتجنب الحركة الإجبارية. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · اختيار الجزء من القائمة أو الرسم أو المشهد يفتح المعرف نفسه. فقدان WebGL يبقي السؤال والتحديد والجواب السابق.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

التدوير أو العزل أو دقة التحريك المجسّم. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


**تحقق / verification:** 2026-12-26 · PUBLIC_LANDING_RETRIEVED · product capability DOCUMENTED, not runtime-tested.

## Evidence and provenance

Registry's historical direct HTTP GET: 200; final URL https://3d4medical.com/. This is the earlier unauthenticated HTTP audit, not a new measurement. Today the official public content was retrieved using web-open/search (text and accessible descriptions; no rendered product screenshots inspected).

Fresh public sources:
- https://3d4medical.com/
- https://3d4medical.com/student

No sign-in, purchase, provider contact, or protected-access bypass. No external application runtime was invoked. Public page retrieval does not prove availability of live features, pricing or licensing.

## Audience and product purpose — DOCUMENTED
Anatomy learners, medical professionals, educators and institutions.

The public site identifies a 3D anatomy platform and lists movement, cross-sections, courses and AR. Its student page documents revealing layers, selecting and isolating or fading an individual structure. These are documented product capabilities, not a model viewed or manipulated in this audit.

## UX interpretation — analysis, not a pixel audit
Select a component in its wider system; isolate it to explain its purpose; restore context to show relationships. Prefer meaningful manipulation over decoration.

The public text describes capability and information groups only. Exact product layout, colors, spacing, animation timing, responsive RTL accessibility, empty/loading/error states, performance and live interactions remain UNVERIFIED unless expressly noted. Official product claims about outcomes are not independently verified.

## ASCEND original direction — PROPOSED
Learning Studio: for Processors or Computer Services, make an original CPU/PC component explorer. In its lesson, predict the flow of a synthetic instruction, select a component, inspect it, then recall its role. Keep the functional 2D schematic canonical; optionally present equivalent original 3D geometry on capable devices.

### Visual, interaction and accessibility proposal
A calm hierarchy of objective → illustration → labelled control panel → response; separate labels from the geometry so Arabic text scales. Use one current component highlight and a reset button. 3D is optional and lazy-loaded; offer equivalent labelled SVG/list and deterministic controls. No anatomy imagery or brand borrowed.

Keep ADE authoritative for design tokens, Botanical Luxury identity and RTL, Figma for layouts, short 110–240 ms local motions where appropriate, with prefers-reduced-motion, text contrast, keyboard focus and static fallbacks. The ASCEND design proposal is original and not a clone. Use source-grounded small chunks, attempt before solution, correction linked to prior concept, and spaced retrieval where applicable.

### Candidate tools and skills — not installation status
three / @react-three/fiber / @react-three/drei only when needed; SVG/React Flow fallback, Motion for local transitions, ascend-learning-engine and ascend-motion-review. Check registry/runtime before any dependency.

### Acceptance (future tests, not executed)
With one synthetic CPU scenario, keyboard and touch can select ALU/register, observe the same step state in 2D and optional 3D, and reset to the initial state. Assert no eager WebGL on unsupported devices, no idle drawing, and no solution revealed before response.

## Rights and access limits

Carried forward from existing registry audit: **official_terms_or_rights_evidence_reviewed**. 3D4 retains content and derivative rights; no anatomy model reuse.

Prior official rights evidence links:
- https://3d4medical.com/terms

Reference only. No permission to reproduce or redistribute interface screenshots, icons, illustrations, model geometry, source code or third-party assets is inferred. Specific asset rights and terms must be separately verified; no account connection or paid service required for this proposal.

Trial advertised; no signup, install, price entitlement, 3D frame-rate, animation duration, or AR runtime verified.

[Registry evidence](../../../registries/inspiration-library.json) · [Direct HTTP and rights audit](../../inspiration/DIRECT_HTTP_AND_RIGHTS_AUDIT_2026-12-26.md)

</details>
