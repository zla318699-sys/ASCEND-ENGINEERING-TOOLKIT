# 36 — Craft

[A36 · سجل الفحص](../ACCESS_LEDGER.md#a36) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Additional** · لكاتب يريد الانتقال بين ملاحظة ووثيقة وخطة. [المدخل المسجّل](https://www.craft.do/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

**Playwright** · عينة من [المسار العام](https://www.craft.do/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (36، 112) بحجم 318×144، خط 48px، محاذاة `center`، لون `#030302` | 22 منها 19 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (307، 102) بحجم 666×132، خط 66px، محاذاة `center`، لون `#030302` | 10 منها 8 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#fcf9f7`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[مدخل يجمع المستندات والملاحظات والمهام](https://www.craft.do/)

تجمع صفحة المنتج الكتابة والتخطيط ضمن مستند، وتعرض استخدامات مختلفة للنص نفسه.

[دليل الحقوق أو حدود الاستعمال](https://www.craft.do/terms) · تصنيف السجل السابق «مصدر حقوق». تتطلب الوجهة عرضًا برمجيًا. لا يُستنتج ترخيص لقالب أو وسائط من دليل المنتج.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R23 الملاحظات](../SCREEN_BY_SCREEN_ANALYSIS.md#r23) · [R15 الدرس](../SCREEN_BY_SCREEN_ANALYSIS.md#r15)

اختار تحليل الشاشات المبدأ أيضًا في [R10 استوديو الشكل](../SCREEN_BY_SCREEN_ANALYSIS.md#r10).

حوّل فقرة من ملاحظات المعالج إلى مسودة تقرير بعنوان وفرع ومهمة تحقق، مع مرجع صفحة مستقل لكل فقرة.

- **الوسيلة** · TipTap لإبقاء بنية التقرير وDexie لحفظ التحرير محليًا. مهارة ascend-design-system للنص العربي المختلط. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · بعد التعارض بين جهازين توجد نسختان يمكن تمييزهما. تظهر عبارة المزامنة النهائية بعد رد الخادم فقط، مع بقاء ترقيم الفقرات.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

التحرير المتزامن ودقة الحفظ حال قطع الاتصال. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://www.craft.do/
- Current evidence: https://www.craft.do/
- Current retrieval: public landing page text retrieved. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 200; final URL https://www.craft.do/. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

Public homepage describes documents, tasks, calendar, whiteboards and daily notes; it includes examples for students and educators. Feature image links were listed, but no actual editor screen was examined.

**Audience:** Students, creators, educators and professionals arranging written work.

**UX principle and visual limits:** An editorial document can offer one primary action and coherent content hierarchy. A rich note need not become an overloaded workspace. Color, typography, animation and actual screen hierarchy remain unverified.

## PROPOSED — original ASCEND adaptation

Study / Lesson / Mistake Notebook: an original source-linked editorial note editor with a heading, compact concept explanation, code examples, one active recall card and a clear next action; expose source evidence via stable file/page identifiers. Defer free-form canvas until an actual study problem justifies it.

**Candidate tools and skills:** Existing TipTap candidate with controlled schema, CSS/Motion for focus and feedback, `ascend-design-system`, `ascend-learning-engine`, `arabic-ux-microcopy` and `source-evidence-guard`. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] Rich-text Arabic, inline Latin terms and code survive edit/save/reload without reversing text order or breaking IME.
- [ ] One keyboard-operable citation opens the exact authorized page; empty/loading/error states retain a single recovery action.
- [ ] A short recall card remains unanswerable via hidden answer data until submit.

## UNVERIFIED and rights

No editor use, screenshots, animation/3D, screen-reader or mobile RTL test. No service login or subscription.

Existing registry https://www.craft.do/terms notes indexed service rights evidence but minimal live JS retrieval; confirm exact current wording for any specific reused resource. No design/assets/code copied.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.

</details>
