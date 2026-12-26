# 24. Structured

[A24 · سجل الفحص](../ACCESS_LEDGER.md#a24) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Planning** · لمن يفضّل رؤية أحداث اليوم ومهامه حسب الوقت. [المدخل المسجّل](https://structured.app/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.
- **Craft Anything** · نافذة 390×844، مستند 390×4428 بحالة `complete`. 24 رابطًا و0 نموذجًا و47 وسم صورة. هذه أعداد بنيوية فقط.

**Playwright** · عينة من [المسار العام](https://structured.app/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (24، 124) بحجم 342×114، خط 16px، محاذاة `center`، لون `#000000` | 3 منها 1 روابط | 2 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (64، 134) بحجم 1152×104، خط 16px، محاذاة `start`، لون `#000000` | 9 منها 6 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#ffa7a0`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لمقارنة زمنية محدودة رُصد 2 ثم 4 بعد Tab ومحاكاة تقليل الحركة في العرض الضيق نفسه. لا يُنسب الفرق إلى إعداد واحد. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[وصف الخط الزمني الواحد وخيارات عرض اليوم](https://structured.app/)

يجمع المخطط المهام في تسلسل لليوم ويصف تعدد طرق العرض وربط التقويم.

[دليل الحقوق أو حدود الاستعمال](https://structured-app.notion.site/Terms-and-Conditions-of-the-Structured-App-9febd49e64e747ecbc158758e80b9803?pvs=4) · تصنيف السجل السابق «مصدر حقوق». تعذر إعادة قراءة نص الوجهة المستضافة على Notion. يبقى نطاق الترخيص الشخصي التاريخي وحدوده كما سُجلا.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R06 خطة الأسبوع](../SCREEN_BY_SCREEN_ANALYSIS.md#r06) · [R01 اليوم](../SCREEN_BY_SCREEN_ANALYSIS.md#r01)

اختار تحليل الشاشات المبدأ أيضًا في [R12 إعدادات المذاكرة](../SCREEN_BY_SCREEN_ANALYSIS.md#r12).

اعرض فترتين متاحتين لمراجعة المعالج وأسئلة Windows. بيّن الفجوة بينهما كراحة، ولا تجعل فراغ الرسم هو الدليل الوحيد على مدتها.

- **الوسيلة** · تخطيط CSS منطقي مع قائمة أوقات واختبارات Vitest. مهارة ascend-design-system لقراءة الأوقات المختلطة. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · يُقرأ البدء والانتهاء والمدة دون رؤية المسطرة. حذف جلسة واحدة يعيد دقائقها فقط ولا يزيح موعدًا ثابتًا.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

معالجة التداخل والتوقيت المحلي على هاتف. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


- Registered URL: https://structured.app/
- Public source inspected: https://structured.app/
- Evidence class: DOCUMENTED (official landing-page content); full runtime UNVERIFIED
- Audience: People organising daily activities and energy.

## Evidence

Site describes a single visual timeline for tasks and to-dos, flexible views, calendar aggregation and planning tools. Its public page has an image identified as a daily timeline, but no image pixels or interactive planner were inspected.

## Original ASCEND application (PROPOSED)

Week Plan and Today: original vertical daily study timeline with explicit duration, start time and free gaps. RTL reading order should retain chronological sequence. Provide buttons to move a task, with optional drag only as enhancement; no AI required.

## Candidate tools and skills (not installation)

Motion for transitions, Dexie for persistence and Vitest for capacity/overlap checks; `ascend-design-system` and `test-driven-development`.

## Proposed acceptance criteria (not yet executed)

At 390px timeline has no horizontal overflow. A keyboard-only learner can change a slot and undo; after reload duration, timezone and ordering remain. Overlapping or unavailable slots are rejected or clearly shown; no silent calendar writes.

## Rights and cost

Prior audit of official personal-use terms reserves other rights, including English translation caveat. [Terms](https://strct.app/tos). Start-free marketing is not proof all features are free. No graphics or UI reproduction.

## Scope and limitations

- Reviewed: 2026-12-26. Existing registry `registries/inspiration-library.json` records a prior unauthenticated direct GET of the registered URL with HTTP 200 and no guarantee of full access. This review retrieved public official page text via a web reader; it did not repeat raw HTTP status checks.
- DOCUMENTED describes public official claims; PROPOSED describes original ASCEND concepts and future acceptance gates. No visual screenshot inspection, authenticated application runtime, performance, audio playback, 2D/3D motion, loading/error/empty state, RTL, screen reader or physical mobile-device test was performed. No purchases, account or payment setup.
- Preserve existing registry rights evidence; this report authorises no asset reuse. Verify current free plan, exact package/version and license before adoption. No installation, code copy, production change or deployment.

</details>
