# 27. Motion (planner)

[A27 · سجل الفحص](../ACCESS_LEDGER.md#a27) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Planning** · لمن يبرمج مواعيد العمل ضمن قيود متعددة ومتغيرة. [المدخل المسجّل](https://www.usemotion.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://www.usemotion.com/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (56، 224) بحجم 278×137، خط 31.2px، محاذاة `center`، لون `#000000` | 4 منها 0 روابط | 1 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (248، 224) بحجم 783×387، خط 88px، محاذاة `center`، لون `#000000` | 7 منها 3 روابط | 1 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#010000`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `LABEL`، داخل حدود النافذة، وطابق `:focus-visible`.
- لمقارنة زمنية محدودة رُصد 1 ثم 1 بعد Tab ومحاكاة تقليل الحركة في العرض الضيق نفسه. لا يُنسب الفرق إلى إعداد واحد. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[دليل شروط الجدولة الآلية](https://www.usemotion.com/help/time-management/auto-scheduling/reference-auto-scheduling/what-auto-scheduling-considers)

توضح الوثيقة أثر أوقات العمل وأقرب بداية والمدة وإمكان التجزئة في تحديد موعد المهمة.

[دليل الحقوق أو حدود الاستعمال](https://www.usemotion.com/legal/terms-of-service) · تصنيف السجل السابق «مصدر حقوق». شروط تطبيق التخطيط منفصلة عن رخصة حزمة motion البرمجية.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R06 خطة الأسبوع](../SCREEN_BY_SCREEN_ANALYSIS.md#r06) · [R12 إعدادات المذاكرة](../SCREEN_BY_SCREEN_ANALYSIS.md#r12)

بعد فوات جلسة الخدمات، قارن وقتها القديم بنافذتين متاحتين. لا تقسّم تجربة عملية تحتاج جهازًا متصلًا لمجرد سد فراغين.

- **الوسيلة** · دوال TypeScript واختبارات Vitest للقيود قبل التخزين. مهارة ascend-toolkit-governance لمنع ربط الخدمة الخارجية. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · مهمة متصلة مدتها 30 دقيقة لا تدخل فترتين مدة كل منهما 15. المهمة القابلة للتجزئة تعرض الجزأين قبل التأكيد.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

كيف يفضّ المحرك التعارضات فعليًا أو ينقل مواعيد شخصية. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


- Registered URL: https://www.usemotion.com/
- Public source inspected: https://www.usemotion.com/
- Evidence class: DOCUMENTED (official landing-page content); full runtime UNVERIFIED
- Audience: Individuals and teams organising projects, deadlines and tasks.

## Evidence

Official product page describes a planner that considers task duration, priority, deadlines and dependencies and automatically schedules work. The reported optimisation and AI capabilities were described by vendor, not tested.

## Original ASCEND application (PROPOSED)

Week Plan: original deterministic rescheduler respecting available study time, dependencies, fixed exam slots and review due dates. Show before/after plan and ask for confirmation before saving. This does not require the Motion planning service, which is distinct from the Motion animation library.

## Candidate tools and skills (not installation)

Dexie, Vitest and Playwright; Motion animation only for accessible UI transitions; `ascend-learning-engine` and `test-driven-development`.

## Proposed acceptance criteria (not yet executed)

Identical fixture and time input produce identical schedule; deadline/conflict shown without silently dropping tasks; unavailable prerequisite cannot be scheduled ahead; reject plan preserves prior state and no external calendar writes.

## Rights and cost

Prior proprietary service IP terms [official terms](https://www.usemotion.com/legal/terms-of-service); only a free trial advertised, not verified. No proprietary planner algorithm or visual assets copied.

## Scope and limitations

- Reviewed: 2026-12-26. Existing registry `registries/inspiration-library.json` records a prior unauthenticated direct GET of the registered URL with HTTP 200 and no guarantee of full access. This review retrieved public official page text via a web reader; it did not repeat raw HTTP status checks.
- DOCUMENTED describes public official claims; PROPOSED describes original ASCEND concepts and future acceptance gates. No visual screenshot inspection, authenticated application runtime, performance, audio playback, 2D/3D motion, loading/error/empty state, RTL, screen reader or physical mobile-device test was performed. No purchases, account or payment setup.
- Preserve existing registry rights evidence; this report authorises no asset reuse. Verify current free plan, exact package/version and license before adoption. No installation, code copy, production change or deployment.

</details>
