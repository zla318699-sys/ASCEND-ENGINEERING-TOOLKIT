# 41 — Wayground

[A41 · سجل الفحص](../ACCESS_LEDGER.md#a41) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Additional** · لمعلم يكيّف تقييمًا مشتركًا مع احتياجات المتعلمين. [المدخل المسجّل](https://wayground.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://wayground.com/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (20، 120) بحجم 350×105، خط 37px، محاذاة `center`، لون `#f3efda` | 6 منها 5 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (320، 211) بحجم 640×180، خط 63px، محاذاة `center`، لون `#f3efda` | 13 منها 10 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#3b142a`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[طرق تشغيل نشاط واحد ودليل تيسيرات القراءة](https://help.wayground.com/support/solutions/articles/158000404956-differentiate-for-every-student-s-needs-with-accommodations-on-wayground) · [مرجع مكمّل](https://wayground.com/)

يوثّق المزود نشاطًا يُسند بطرق متعددة، مع إعدادات لتيسير القراءة في جلسة مشتركة.

[دليل الحقوق أو حدود الاستعمال](https://wayground.com/terms) · تصنيف السجل السابق «مصدر حقوق». احتفظ بالاسم التاريخي Quizizz عند تعقب الشروط. رابط الإسناد لا يبيح نسخ أنشطة المعلمين.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R05 الامتحانات](../SCREEN_BY_SCREEN_ANALYSIS.md#r05) · [R19 تفاصيل الفصل](../SCREEN_BY_SCREEN_ANALYSIS.md#r19)

اختار تحليل الشاشات المبدأ أيضًا في [R09 الفصول والمؤسسة](../SCREEN_BY_SCREEN_ANALYSIS.md#r09).

في تقييم الخدمات، اعرض للمدرس هدفًا وموعدًا وللطالب توقيتًا مأذونًا وخيار تكبير. لا تكشف سبب التيسير أو أسماء مستفيديه.

- **الوسيلة** · الوقت من الخادم وPlaywright لعرض 200٪. مهارة ascend-design-system لتفادي تداخل العدّاد. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · طالبان لهما مدة مختلفة يريان وقت كل منهما فقط. عند التكبير تبقى الإجابة وأرقام البنود والوقت قابلة للقراءة.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

حدود الخطة وتطبيق التيسيرات على حساب فصل حقيقي. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://wayground.com/
- Current evidence: https://wayground.com/
- Current retrieval: public landing page text retrieved. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 200; final URL https://wayground.com/. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

Current official public page identifies previous Quizizz name and describes multiple instructional formats, accommodations and student response insights for educators and school leadership. These are product descriptions, not verified efficacy or adoption statistics. A Rive iframe is listed, not proof of animation behavior.

**Audience:** Teachers, schools, institute administrators and learners.

**UX principle and visual limits:** Link activities to a common learning objective and expose concept-level insight; permit accessibility adjustments without changing the measured skill. Actual visual layout, dynamic effects, 3D, and performance are unverified.

## PROPOSED — original ASCEND adaptation

Classes / Class Details / Exam Arena: multi-format questions for the same concept/rubric, font/readability accommodation, untimed practice where appropriate, role-filtered results based on real events. Display small cohort data only with privacy safeguards; flag source/rubric uncertainty.

**Candidate tools and skills:** Existing FastAPI and Postgres event model; CSS/React controls; existing Recharts first (ECharts only if a measured gap), Vitest/Playwright, `ascend-learning-engine`, `ascend-design-system`. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] Two class/tenant fixtures cannot read each other's assignments/results.
- [ ] Two presentations of one objective use the same rubric and source; accommodations persist and do not fabricate mastery.
- [ ] Aggregated counts match real attempt records; suppressed data has an explanation.

## UNVERIFIED and rights

No assignment run, no real classroom analytics, no motion/visual/3D/RTL/mobile/a11y or load tests. No service integration or paid tools.

Existing rights evidence https://wayground.com/tos (formerly https://quizizz.com/tos) restricts unauthorized copying. Use original course items and design.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.

</details>
