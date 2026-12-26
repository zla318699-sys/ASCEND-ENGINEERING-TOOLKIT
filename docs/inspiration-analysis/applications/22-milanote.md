# 22. Milanote

[A22 · سجل الفحص](../ACCESS_LEDGER.md#a22) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Knowledge** · لفريق أو فرد يجمع مراجع مشروع ثم يرتّبها. [المدخل المسجّل](https://milanote.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://milanote.com/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (0، 84) بحجم 375×152، خط 40px، محاذاة `center`، لون `#ffffff` | 2 منها 1 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (0، 84) بحجم 1265×133، خط 64px، محاذاة `center`، لون `#ffffff` | 3 منها 3 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#303b4b`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `BUTTON`، داخل حدود النافذة، وطابق `:focus-visible`.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[مراحل حفظ الأفكار وتدوينها ثم تنظيم مشروع](https://milanote.com/)

تربط الصفحة العناصر المرئية بالملاحظات والتعاون، وتفصل جمع المواد عن ترتيبها.

[دليل الحقوق أو حدود الاستعمال](https://milanote.com/legal/terms-of-service) · تصنيف السجل السابق «مصدر حقوق». ملكية مستخدم لخطة أو لوحة لا تمنح حق نشر أمثلة الخدمة أو محتوى أصحابها.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R13 خريطة المفاهيم](../SCREEN_BY_SCREEN_ANALYSIS.md#r13) · [R23 الملاحظات](../SCREEN_BY_SCREEN_ANALYSIS.md#r23)

في التقارير افصل «أدلة خام» و«محاور» و«يحتاج مصدرًا». إظهار سبب نقل العنصر أهم من محاكاة لوحة قابلة للسحب.

- **الوسيلة** · قائمة HTML وأوامر نقل، وPlaywright للتحقق دون فأرة. مهارة ascend-design-system للفئات والأسماء. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · انقل عنصرًا ثم تراجع. يحتفظ بمعرّفه ومصدره، ولا تكشف معاينة المعلم مسودة الطالب أو مرفقاته.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

المشاركة الفعلية وأذونات لوحة الفريق. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


**تحقق / verification:** 2026-12-26 · PUBLIC_LANDING_RETRIEVED · product capability DOCUMENTED, not runtime-tested.

## Evidence and provenance

Registry's historical direct HTTP GET: 200; final URL https://milanote.com/. This is the earlier unauthenticated HTTP audit, not a new measurement. Today the official public content was retrieved using web-open/search (text and accessible descriptions; no rendered product screenshots inspected).

Fresh public sources:
- https://milanote.com/

No sign-in, purchase, provider contact, or protected-access bypass. No external application runtime was invoked. Public page retrieval does not prove availability of live features, pricing or licensing.

## Audience and product purpose — DOCUMENTED
Creative teams and project organizers.

Public site describes gathering notes, pictures, video and sketches into visual boards, recording research and allowing others to view, comment on or edit shared work. No actual collaborator or board session opened.

## UX interpretation — analysis, not a pixel audit
Keep related reference, explanation and next action together without conflating editable notes and authorized source files.

The public text describes capability and information groups only. Exact product layout, colors, spacing, animation timing, responsive RTL accessibility, empty/loading/error states, performance and live interactions remain UNVERIFIED unless expressly noted. Official product claims about outcomes are not independently verified.

## ASCEND original direction — PROPOSED
Library / Learning Studio: one course board with original summary card, permitted source pointer and exercise/todo; equivalent structured mobile list. For Technical Reports use headings, rubric and evidence card, with server-enforced view/editor role if sharing later approved.

### Visual, interaction and accessibility proposal
Small ordered groups with explicit card type, title and status; card reorder via keyboard as alternative to dragging; no third-party screenshot/asset import; no public share by default.

Keep ADE authoritative for design tokens, Botanical Luxury identity and RTL, Figma for layouts, short 110–240 ms local motions where appropriate, with prefers-reduced-motion, text contrast, keyboard focus and static fallbacks. The ASCEND design proposal is original and not a clone. Use source-grounded small chunks, attempt before solution, correction linked to prior concept, and spaced retrieval where applicable.

### Candidate tools and skills — not installation status
TipTap for note editing, optional React Flow if explicit relation graph required, Playwright and role-separation API tests.

### Acceptance (future tests, not executed)
Three distinct card types ordered consistently on desktop/390px RTL; source pointer opens its permitted page; keyboard reorder persists; server rejects mutation by viewer role and unauthorized tenant; no external media imported.

## Rights and access limits

Carried forward from existing registry audit: **official_terms_or_rights_evidence_reviewed**. User and service IP distinguished.

Prior official rights evidence links:
- https://milanote.com/legal/terms-of-service

Reference only. No permission to reproduce or redistribute interface screenshots, icons, illustrations, model geometry, source code or third-party assets is inferred. Specific asset rights and terms must be separately verified; no account connection or paid service required for this proposal.

No board runtime, collaboration permissions, mobile behavior, pricing, motion or visual assets tested.

[Registry evidence](../../../registries/inspiration-library.json) · [Direct HTTP and rights audit](../../inspiration/DIRECT_HTTP_AND_RIGHTS_AUDIT_2026-12-26.md)

</details>
