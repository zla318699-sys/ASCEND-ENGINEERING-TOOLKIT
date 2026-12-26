# 31. Rive

[A31 · سجل الفحص](../ACCESS_LEDGER.md#a31) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Spatial** · لمصمم ومطوّر يربطان انتقالًا مرئيًا بمدخلات محددة. [المدخل المسجّل](https://rive.app/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://rive.app/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (20، 486) بحجم 350×98، خط 32px، محاذاة `start`، لون `#ffffff` | 5 منها 3 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (40، 446) بحجم 560×147، خط 48px، محاذاة `start`، لون `#ffffff` | 23 منها 10 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en-US`. لون خلفية `body` المصرّح به `#000000`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[توثيق الحالات وشروط الانتقال وربط القيم](https://rive.app/docs/editor/state-machine/state-machine) · [مرجع مكمّل](https://github.com/rive-app/rive-runtime/blob/main/LICENSE)

يوضح الدليل أن الانتقال بين حالتين يتبع شرطًا على بيانات، ويمكن أن تتبدل القيمة من برنامج خارجي.

[دليل الحقوق أو حدود الاستعمال](https://rive.app/docs/legal/terms-of-service) · تصنيف السجل السابق «نطاق محدد». يختلف محرر الخدمة ومحتوى المجتمع عن رخصة شفرة مشغل بعينه. لم يُنسخ ملف حركة.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R18 المحاكاة](../SCREEN_BY_SCREEN_ANALYSIS.md#r18) · [R08 مستواك](../SCREEN_BY_SCREEN_ANALYSIS.md#r08)

اختار تحليل الشاشات المبدأ أيضًا في [R10 استوديو الشكل](../SCREEN_BY_SCREEN_ANALYSIS.md#r10).

في تجربة المعالج اجعل رقم الخطوة يختار تسمية المسجل النشط. عند الضغط على رجوع يتغير النص والتمييز معًا. لا تنتظر انتهاء التحريك لاحتساب الإجابة.

- **الوسيلة** · دالة انتقال وVitest، وMotion اختياري لعرض الفارق. مهارة ascend-motion-review للفصل بين الزمن والمنطق. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · المسار أمام، أمام، خلف يُنتج الحالة الثانية تمامًا مع الحركة وبلاها. لا يطلق انتهاء المؤثر حدث تصحيح.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

زمن الاستجابة أو مطابقة الرسوم لحالة البيانات داخل منتج حي. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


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

</details>
