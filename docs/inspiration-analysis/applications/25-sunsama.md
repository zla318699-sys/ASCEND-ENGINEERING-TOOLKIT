# 25. Sunsama

[A25 · سجل الفحص](../ACCESS_LEDGER.md#a25) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Planning** · لمن يوازن السعة اليومية بين تقويمه وأولوياته. [المدخل المسجّل](https://www.sunsama.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://www.sunsama.com/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (24، 225) بحجم 342×127، خط 40px، محاذاة `center`، لون `#20222a` | 68 منها 3 روابط | 72 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (124، 225) بحجم 1032×136، خط 64px، محاذاة `center`، لون `#20222a` | 48 منها 5 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#fbfaf8`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `SPAN`، داخل حدود النافذة، وطابق `:focus-visible`.
- لمقارنة زمنية محدودة رُصد 72 ثم 0 بعد Tab ومحاكاة تقليل الحركة في العرض الضيق نفسه. لا يُنسب الفرق إلى إعداد واحد. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[فقرة تحويل أولويات اليوم إلى قائمة قصيرة](https://www.sunsama.com/)

يربط العرض ترتيب الأولويات بالتقويم والأهداف، ثم يعرض اختيارات محدودة قبل العمل.

[دليل الحقوق أو حدود الاستعمال](https://www.sunsama.com/terms) · تصنيف السجل السابق «مصدر حقوق». وصف الجدولة ليس تفويضًا لنقل القوالب أو الواجهة أو أي بيانات تقويم.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R06 خطة الأسبوع](../SCREEN_BY_SCREEN_ANALYSIS.md#r06) · [R01 اليوم](../SCREEN_BY_SCREEN_ANALYSIS.md#r01)

عند تخطيط 250 دقيقة داخل 210، اعرض فائض 40 دقيقة واقترح جزءًا مؤجلًا من التقرير مع سبب واضح. احتفظ بقرار الاعتماد للطالب.

- **الوسيلة** · حساب محلي محض وVitest لحالات السعة. مهارة ascend-learning-engine لإبقاء المراجعة العاجلة ظاهرة. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · لا يتغير الجدول قبل الاعتماد. الإلغاء يعيد نفس المعرّفات والدقائق والموعد الثابت دون مضاعفة مهمة.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

مدى واقعية الخطة أو أي دمج مع تقويم المستخدم. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


- Registered URL: https://www.sunsama.com/
- Public source inspected: https://www.sunsama.com/
- Evidence class: DOCUMENTED (official landing-page content); full runtime UNVERIFIED
- Audience: Knowledge workers and teams planning time and tasks.

## Evidence

Public page contains textual examples of Today, This week, Board, Calendar, Focus, daily planning/shutdown and weekly review rituals. The advertised planner considers available time and priorities; demonstrations are marketing, not verified functionality.

## Original ASCEND application (PROPOSED)

Today/Week Plan: ask for available study minutes and essential obligations, allocate bounded explain/recall/review chunks, offer an end-of-day rollover decision. Keep all priorities editable and require consent before changes. No integration with the external product needed.

## Candidate tools and skills (not installation)

Motion, Dexie, Vitest, Playwright; `ascend-learning-engine`, `ascend-design-system`, `test-driven-development`.

## Proposed acceptance criteria (not yet executed)

With 210 available minutes and 250 minutes of tasks, show 40 minutes overflow and no overlapping slots; preserve unplanned tasks and prior due reviews. Preview/undo rollover; at 390px show next action and remaining capacity; use accessible status announcements.

## Rights and cost

Prior review found website content and functionality protected. [Terms](https://www.sunsama.com/terms). Marketing offers a trial, not assumed permanently free. No protected content reuse.

## Scope and limitations

- Reviewed: 2026-12-26. Existing registry `registries/inspiration-library.json` records a prior unauthenticated direct GET of the registered URL with HTTP 200 and no guarantee of full access. This review retrieved public official page text via a web reader; it did not repeat raw HTTP status checks.
- DOCUMENTED describes public official claims; PROPOSED describes original ASCEND concepts and future acceptance gates. No visual screenshot inspection, authenticated application runtime, performance, audio playback, 2D/3D motion, loading/error/empty state, RTL, screen reader or physical mobile-device test was performed. No purchases, account or payment setup.
- Preserve existing registry rights evidence; this report authorises no asset reuse. Verify current free plan, exact package/version and license before adoption. No installation, code copy, production change or deployment.

</details>
