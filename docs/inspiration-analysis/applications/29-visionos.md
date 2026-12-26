# 29. visionOS

[A29 · سجل الفحص](../ACCESS_LEDGER.md#a29) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Spatial** · لمصمم يحدّد علاقات العمق في واجهة مكانية. [المدخل المسجّل](https://developer.apple.com/visionos/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://developer.apple.com/visionos/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H2` عند (16، 60) بحجم 84×24، خط 19px، محاذاة `start`، لون `#000000` | 6 منها 5 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H2` عند (150، 58) بحجم 93×24، خط 21px، محاذاة `start`، لون `#000000` | 22 منها 15 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#ffffff`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[دليل Apple للتخطيط المكاني](https://developer.apple.com/design/human-interface-guidelines/spatial-layout)

يشرح الدليل كيف يمكن للفروق المحدودة في العمق أن توضّح العلاقة بين عناصر متراكبة.

[دليل الحقوق أو حدود الاستعمال](https://developer.apple.com/support/downloads/terms/apple-design-resources/Apple-Design-Resources-License-20230621-English.pdf) · تصنيف السجل السابق «نطاق محدد». نسخة ترخيص موارد التصميم لعام 2023 محددة بمنصات Apple المعنية. لا تعتمد أصولها لمنتج ويب عام.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R10 استوديو الشكل](../SCREEN_BY_SCREEN_ANALYSIS.md#r10) · [R11 قصر الذاكرة](../SCREEN_BY_SCREEN_ANALYSIS.md#r11)

في معاينة درس المعالج، افصل أداة التكبير عن النص بحد وظل من ADE. أبقِ لوحة السؤال ضمن ترتيب القراءة حتى في وضع العمق.

- **الوسيلة** · CSS مع حوار HTML عند الحاجة. مهارة ascend-design-system لحدود السطح والتباين، دون أصول Apple. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · مع اختفاء الظل والشفافية يبقى الترتيب مفهومًا. إغلاق الحوار يعيد التركيز إلى زر التكبير.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

النظر أو الإيماءات أو أي تجربة على نظارة. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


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

</details>
