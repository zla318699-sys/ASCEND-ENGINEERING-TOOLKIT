# 20. Heptabase

[A20 · سجل الفحص](../ACCESS_LEDGER.md#a20) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Knowledge** · لباحث ينظم أفكارًا متعددة من القراءة على لوحة. [المدخل المسجّل](https://heptabase.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://heptabase.com/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (66، 16) بحجم 90×40، خط 18px، محاذاة `start`، لون `#2e2e2e` | 37 منها 4 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (94، 16) بحجم 90×40، خط 18px، محاذاة `start`، لون `#2e2e2e` | 33 منها 8 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#f7f7f7`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[شرح البطاقات على اللوحة والإحالات إلى مصادرها](https://heptabase.com/)

يصف العرض تفكيك مادة إلى بطاقات وإعادة تنظيمها مع إمكان الرجوع للإحالة.

[دليل الحقوق أو حدود الاستعمال](https://heptabase.com/terms_of_service) · تصنيف السجل السابق «مصدر حقوق». الاطلاع الفردي أو الداخلي على الخدمة لا يفوّض إعادة نشر لوحاتها.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R13 خريطة المفاهيم](../SCREEN_BY_SCREEN_ANALYSIS.md#r13) · [R23 الملاحظات](../SCREEN_BY_SCREEN_ANALYSIS.md#r23)

اختار تحليل الشاشات المبدأ أيضًا في [R03 المكتبة](../SCREEN_BY_SCREEN_ANALYSIS.md#r03).

اجمع ثلاث حجج من مصادر التقرير في بطاقات، وضع سؤالًا عن دليل كل حجة قبل تحويل المجموعة إلى مخطط.

- **الوسيلة** · قائمة مع زري نقل قبل استخدام React Flow. مهارة ascend-learning-engine لضبط مواضع الاقتباس. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · بعد تغيير ترتيب الحجج بالكيبورد تبقى لكل حجة إحالتها. لا ينتقل نص من ملف حُجبت صلاحيته إلى التقرير.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

قابلية القراءة عند التصغير أو التحديث التعاوني. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


**تحقق / verification:** 2026-12-26 · PUBLIC_LANDING_RETRIEVED · product capability DOCUMENTED, not runtime-tested.

## Evidence and provenance

Registry's historical direct HTTP GET: 200; final URL https://heptabase.com/. This is the earlier unauthenticated HTTP audit, not a new measurement. Today the official public content was retrieved using web-open/search (text and accessible descriptions; no rendered product screenshots inspected).

Fresh public sources:
- https://heptabase.com/

No sign-in, purchase, provider contact, or protected-access bypass. No external application runtime was invoked. Public page retrieval does not prove availability of live features, pricing or licensing.

## Audience and product purpose — DOCUMENTED
Knowledge workers and learners trying to understand complex sources.

Public site documents whiteboards that break sources into citation-linked cards, nested tags/properties, bidirectional links and block editing. Integration claims are documented only; no plugin or service connection used.

## UX interpretation — analysis, not a pixel audit
Make the source-to-concept transformation traceable and let a learner organize meaning rather than collect raw documents.

The public text describes capability and information groups only. Exact product layout, colors, spacing, animation timing, responsive RTL accessibility, empty/loading/error states, performance and live interactions remain UNVERIFIED unless expressly noted. Official product claims about outcomes are not independently verified.

## ASCEND original direction — PROPOSED
Concept Map / Mistake Notebook: one verified source excerpt becomes a canonical concept card, grouped by chapter or misconception, and able to reopen exact source passage. A mobile list offers the same relationship operations as a board.

### Visual, interaction and accessibility proposal
Readable small set of cards with explicit relation label, bounded whitespace, selected detail inspector; keyboard move/select alternative; no canvas needed for every action.

Keep ADE authoritative for design tokens, Botanical Luxury identity and RTL, Figma for layouts, short 110–240 ms local motions where appropriate, with prefers-reduced-motion, text contrast, keyboard focus and static fallbacks. The ASCEND design proposal is original and not a clone. Use source-grounded small chunks, attempt before solution, correction linked to prior concept, and spaced retrieval where applicable.

### Candidate tools and skills — not installation status
React Flow and TipTap, MiniSearch where appropriate; source guard and ascend-learning-engine, Playwright.

### Acceptance (future tests, not executed)
Create and link two source cards in synthetic lesson, keyboard and pointer relationship edits persist same canonical IDs, repeat creation does not duplicate record, citation opens exact allowed source and no other tenant can access. Verify list matches board.

## Rights and access limits

Carried forward from existing registry audit: **official_terms_or_rights_evidence_reviewed**. Limited personal/internal business use.

Prior official rights evidence links:
- https://heptabase.com/terms_of_service

Reference only. No permission to reproduce or redistribute interface screenshots, icons, illustrations, model geometry, source code or third-party assets is inferred. Specific asset rights and terms must be separately verified; no account connection or paid service required for this proposal.

No Whiteboard, plugin, AI tutor, offline, pricing, rendering or collaboration function tested.

[Registry evidence](../../../registries/inspiration-library.json) · [Direct HTTP and rights audit](../../inspiration/DIRECT_HTTP_AND_RIGHTS_AUDIT_2026-12-26.md)

</details>
