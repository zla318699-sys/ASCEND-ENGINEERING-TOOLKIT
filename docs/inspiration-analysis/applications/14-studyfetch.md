# 14. StudyFetch

[A14 · سجل الفحص](../ACCESS_LEDGER.md#a14) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**AI** · لطالب يجمع المادة والتدريب والخطة في مساحة مذاكرة. [المدخل المسجّل](https://www.studyfetch.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://www.studyfetch.com/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H2` عند (40، 309) بحجم 310×28، خط 20px، محاذاة `start`، لون `#111827` | 12 منها 7 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H2` عند (440، 297) بحجم 400×28، خط 20px، محاذاة `start`، لون `#111827` | 15 منها 8 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#ffffff`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- لم يُرصد عنصر مركز عليه خارج جسم الصفحة بعد ضغطة Tab واحدة.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[التنقل بين الخطة والشرح والتدريس البصري](https://www.studyfetch.com/)

تُعرض الخطة والمساعدة حول المادة والتقويم كمداخل مرتبطة للتعلّم.

[دليل الحقوق أو حدود الاستعمال](https://www.studyfetch.com/legal/tos) · تصنيف السجل السابق «مصدر حقوق». لا تنقل شفرة أو رسوم أو تصميم الخدمة إلى مشروع الدراسة.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R02 بيئة المذاكرة](../SCREEN_BY_SCREEN_ANALYSIS.md#r02) · [R07 اسأل](../SCREEN_BY_SCREEN_ANALYSIS.md#r07)

إذا تعثّر زين في كتابة تقرير فني، اسمح بطلب شرح صياغة الهدف داخل الجزء الحالي. احفظ الخطة حتى يعود من التلميح.

- **الوسيلة** · React Router لعودة السياق وحالة الجلسة في الخادم. مهارة ascend-learning-engine لتقييد المساعدة بالجزء. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · الرجوع من التلميح يعيد مسودة الطالب دون نقل الجلسة إلى التصحيح. غياب الصفحة يوقف التلميح المنسوب إليها.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

تزامن الخطة مع المساعد وإنتاج الأسئلة. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


**تحقق / verification:** 2026-12-26 · PUBLIC_LANDING_RETRIEVED · product capability DOCUMENTED, not runtime-tested.

## Evidence and provenance

Registry's historical direct HTTP GET: 200; final URL https://www.studyfetch.com/. This is the earlier unauthenticated HTTP audit, not a new measurement. Today the official public content was retrieved using web-open/search (text and accessible descriptions; no rendered product screenshots inspected).

Fresh public sources:
- https://www.studyfetch.com/

No sign-in, purchase, provider contact, or protected-access bypass. No external application runtime was invoked. Public page retrieval does not prove availability of live features, pricing or licensing.

## Audience and product purpose — DOCUMENTED
Students and teachers; education institutions.

Public navigation groups organizing, learning, practice/testing and customizing; it advertises a study planner, tutoring, visual explanations, flashcards, quizzes and full-length exams. These descriptions establish the intended feature categories, not their quality or reliability.

## UX interpretation — analysis, not a pixel audit
A learner should immediately distinguish preparing, learning and testing instead of confronting an undifferentiated grid of AI tools.

The public text describes capability and information groups only. Exact product layout, colors, spacing, animation timing, responsive RTL accessibility, empty/loading/error states, performance and live interactions remain UNVERIFIED unless expressly noted. Official product claims about outcomes are not independently verified.

## ASCEND original direction — PROPOSED
Study Environment / Lesson / Review: for one Visual Basic or Switching concept, surface the current next action, a short explanation, a held-back recall prompt and correction. Keep a clear route back to previous chunk and later review rather than advertise unrelated modes.

### Visual, interaction and accessibility proposal
Use a single prominent action with secondary collapsible notes/source control. Quiet spacing and visible progress reflect actual lesson state; no synthetic streak or automatic looping decorative motion. Keep CTA above fold at 390px, keyboard reachable.

Keep ADE authoritative for design tokens, Botanical Luxury identity and RTL, Figma for layouts, short 110–240 ms local motions where appropriate, with prefers-reduced-motion, text contrast, keyboard focus and static fallbacks. The ASCEND design proposal is original and not a clone. Use source-grounded small chunks, attempt before solution, correction linked to prior concept, and spaced retrieval where applicable.

### Candidate tools and skills — not installation status
Existing TipTap/Motion if useful, Vitest and Playwright; ascend-learning-engine, source evidence guard and Arabic UX microcopy.

### Acceptance (future tests, not executed)
Synthetic Switching lesson resumes exactly after reload; expected source-linked explanation and recall question appear in order; pre-submit response contains no solution; feedback cites authorized solution; next review persists once on replay.

## Rights and access limits

Carried forward from existing registry audit: **official_terms_or_rights_evidence_reviewed**. Service code, design and media proprietary.

Prior official rights evidence links:
- https://www.studyfetch.com/legal/tos

Reference only. No permission to reproduce or redistribute interface screenshots, icons, illustrations, model geometry, source code or third-party assets is inferred. Specific asset rights and terms must be separately verified; no account connection or paid service required for this proposal.

No tutor, quizzes, generated visuals, exam content quality, feature availability or pricing tested; no asset reuse.

[Registry evidence](../../../registries/inspiration-library.json) · [Direct HTTP and rights audit](../../inspiration/DIRECT_HTTP_AND_RIGHTS_AUDIT_2026-12-26.md)

</details>
