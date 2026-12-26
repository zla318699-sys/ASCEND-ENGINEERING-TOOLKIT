# 40 — Kahoot

[A40 · سجل الفحص](../ACCESS_LEDGER.md#a40) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Additional** · لمعلم يدير أسئلة صفية ويتابع إجابات مجموعة. [المدخل المسجّل](https://kahoot.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://kahoot.com/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (13، 384) بحجم 364×27، خط 19.2px، محاذاة `center`، لون `#333333` | 20 منها 16 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (40، 266) بحجم 1200×54، خط 38.4px، محاذاة `center`، لون `#333333` | 31 منها 29 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[تقسيم المسارات حسب الجمهور ومدخل الاستطلاعات](https://kahoot.com/)

تفرّق الصفحة بين أدوار الاستخدام وتعرض تجارب جماعية واستطلاعات تفاعلية.

[دليل الحقوق أو حدود الاستعمال](https://trust.kahoot.com/terms-and-conditions/) · تصنيف السجل السابق «مصدر حقوق». الترخيص المحتمل لنشاط مختار لا يشمل سوق الناشرين ومواد المستخدمين تلقائيًا.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R09 الفصول والمؤسسة](../SCREEN_BY_SCREEN_ANALYSIS.md#r09) · [R19 تفاصيل الفصل](../SCREEN_BY_SCREEN_ANALYSIS.md#r19)

اختار تحليل الشاشات المبدأ أيضًا في [R05 الامتحانات](../SCREEN_BY_SCREEN_ANALYSIS.md#r05).

اسأل الفصل عن نتيجة شرط برمجي ثم أظهر للمدرس توزيع الاختيارات بعد الإغلاق. للطالب سبب يخص محاولته دون ترتيب علني.

- **الوسيلة** · استعلام تجميعي مقيد بالدور وPytest للمنع، ثم جدول دلالي. مهارة ascend-toolkit-governance لخصوصية المجموعة. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · الإرسال المكرر لنفس المحاولة لا يزيد العدد. لا تُعرض إجابات الأقران أو أسماؤهم ولا يتغير التقييم بسبب سرعة الشبكة.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

زمن الاستجابة في فصل حي وتأثير المنافسة. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://kahoot.com/
- Current evidence: https://kahoot.com/
- Current retrieval: public landing page text retrieved. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 200; final URL https://kahoot.com/. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

Public landing retrieval showed education/teacher/student paths and navigation to discover, study, play, make and join. It listed flashcards, study groups and exam prep. Actual interactive game and interface were not tested.

**Audience:** Classroom teachers, students, groups and organizations.

**UX principle and visual limits:** Offer a short, well-bounded class participation loop with a prominent state transition (waiting, attempting, submitted, feedback) not a cluttered screen. Preserve low-pressure and solo options.

## PROPOSED — original ASCEND adaptation

Classes / Exam Arena: a teacher-assigned single question checkpoint with protected class scope and anonymous aggregate insight after submission. Avoid public leaderboards by default, reward concept understanding over speed. Include an equal untimed individual practice mode.

**Candidate tools and skills:** Existing FastAPI/SQLAlchemy and React state; CSS/Motion only purposeful feedback; Vitest, isolated Pytest, Playwright, `ascend-learning-engine`, `ascend-motion-review`. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] Assigned learner can enter a checkpoint; unauthorized learner cannot view or submit it.
- [ ] Duplicate submit records one accepted attempt; timeout and paused/untimed states are clearly labeled.
- [ ] Learner sees own rubric and authorized aggregate; no other identifiable learner grade leaks.

## UNVERIFIED and rights

No game joined or created, no teacher or student login, no observed motion/3D, visual details, real mobile RTL, keyboard/AT or performance test.

Prior https://trust.kahoot.com/terms-and-conditions/ distinguishes service and user/marketplace rights; no blanket reuse permission. No copied Kahoot questions, presentations or brand.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.

</details>
