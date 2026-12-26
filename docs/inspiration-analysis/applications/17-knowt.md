# 17. Knowt

[A17 · سجل الفحص](../ACCESS_LEDGER.md#a17) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**AI** · لطالب يحوّل مذكراته إلى تدريبات واختبارات تجريبية. [المدخل المسجّل](https://knowt.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://knowt.com/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (18، 98) بحجم 355×68، خط 22px، محاذاة `center`، لون `#0d0d0d` | 4 منها 1 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (398، 105) بحجم 484×113، خط 44px، محاذاة `center`، لون `#0d0d0d` | 10 منها 5 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#f7f8fa`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[مداخل تحويل مصدر إلى اختبار ومساحة للإجابة الحرة](https://knowt.com/)

يميز العرض بين تمارين متنوعة وبين تدريب موجه لامتحان محدد.

[دليل الحقوق أو حدود الاستعمال](https://knowt.com/terms) · تصنيف السجل السابق «مصدر حقوق». يجب تمييز محتوى الغير والاختبارات المنشورة عن ملكية أداة التأليف.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R05 الامتحانات](../SCREEN_BY_SCREEN_ANALYSIS.md#r05) · [R04 المراجعة المتباعدة](../SCREEN_BY_SCREEN_ANALYSIS.md#r04)

في امتحان Windows اختر ملفًا مأذونًا وأظهر عدد الأسئلة التي لها تصحيح موثق قبل البدء، مع قسم مستقل للتدريب الحر.

- **الوسيلة** · FastAPI للتحقق من الإذن ومعيار التصحيح، وVitest لعدّ البنود. مهارة ascend-learning-engine لمصدر السؤال. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · من خمسة بنود تجريبية ينقص اثنين منها حل موثّق، يمكن تصحيح ثلاثة فقط. لا يصبح الآخران صفرين ولا يختفي سبب استبعادهما.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

صحة أسئلة مولّدة أو دقة توقعات الاختبار. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


**تحقق / verification:** 2026-12-26 · PUBLIC_LANDING_RETRIEVED · product capability DOCUMENTED, not runtime-tested.

## Evidence and provenance

Registry's historical direct HTTP GET: 200; final URL https://knowt.com/. This is the earlier unauthenticated HTTP audit, not a new measurement. Today the official public content was retrieved using web-open/search (text and accessible descriptions; no rendered product screenshots inspected).

Fresh public sources:
- https://knowt.com/

No sign-in, purchase, provider contact, or protected-access bypass. No external application runtime was invoked. Public page retrieval does not prove availability of live features, pricing or licensing.

## Audience and product purpose — DOCUMENTED
Students preparing for classroom examinations and standardized assessments.

Public page describes source uploads, notes, flashcards, unit practice, mock exams, study plans and analytics. It also advertises prediction/planning; do not infer predictive accuracy. Free-study language is promotional, not verified entitlement.

## UX interpretation — analysis, not a pixel audit
Combine clear mock-exam progress and source-resolved review recommendations; distinguish authentic items from generated practice.

The public text describes capability and information groups only. Exact product layout, colors, spacing, animation timing, responsive RTL accessibility, empty/loading/error states, performance and live interactions remain UNVERIFIED unless expressly noted. Official product claims about outcomes are not independently verified.

## ASCEND original direction — PROPOSED
Exam Arena / Week Plan: use only the learner's authorized past-paper/exam-solution pairs, explicitly label generated synthetic items, and recommend review based on recorded missed concepts rather than predicting what the professor will ask.

### Visual, interaction and accessibility proposal
Persistent timer and progress that remain distinct at small widths; use a calm question area with keyboard-navigation map, save and recovery states. No fake grade claims or copied product UI.

Keep ADE authoritative for design tokens, Botanical Luxury identity and RTL, Figma for layouts, short 110–240 ms local motions where appropriate, with prefers-reduced-motion, text contrast, keyboard focus and static fallbacks. The ASCEND design proposal is original and not a clone. Use source-grounded small chunks, attempt before solution, correction linked to prior concept, and spaced retrieval where applicable.

### Candidate tools and skills — not installation status
Existing exam engine, Vitest/Pytest and Playwright, source guard; existing charts only where backed by attempts.

### Acceptance (future tests, not executed)
30-question mock: correct timer persists through reload and background, each saved response is restored, rubric score matches known solutions, no answer is shown prematurely; missed-question plan points to actual concepts. Test 390px RTL with large text.

## Rights and access limits

Carried forward from existing registry audit: **official_terms_or_rights_evidence_reviewed**. Service IP and third-party rights addressed.

Prior official rights evidence links:
- https://knowt.com/terms

Reference only. No permission to reproduce or redistribute interface screenshots, icons, illustrations, model geometry, source code or third-party assets is inferred. Specific asset rights and terms must be separately verified; no account connection or paid service required for this proposal.

No logged-in mocks, scoring, voice tutoring, predictor accuracy, AI plan entitlement, accessibility or mobile interaction measured.

[Registry evidence](../../../registries/inspiration-library.json) · [Direct HTTP and rights audit](../../inspiration/DIRECT_HTTP_AND_RIGHTS_AUDIT_2026-12-26.md)

</details>
