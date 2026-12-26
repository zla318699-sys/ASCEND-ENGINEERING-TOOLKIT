# 16. Gizmo

[A16 · سجل الفحص](../ACCESS_LEDGER.md#a16) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**AI** · لمن يريد تنويع التدريب على تذكر مفردات أو مفاهيم. [المدخل المسجّل](https://gizmo.ai/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://gizmo.ai/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (16، 176) بحجم 358×96، خط 48px، محاذاة `center` | 5 منها 5 روابط | 3 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (256، 176) بحجم 768×192، خط 96px، محاذاة `center` | 7 منها 6 روابط | 5 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#ffffff`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لمقارنة زمنية محدودة رُصد 3 ثم 3 بعد Tab ومحاكاة تقليل الحركة في العرض الضيق نفسه. لا يُنسب الفرق إلى إعداد واحد. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[دليل أسلوب الحفظ وتغيير هيئة السؤال](https://help.gizmo.ai/en/articles/13906596-how-does-memorise-mode-work)

يصف الدليل تسمية كلمات للاختبار وتبديل صيغة التدريب بين الكتابة والبطاقات ومزيج من الأنماط.

[دليل الحقوق أو حدود الاستعمال](https://gizmo.ai/terms-and-conditions) · تصنيف السجل السابق «مصدر حقوق». اعرض فكرة تنويع الأسئلة مستقلة عن بطاقات الغير وعلامات الخدمة وإشعاراتها.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R04 المراجعة المتباعدة](../SCREEN_BY_SCREEN_ANALYSIS.md#r04) · [R15 الدرس](../SCREEN_BY_SCREEN_ANALYSIS.md#r15)

اختار تحليل الشاشات المبدأ أيضًا في [R16 دفتر الأخطاء](../SCREEN_BY_SCREEN_ANALYSIS.md#r16).

اطلب أولًا كتابة مصطلح من درس المعالج. بعد محاولة غير مكتملة اعرض مقارنة موجّهة وسجّل أن الطالب تلقى عونًا.

- **الوسيلة** · حالة نموذج React وVitest لفصل الاستدعاء الحر عن الإجابة المُعانة. مهارة ascend-learning-engine لتسلسل الصعوبة. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · يحفظ تبديل الصيغة معرّف الهدف ودرجة العون. لا تُسجل إجابة اختيرت من قائمة كنجاح في استدعاء حر.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

الخوارزمية الفعلية وعدالة خلط الصيغ أو مستوى الصعوبة. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


**تحقق / verification:** 2026-12-26 · PUBLIC_LANDING_RETRIEVED · product capability DOCUMENTED, not runtime-tested.

## Evidence and provenance

Registry's historical direct HTTP GET: 200; final URL https://gizmo.ai/. This is the earlier unauthenticated HTTP audit, not a new measurement. Today the official public content was retrieved using web-open/search (text and accessible descriptions; no rendered product screenshots inspected).

Fresh public sources:
- https://gizmo.ai/
- https://help.gizmo.ai/en/articles/13906596-how-does-memorise-mode-work

No sign-in, purchase, provider contact, or protected-access bypass. No external application runtime was invoked. Public page retrieval does not prove availability of live features, pricing or licensing.

## Audience and product purpose — DOCUMENTED
Students practicing recall and revising decks.

The public page advertises AI quizzes and converting sources to flashcards; official help documents adaptive resurfacing, active recall, and different question types (including multiple-choice and highlighted terms). No claims about academic outcomes validated.

## UX interpretation — analysis, not a pixel audit
Small repeated recall attempts should expose the specific weak concept and allow purposeful correction.

The public text describes capability and information groups only. Exact product layout, colors, spacing, animation timing, responsive RTL accessibility, empty/loading/error states, performance and live interactions remain UNVERIFIED unless expressly noted. Official product claims about outcomes are not independently verified.

## ASCEND original direction — PROPOSED
Review: prompt one source-anchored Networking concept; choose or type a response; record the reason for an error; reframe the weak point using a different synthetic question. Provide optional question type toggle without silently changing mastery logic.

### Visual, interaction and accessibility proposal
One focal area, concise progress derived from events; restrained confirmation and error transitions. Never use color as sole feedback or grade promises. Keyboard-equivalent answers and static reduced-motion feedback.

Keep ADE authoritative for design tokens, Botanical Luxury identity and RTL, Figma for layouts, short 110–240 ms local motions where appropriate, with prefers-reduced-motion, text contrast, keyboard focus and static fallbacks. The ASCEND design proposal is original and not a clone. Use source-grounded small chunks, attempt before solution, correction linked to prior concept, and spaced retrieval where applicable.

### Candidate tools and skills — not installation status
Existing backend, Vitest/Motion; source-evidence-guard, misconception-detector and retrieval/question matching skills.

### Acceptance (future tests, not executed)
A wrong answer leads to a distinct source-backed retry; each attempt's answer is withheld until submit, events are unique, due date and metric trace to actual fixture events. Test typed and selectable response paths and screen-reader status.

## Rights and access limits

Carried forward from existing registry audit: **official_terms_or_rights_evidence_reviewed**. Redistribution and removal of proprietary notices restricted.

Prior official rights evidence links:
- https://gizmo.ai/terms-and-conditions

Reference only. No permission to reproduce or redistribute interface screenshots, icons, illustrations, model geometry, source code or third-party assets is inferred. Specific asset rights and terms must be separately verified; no account connection or paid service required for this proposal.

No actual card generation, personalization, grading, social features or monetization tested. Testimonials are promotional, not evidence of outcomes.

[Registry evidence](../../../registries/inspiration-library.json) · [Direct HTTP and rights audit](../../inspiration/DIRECT_HTTP_AND_RIGHTS_AUDIT_2026-12-26.md)

</details>
