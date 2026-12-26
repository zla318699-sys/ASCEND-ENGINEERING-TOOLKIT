# 26. Forest

[A26 · سجل الفحص](../ACCESS_LEDGER.md#a26) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Planning** · لمن يريد إكمال فترة تركيز ثم العودة بعد الانقطاع. [المدخل المسجّل](https://www.forestapp.cc/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://www.forestapp.cc/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (24، 116) بحجم 342×74، خط 33.8px، محاذاة `center`، لون `#fcf6e4` | 4 منها 3 روابط | 18 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (167، 261) بحجم 480×112، خط 52px، محاذاة `start`، لون `#fcf6e4` | 6 منها 6 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#051a13`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`. فتح Enter عنصر تفاصيل عامًا ثم طواه Enter ثانٍ. تأكدت العودة من حالة `open`، دون إرسال نموذج.
- لمقارنة زمنية محدودة رُصد 18 ثم 0 بعد Tab ومحاكاة تقليل الحركة في العرض الضيق نفسه. لا يُنسب الفرق إلى إعداد واحد. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[تتابع بدء التركيز والانقطاع والإكمال](https://www.forestapp.cc/)

يربط الموقع النتيجة المرئية بإكمال الفترة ويصف عاقبة الانقطاع.

[دليل الحقوق أو حدود الاستعمال](https://forestapp.cc/terms/) · تصنيف السجل السابق «مصدر حقوق». لم يثبت حق إعادة استخدام رسوم الأشجار أو العلامات أو المحتوى المشترك.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R21 الاستراحة](../SCREEN_BY_SCREEN_ANALYSIS.md#r21) · [R08 مستواك](../SCREEN_BY_SCREEN_ANALYSIS.md#r08)

لجلسة قواعد البيانات افصل دقائق التركيز عن نجاح الحل. إذا قاطعه اتصال، اعرض «نكمل من مكاننا» مع ما تم حفظه من الوقت دون عقوبة.

- **الوسيلة** · وقت انتهاء محفوظ ومؤشر SVG ثابت. مهارة ascend-motion-review لبديل رقمي واضح. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · الخروج بعد دقيقتين لا يخفض إتقان المفهوم ولا يمحو التقدم السابق. ظهور الورقة يحتاج حدثًا معتمدًا لا مجرد فتح المؤقت.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

سلوك المنع وتوقيت النمو ودقة المؤقت خارج الصفحة. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


- Registered URL: https://www.forestapp.cc/
- Public source inspected: https://www.forestapp.cc/
- Evidence class: DOCUMENTED (official landing-page content); full runtime UNVERIFIED
- Audience: Students and workers seeking focused time and reduced distractions.

## Evidence

Product site describes a timer, visual plant growth during focus, and accumulation of completed sessions into a forest. It identifies a series of example images showing a sapling, failure and completion, but images/animation were not inspected. App blocking and tree impact are vendor claims, not tested.

## Original ASCEND application (PROPOSED)

Today/Break: develop a distinct Botanical terrarium showing only persisted focus or learning events, with separate minutes and demonstrated mastery. Provide pause and recovery for device interruptions rather than punishment; never infer actual trees planted. Optional static/coarse growth states keep focus on learning.

## Candidate tools and skills (not installation)

CSS/Motion first, Dexie, Vitest and Playwright; `ascend-motion-review`, `educational-motion-review`, `ascend-design-system`.

## Proposed acceptance criteria (not yet executed)

Timer remains accurate after backgrounding and reload; retrying a completion request cannot grant a second growth event; interrupted time excluded unless user explicitly resumes. Reduced-motion mode shows equivalent static labels; no GPU loops in background.

## Rights and cost

Prior [terms](https://forestapp.cc/terms/) discuss user content and infringement but do not license product graphics or branding. Public page says free to start; features and price unverified. No tree design, sound or assets copied.

## Scope and limitations

- Reviewed: 2026-12-26. Existing registry `registries/inspiration-library.json` records a prior unauthenticated direct GET of the registered URL with HTTP 200 and no guarantee of full access. This review retrieved public official page text via a web reader; it did not repeat raw HTTP status checks.
- DOCUMENTED describes public official claims; PROPOSED describes original ASCEND concepts and future acceptance gates. No visual screenshot inspection, authenticated application runtime, performance, audio playback, 2D/3D motion, loading/error/empty state, RTL, screen reader or physical mobile-device test was performed. No purchases, account or payment setup.
- Preserve existing registry rights evidence; this report authorises no asset reuse. Verify current free plan, exact package/version and license before adoption. No installation, code copy, production change or deployment.

</details>
