# 30. Spline

[A30 · سجل الفحص](../ACCESS_LEDGER.md#a30) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Spatial** · لمصمم يبني تفاعلًا يعتمد على حالات مشهد. [المدخل المسجّل](https://spline.design/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://spline.design/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (32، 161) بحجم 327×88، خط 36px، محاذاة `center`، لون `#ffffff` | 8 منها 5 روابط | 1 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (350، 213) بحجم 581×142، خط 64px، محاذاة `center`، لون `#ffffff` | 16 منها 9 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#000000`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لمقارنة زمنية محدودة رُصد 1 ثم 0 بعد Tab ومحاكاة تقليل الحركة في العرض الضيق نفسه. لا يُنسب الفرق إلى إعداد واحد. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[قائمة حالات العنصر والأحداث وإطارات الحركة](https://spline.design/)

تُعرض حالات وأحداث كعناصر مستقلة لتنظيم تفاعل المشهد. لا دليل هنا على نجاح تصديره.

[دليل الحقوق أو حدود الاستعمال](https://spline.design/terms) · تصنيف السجل السابق «مصدر حقوق». يظل التحقق من كل نموذج وحق المؤلف وشروط التصدير مستقلًا عن إمكان استخدام المحرر.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R17 استوديو التعلّم](../SCREEN_BY_SCREEN_ANALYSIS.md#r17) · [R18 المحاكاة](../SCREEN_BY_SCREEN_ANALYSIS.md#r18)

مثّل قطعة حاسب بوضعين، داخل الجهاز ومعزولة، ورسالة تشرح وظيفتها عند اختيارها. حدّد مسارًا للرجوع بدل دوران تلقائي.

- **الوسيلة** · ابدأ بـSVG. أضف Three.js عند حاجة مكانية فقط. مهارة ascend-motion-review لتجميد المشهد بلا فقد للشرح. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · إلغاء العزل يعيد القطعة المختارة بالمعرّف نفسه. يعمل السؤال دون أي ملف من Spline وفي حالة منع WebGL.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

الأداء عند التصدير وترخيص كل مشهد أو نموذج. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


- Registered URL: https://spline.design/
- Public source inspected: https://spline.design/
- Evidence class: DOCUMENTED (official landing-page content); full runtime UNVERIFIED
- Audience: 3D designers, creative teams and web/app builders.

## Evidence

Public product page describes modelling with primitives, materials and lights; events, states, keyframes and physics drive interactive scenes. It advertises browser/React publishing and MCP support. No editor, export, live 3D or MCP tested; free-to-start wording is not proof free exports or AI.

## Original ASCEND application (PROPOSED)

Learning Studio: original CPU/motherboard component inspection/exploded-view experiment with select, pause and reset. Learner predicts component function, reveals verified explanation after submission; optional 3D merely visualises same state as the 2D list.

## Candidate tools and skills (not installation)

Existing candidate Three, R3F, Drei; CSS/SVG static fallback; `ascend-learning-engine`, `ascend-motion-review`, `educational-motion-review`; optional Spline only after free rights and export review, no dependency added.

## Proposed acceptance criteria (not yet executed)

No WebGL requested before opt-in; select CPU hotspot and get correct verified text, keyboard chooses same component, reset yields original state deterministically. Unsupported GPU/reduced motion uses equivalent 2D controls; scene unmount releases rendering resources.

## Rights and cost

Prior official [terms](https://spline.design/terms) identify third-party content rights; review exact scene/export licensing before use. No Spline template, assets or external scene embed reused.

## Scope and limitations

- Reviewed: 2026-12-26. Existing registry `registries/inspiration-library.json` records a prior unauthenticated direct GET of the registered URL with HTTP 200 and no guarantee of full access. This review retrieved public official page text via a web reader; it did not repeat raw HTTP status checks.
- DOCUMENTED describes public official claims; PROPOSED describes original ASCEND concepts and future acceptance gates. No visual screenshot inspection, authenticated application runtime, performance, audio playback, 2D/3D motion, loading/error/empty state, RTL, screen reader or physical mobile-device test was performed. No purchases, account or payment setup.
- Preserve existing registry rights evidence; this report authorises no asset reuse. Verify current free plan, exact package/version and license before adoption. No installation, code copy, production change or deployment.

</details>
