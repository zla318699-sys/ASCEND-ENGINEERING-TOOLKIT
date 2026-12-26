# 38 — Goodnotes

[A38 · سجل الفحص](../ACCESS_LEDGER.md#a38) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Additional** · لطالب يضيف تعليقًا بالقلم أو لوحة المفاتيح إلى مستند. [المدخل المسجّل](https://www.goodnotes.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://www.goodnotes.com/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (20، 121) بحجم 350×70، خط 28px، محاذاة `center`، لون `#111213` | 18 منها 15 روابط | 2 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (263، 153) بحجم 754×115، خط 48px، محاذاة `center`، لون `#111213` | 23 منها 18 روابط | 1 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#ffffff`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `BUTTON`، داخل حدود النافذة، وطابق `:focus-visible`.
- لمقارنة زمنية محدودة رُصد 2 ثم 2 بعد Tab ومحاكاة تقليل الحركة في العرض الضيق نفسه. لا يُنسب الفرق إلى إعداد واحد. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[أقسام الكتابة والتعليق والعودة بين الأجهزة](https://www.goodnotes.com/)

يصف الموقع كتابة يدوية ونصية وتعليقًا فوق وثيقة. لكل وسيلة معنى مختلف عن تعديل أصل الملف.

[دليل الحقوق أو حدود الاستعمال](https://www.goodnotes.com/terms-and-conditions) · تصنيف السجل السابق «مصدر حقوق». تتطلب القوالب والدفاتر والعناصر حقوقًا خاصة بكل أصل.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R03 المكتبة](../SCREEN_BY_SCREEN_ANALYSIS.md#r03) · [R23 الملاحظات](../SCREEN_BY_SCREEN_ANALYSIS.md#r23)

وفّر فوق مخطط المعالج طبقة ملاحظة لها اسم نصي، مع حقل «اشرح الجزء بكلامك» لمن لا يستخدم قلمًا. أبقِ الورقة الأصلية منفصلة.

- **الوسيلة** · طبقة SVG مرتبطة بإحداثيات نسبية مع TipTap للنص. مهارة ascend-design-system لبديل غير معتمد على القلم. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · تكبير الصفحة لا يزيح الموضع النسبي. يمكن من لوحة المفاتيح الوصول لنفس الشرح وحذفه دون تغيير ملف المادة.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

دقة القلم وتزامن الخط اليدوي على الأجهزة. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://www.goodnotes.com/
- Current evidence: https://www.goodnotes.com/
- Current retrieval: public landing page text retrieved. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 200; final URL https://www.goodnotes.com/. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

Retrieved public navigation and feature labels identify handwriting, whiteboards, typed documents, PDF annotation, search, and collaboration. The site describes students/education and tablet-dependent work. Actual renders of editor tools were not inspected.

**Audience:** Students and educators, tablet-first professionals.

**UX principle and visual limits:** Keep an annotation spatially associated with its document rather than detached from its evidence. Make writing, typing and reviewing clear distinct modes. No observed visual design/animation claims.

## PROPOSED — original ASCEND adaptation

Library / Learning Studio / Mistake Notebook: a page-first PDF viewer with selection/keyboard annotations and optional pen drawing. Maintain immutable originals and a separate annotation layer; support a plain text alternative to drawing. Do not require large infinite canvas or 3D for note taking.

**Candidate tools and skills:** PDF viewer after dependency check, SVG/standard CSS annotations, existing TipTap for text, `ascend-design-system`, `ascend-learning-engine`, `source-evidence-guard`. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] At 392 px Arabic RTL, page and selection survive reload and annotation is keyboard accessible.
- [ ] Create, edit and remove only an owned annotation; original file contents remain unmodified.
- [ ] Store and retrieve by learner/file/page, deny cross-tenant access, retain a text representation for assistive technology.

## UNVERIFIED and rights

The visual UI, live handwriting, PDF annotation, collaboration, responsive layouts, motion/3D, screen-reader behavior and performance were not tested.

Prior https://www.goodnotes.com/terms-and-conditions addresses user content and an app license subject to marketplace/platform terms; individual templates and third-party content require rights review. No asset redistribution.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.

</details>
