# 19. Obsidian

[A19 · سجل الفحص](../ACCESS_LEDGER.md#a19) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Knowledge** · لكاتب أو طالب يبني شبكة معارف انطلاقًا من ملاحظاته. [المدخل المسجّل](https://obsidian.md/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.
- **Craft Anything** · نافذة 390×844، مستند 390×9127 بحالة `complete`. 124 رابطًا و0 نموذجًا و5 وسم صورة. هذه أعداد بنيوية فقط.

**Playwright** · عينة من [المسار العام](https://obsidian.md/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (20، 156) بحجم 351×112، خط 50.7px، محاذاة `center`، لون `#eeeeee` | 22 منها 21 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (80، 186) بحجم 672×60، خط 60px، محاذاة `start`، لون `#eeeeee` | 11 منها 10 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `html` المصرّح به `#0f0f0f`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`. فتح Enter عنصر تفاصيل عامًا ثم طواه Enter ثانٍ. تأكدت العودة من حالة `open`، دون إرسال نموذج.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[دليل الرسم المحلي وضبط عمق الجوار](https://obsidian.md/help/plugins/graph) · [مرجع مكمّل](https://obsidian.md/help/links)

يعرض الدليل إمكانية حصر الروابط حول الملاحظة النشطة وتغيير عمق الرسم.

[دليل الحقوق أو حدود الاستعمال](https://obsidian.md/terms) · تصنيف السجل السابق «مصدر حقوق». لا تدخل إضافات المجتمع أو شعارات المنتج ضمن المقترح.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R13 خريطة المفاهيم](../SCREEN_BY_SCREEN_ANALYSIS.md#r13) · [R16 دفتر الأخطاء](../SCREEN_BY_SCREEN_ANALYSIS.md#r16)

اختار تحليل الشاشات المبدأ أيضًا في [R11 قصر الذاكرة](../SCREEN_BY_SCREEN_ANALYSIS.md#r11) · [R22 صفحة غير موجودة](../SCREEN_BY_SCREEN_ANALYSIS.md#r22).

ابدأ من مفهوم المنفذ في الشبكات واعرض المتطلب السابق وعلاقة واحدة تفسّر خطأ الطالب. وسّع المجموعة عند الطلب مع بديل مرتب.

- **الوسيلة** · React Flow عند فتح الخريطة، وقائمة متداخلة تشترك في المعرّفات. مهارة ascend-design-system لحركة التركيز. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · مع روابط دائرية وعمق اثنين لا تتكرر العقدة. عدد المعرّفات في الرسم والقائمة متساوٍ، والرجوع يعيد العقدة النشطة.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

سهولة التنقل بين عقد كبيرة أو توافق الاتجاه العربي. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


**تحقق / verification:** 2026-12-26 · PUBLIC_LANDING_RETRIEVED · product capability DOCUMENTED, not runtime-tested.

## Evidence and provenance

Registry's historical direct HTTP GET: 200; final URL https://obsidian.md/. This is the earlier unauthenticated HTTP audit, not a new measurement. Today the official public content was retrieved using web-open/search (text and accessible descriptions; no rendered product screenshots inspected).

Fresh public sources:
- https://obsidian.md/
- https://obsidian.md/help/plugins/graph
- https://obsidian.md/help/links

No sign-in, purchase, provider contact, or protected-access bypass. No external application runtime was invoked. Public page retrieval does not prove availability of live features, pricing or licensing.

## Audience and product purpose — DOCUMENTED
Note-takers and knowledge workers managing connected notes.

Public landing has localized language choices including Arabic and describes a flexible notes app. Official help documents graph nodes, internal links, local graph depth, filters and keyboard pan/zoom; linking to notes, headings and blocks. It notes a portability limitation for block syntax. No app graph exercised.

## UX interpretation — analysis, not a pixel audit
Show relationships and local context around a concept, but make underlying record and source accessible without exploring the graph.

The public text describes capability and information groups only. Exact product layout, colors, spacing, animation timing, responsive RTL accessibility, empty/loading/error states, performance and live interactions remain UNVERIFIED unless expressly noted. Official product claims about outcomes are not independently verified.

## ASCEND original direction — PROPOSED
Concept Map / Library: store canonical concept IDs, source references and typed edges (prerequisite/related/misconception). Offer local graph depth, filters, searchable list fallback and drill-through to original source. Preserve links after display name edits.

### Visual, interaction and accessibility proposal
Graph labels fit bilingual RTL; focus selected node and show clear back route to source. A keyboard list is first-class. Motion only in short selection or deliberate zoom, not perpetual layout force animation.

Keep ADE authoritative for design tokens, Botanical Luxury identity and RTL, Figma for layouts, short 110–240 ms local motions where appropriate, with prefers-reduced-motion, text contrast, keyboard focus and static fallbacks. The ASCEND design proposal is original and not a clone. Use source-grounded small chunks, attempt before solution, correction linked to prior concept, and spaced retrieval where applicable.

### Candidate tools and skills — not installation status
Existing @xyflow/react/React Flow, MiniSearch, TipTap where appropriate; Playwright, axe, ascend-design-system.

### Acceptance (future tests, not executed)
Three synthetic linked Switching concepts: clicking/list selecting opens correct concept and exact authorized source; rename preserves link ID; keyboard can independently navigate list and zoom/pan graph; cross-tenant concept denied; reduced motion stops nonessential movement.

## Rights and access limits

Carried forward from existing registry audit: **official_terms_or_rights_evidence_reviewed**. Company/licensor retains service content rights.

Prior official rights evidence links:
- https://obsidian.md/terms

Reference only. No permission to reproduce or redistribute interface screenshots, icons, illustrations, model geometry, source code or third-party assets is inferred. Specific asset rights and terms must be separately verified; no account connection or paid service required for this proposal.

Language switch is observed on public marketing page, not proof of Arabic RTL app accessibility. No actual graph rendering, local storage, Sync/Publish, plugins or account inspected.

[Registry evidence](../../../registries/inspiration-library.json) · [Direct HTTP and rights audit](../../inspiration/DIRECT_HTTP_AND_RIGHTS_AUDIT_2026-12-26.md)

</details>
