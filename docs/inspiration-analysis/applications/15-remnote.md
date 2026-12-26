# 15. RemNote

[A15 · سجل الفحص](../ACCESS_LEDGER.md#a15) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**AI** · لمن يربط ملاحظاته ومراجعاته بملفات الدرس. [المدخل المسجّل](https://www.remnote.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://www.remnote.com/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (16، 198) بحجم 358×135، خط 36px، محاذاة `center`، لون `#292936` | 3 منها 3 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (172، 179) بحجم 936×50، خط 40px، محاذاة `center`، لون `#292936` | 28 منها 26 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#ffffff`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[العناوين الخاصة بالتدوين والتعليق على الملفات وجدولة البطاقات](https://www.remnote.com/) · [مرجع مكمّل](https://www.remnote.com/feature/spaced-repetition)

تضع الصفحة اقتراحات البطاقات ومواعيد الامتحان بجوار التدوين والقارئ، فيسهل تصور الانتقال بينهما.

[دليل الحقوق أو حدود الاستعمال](https://help.remnote.com/en/articles/8766549-can-i-sell-content-i-ve-created-in-remnote) · تصنيف السجل السابق «جزئي». الاستثناء جزئي. تتناول المساعدة ما ينشره المستخدم. لا تحسم شروط الخدمة الكاملة ولا حق استعمال أصول المنصة.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R04 المراجعة المتباعدة](../SCREEN_BY_SCREEN_ANALYSIS.md#r04) · [R16 دفتر الأخطاء](../SCREEN_BY_SCREEN_ANALYSIS.md#r16) · [R23 الملاحظات](../SCREEN_BY_SCREEN_ANALYSIS.md#r23)

عند الخلط بين المفتاح الأساسي والأجنبي، حوّل سطرًا يختاره الطالب إلى بطاقة مرتبطة بصفحة المرجع. احفظ السطر الخاص منفصلًا عن النص القابل للتقييم.

- **الوسيلة** · TipTap لتحديد الفقرة وDexie لمسودة خاصة. مهارة ascend-learning-engine لمراجعة الارتباط بالمصدر. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · تعديل الملاحظة لا يغيّر المرجع أو مفتاح الحل. حذفها يزيل النص الخاص من البطاقة مع إبقاء معرّف المفهوم المسموح.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

ما إذا كانت الروابط تتحدث بعد تعديل الملاحظة وسياسة حقوق الخدمة الكاملة. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


**تحقق / verification:** 2026-12-26 · PUBLIC_LANDING_RETRIEVED · product capability DOCUMENTED, not runtime-tested.

## Evidence and provenance

Registry's historical direct HTTP GET: 200; final URL https://www.remnote.com/. This is the earlier unauthenticated HTTP audit, not a new measurement. Today the official public content was retrieved using web-open/search (text and accessible descriptions; no rendered product screenshots inspected).

Fresh public sources:
- https://www.remnote.com/
- https://help.remnote.com/en/articles/8766549-can-i-sell-content-i-ve-created-in-remnote

No sign-in, purchase, provider contact, or protected-access bypass. No external application runtime was invoked. Public page retrieval does not prove availability of live features, pricing or licensing.

## Audience and product purpose — DOCUMENTED
Learners building durable knowledge and preparing exams, especially students with rich lecture notes.

Public site documents notes with embedded cards, PDF markup, source-page-linked flashcards, quizzes, scheduling, mastery by topic and offline note-taking. It advertises core functions as free and advanced AI under paid plans; actual entitlements not tested.

## UX interpretation — analysis, not a pixel audit
A card belongs to a specific concept and source; review a mistake in context instead of creating disconnected note piles.

The public text describes capability and information groups only. Exact product layout, colors, spacing, animation timing, responsive RTL accessibility, empty/loading/error states, performance and live interactions remain UNVERIFIED unless expressly noted. Official product claims about outcomes are not independently verified.

## ASCEND original direction — PROPOSED
Review / Mistake Notebook: make concept-linked correction/retry cards that point to original source and error reason. Offer configurable 1, 4, 7, 14, 30, 60 day proposed retrieval intervals and explicit missed-session state.

### Visual, interaction and accessibility proposal
Use one readable question panel and optional compact note/source panel. Render due state with text and accessible status, not color alone. Original diagrams and source-linked cards, no copied proprietary product visuals.

Keep ADE authoritative for design tokens, Botanical Luxury identity and RTL, Figma for layouts, short 110–240 ms local motions where appropriate, with prefers-reduced-motion, text contrast, keyboard focus and static fallbacks. The ASCEND design proposal is original and not a clone. Use source-grounded small chunks, attempt before solution, correction linked to prior concept, and spaced retrieval where applicable.

### Candidate tools and skills — not installation status
Backend event scheduling + Vitest first; existing TipTap for editing; Dexie only if approved for scoped client cache; ascend-learning-engine and spaced-repetition skills.

### Acceptance (future tests, not executed)
Seed incorrect and corrected Database concept attempts. Verify immutable source link, answer withheld before attempt, reason logged, next review computed from configured interval, duplicate attempt ID creates neither new review nor XP, and reload resumes intended card.

## Rights and access limits

Carried forward from existing registry audit: **partial_official_evidence**. RemNote help addresses user-created content and says publicly shared profile content grants users an irrevocable free-use license. This is not a blanket license for RemNote interface or all user content.

Prior official rights evidence links:
- https://www.remnote.com/terms
- https://help.remnote.com/en/articles/8766549-can-i-sell-content-i-ve-created-in-remnote

Reference only. No permission to reproduce or redistribute interface screenshots, icons, illustrations, model geometry, source code or third-party assets is inferred. Specific asset rights and terms must be separately verified; no account connection or paid service required for this proposal.

No live product functionality tested. Full service terms remain PARTIAL: current public footer points to https://www.remnote.com/terms_of_service but web retrieval returned inaccessible/Internal Error; registry also recorded 404 for /terms and /terms_of_service. User-created content guidance is not a substitute or license to copy the interface.

[Registry evidence](../../../registries/inspiration-library.json) · [Direct HTTP and rights audit](../../inspiration/DIRECT_HTTP_AND_RIGHTS_AUDIT_2026-12-26.md)

</details>
