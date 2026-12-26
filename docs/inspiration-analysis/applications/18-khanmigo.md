# 18. Khanmigo

[A18 · سجل الفحص](../ACCESS_LEDGER.md#a18) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**AI** · للطالب الذي يحتاج تلميحًا ولمعلم يتابع مسار الشرح. [العنوان الأصلي](https://www.khanacademy.org/khan-labs) · [khanmigo.ai/](https://khanmigo.ai/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · 301 → [khanmigo.ai](https://khanmigo.ai/) · HTTP 200 · `text/html`
- **الدليل النصي** · استُرجع وصف المسارات من المدخل الجديد، وتطلبت المعاينة فحص العنوان الحالي مباشرة.
- **Craft Anything** · نافذة 390×844، مستند 390×844 بحالة `loading`. 0 رابطًا و0 نموذجًا و0 وسم صورة. هذه أعداد بنيوية فقط.

**Playwright** · عينة من [المسار العام](https://khanmigo.ai/) دون حساب. لم يكفِ المدخل الأصلي في نافذة 390px. تحقق القياس التالي بفتح الوجهة المحددة أعلاه بعد انتظار أطول.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 460px | `H1` عند (50، 83) بحجم 290×64، خط 28px، محاذاة `center`، لون `#000000` | 9 منها 5 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (275، 181) بحجم 730×104، خط 48px، محاذاة `center`، لون `#000000` | 12 منها 9 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#ffffff`، ولا يُستنتج منه اللون خلف النص. زاد عرض المستند 70px على عرض النافذة. يستحق ذلك اختبار تجاوز أفقي بتحميل كامل قبل الحكم.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[تقسيم المساعدة إلى مسار للطالب وآخر للمدرس والأسرة](https://khanmigo.ai/)

يصف المسار التعليمي توجيه المتعلم بأسئلة بدلاً من إعطائه الحل مباشرة.

[دليل الحقوق أو حدود الاستعمال](https://www.khanacademy.org/about/docs/khan-academy-terms-of-service) · [دليل إضافي بنطاقه الخاص](https://en.khanacademy.org/about/docs/khan-academy-terms-of-service) · تصنيف السجل السابق «مصدر حقوق». لم يثبت إذن عام لمحتوى الدروس. تحقق من شروط المادة ومنتج التدريس ونوع الحساب.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R07 اسأل](../SCREEN_BY_SCREEN_ANALYSIS.md#r07) · [R15 الدرس](../SCREEN_BY_SCREEN_ANALYSIS.md#r15)

اختار تحليل الشاشات المبدأ أيضًا في [R02 بيئة المذاكرة](../SCREEN_BY_SCREEN_ANALYSIS.md#r02).

عند سؤال عن شرط SQL اسأل عن الصفوف التي ينبغي الاحتفاظ بها. لا تفتح الحل من لوحة «اسأل» أثناء الاستدعاء أو الاختبار.

- **الوسيلة** · قواعد الجلسة في FastAPI واختبارات Pytest للمسارات الجانبية. مهارة ascend-learning-engine لترتيب التلميحات. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · اطلب الحل من نافذة ثانية أثناء الاستدعاء. يبقى الحل محجوبًا ويظهر تلميح مأذون فقط. بعد التسليم يظهر سبب التصحيح ومصدره.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

ثبات الحجب وجودة التوجيه مع حساب مدفوع. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


**تحقق / verification:** 2026-12-26 · PUBLIC_LANDING_RETRIEVED · product capability DOCUMENTED, not runtime-tested.

## Evidence and provenance

Registry's historical direct HTTP GET: 200; final URL https://www.khanacademy.org/khan-labs. This is the earlier unauthenticated HTTP audit, not a new measurement. Today the official public content was retrieved using web-open/search (text and accessible descriptions; no rendered product screenshots inspected).

Fresh public sources:
- https://khanmigo.ai/

No sign-in, purchase, provider contact, or protected-access bypass. No external application runtime was invoked. Public page retrieval does not prove availability of live features, pricing or licensing.

## Audience and product purpose — DOCUMENTED
Educators, schools/districts, learners and writers.

Public page documents AI teaching support and learning assistance, including guidance that encourages problem solving instead of immediately providing direct answers. Examples include SQL and writing. No tutoring session opened.

## UX interpretation — analysis, not a pixel audit
Scaffold reasoning; ask learner to retrieve or predict first, use hints that reveal only what the learner needs, then correct using evidence.

The public text describes capability and information groups only. Exact product layout, colors, spacing, animation timing, responsive RTL accessibility, empty/loading/error states, performance and live interactions remain UNVERIFIED unless expressly noted. Official product claims about outcomes are not independently verified.

## ASCEND original direction — PROPOSED
Ask / Lesson: an original hint ladder for SQL or STP that acknowledges a misconception, requests a next reasoning step, and provides explanation after an attempt or explicit reveal policy. Keep hints source-bound and link the prior concept.

### Visual, interaction and accessibility proposal
Clear conversation turn hierarchy without decorative AI clutter. Separate hint, attempt, feedback, source and next-step actions; explicit uncertainty when no authoritative source supports an answer.

Keep ADE authoritative for design tokens, Botanical Luxury identity and RTL, Figma for layouts, short 110–240 ms local motions where appropriate, with prefers-reduced-motion, text contrast, keyboard focus and static fallbacks. The ASCEND design proposal is original and not a clone. Use source-grounded small chunks, attempt before solution, correction linked to prior concept, and spaced retrieval where applicable.

### Candidate tools and skills — not installation status
Current tutor/API, source-evidence-guard, misconception-detector, ascend-learning-engine, Vitest; no paid Khanmigo integration.

### Acceptance (future tests, not executed)
Given an incorrect STP prediction, a first hint does not contain final answer. Log hint/attempt events, accept only one mastery update per attempt ID, and verify feedback cites fixture source; refuse unsupported facts. Keyboard can reach hint and answer controls.

## Rights and access limits

Carried forward from existing registry audit: **official_terms_or_rights_evidence_reviewed**. Indexed Khan Academy terms restrict downloading or distributing licensed educational content unless alternate terms apply and prohibit commercial exploitation absent prior written agreement. Individual content and Khanmigo-specific terms must be checked.

Prior official rights evidence links:
- https://www.khanacademy.org/about/tos
- https://www.khanacademy.org/about/docs/khan-academy-terms-of-service
- https://en.khanacademy.org/about/docs/khan-academy-terms-of-service
- https://de.khanacademy.org/about/docs/khan-academy-terms-of-service?continue=%2Fv%2Fusing-the-quadratic-formula

Reference only. No permission to reproduce or redistribute interface screenshots, icons, illustrations, model geometry, source code or third-party assets is inferred. Specific asset rights and terms must be separately verified; no account connection or paid service required for this proposal.

Prior HTTP audit followed redirect to https://www.khanacademy.org/khan-labs; fresh public official page returned content at requested domain. No live tutoring, quality, free eligibility, district access or response safeguards independently verified.

[Registry evidence](../../../registries/inspiration-library.json) · [Direct HTTP and rights audit](../../inspiration/DIRECT_HTTP_AND_RIGHTS_AUDIT_2026-12-26.md)

</details>
