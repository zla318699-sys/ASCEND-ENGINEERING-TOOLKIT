# 37 — Readwise Reader

[A37 · سجل الفحص](../ACCESS_LEDGER.md#a37) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Additional** · لقارئ كثيف يريد الرجوع إلى سياق مقطع محدد. [المدخل المسجّل](https://readwise.io/read)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.
- **Craft Anything** · نافذة 390×844، مستند 390×11894 بحالة `complete`. 22 رابطًا و2 نموذجًا و56 وسم صورة. هذه أعداد بنيوية فقط.

**Playwright** · عينة من [المسار العام](https://readwise.io/read) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H2` عند (27، 107) بحجم 148×20، خط 15px، محاذاة `left`، لون `#ffffff` | 6 منها 3 روابط | 6 |
| 1280×800 مع تقليل الحركة | 1280px | `H2` عند (134، 109) بحجم 416×24، خط 18px، محاذاة `left`، لون `#ffffff` | 6 منها 3 روابط | 2 |

- الاتجاه المحسوب `ltr`، ولم يُرصد وسم لغة غير فارغ على الجذر. لون خلفية `body` المصرّح به `#000000`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لمقارنة زمنية محدودة رُصد 6 ثم 2 بعد Tab ومحاكاة تقليل الحركة في العرض الضيق نفسه. لا يُنسب الفرق إلى إعداد واحد. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[تجميع القراءة والتعليق ومصادر PDF](https://readwise.io/read)

يعرض الموقع وسائل قراءة متعددة تحت مدخل واحد، مع إبراز المقاطع أثناء القراءة.

[دليل الحقوق أو حدود الاستعمال](https://readwise.io/terms-of-service) · تصنيف السجل السابق «مصدر حقوق». تبقى حقوق المقال أو الكتاب الأصلي مستقلة عن أداة الحفظ والتعليق.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R03 المكتبة](../SCREEN_BY_SCREEN_ANALYSIS.md#r03) · [R07 اسأل](../SCREEN_BY_SCREEN_ANALYSIS.md#r07) · [R23 الملاحظات](../SCREEN_BY_SCREEN_ANALYSIS.md#r23)

اسمح لزين بحفظ موضع تعريف في صفحة من ملف الشبكات. إذا رُفع إصدار جديد، اعرض «راجع مكان الاقتباس» بدل ربطه آليًا برقم الصفحة القديم.

- **الوسيلة** · PDF.js لتحديد الصفحة وDexie للموضع الخاص. مهارة ascend-learning-engine لتمييز نسخة المصدر. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · بعد إدراج صفحة قبل الموضع القديم يتوقف الربط الملتبس. عند إعادة التأكيد يفتح السؤال المقطع من الإصدار الصحيح.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

ثبات التحديد بعد تحديث الملف أو مزامنة القارئ. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://readwise.io/read
- Current evidence: https://readwise.io/read
- Current retrieval: public landing page text retrieved. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 200; final URL https://readwise.io/read. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

The product page describes consolidating web and ebook reading, annotation/highlighting, PDF imports, feed subscriptions and transcript highlighting. The landing includes named inbox/mobile image links; these images and the reading application were not viewed.

**Audience:** Researchers, students and heavy readers.

**UX principle and visual limits:** Keep reading, highlighting and source navigation in one place, with resumable progress and a distraction-light reading mode. Actual styling, animation/3D and cross-device sync are untested.

## PROPOSED — original ASCEND adaptation

Library / Study: operate only on approved existing Drive documents. Store note and highlight offsets with stable learner, source file and page identifiers, preserve original file and distinguish PDF page from extracted OCR passage. Use a highlight-to-recall proposal that a student can edit; refuse to invent citation pages.

**Candidate tools and skills:** PDF.js if justified after current reader inventory, MiniSearch, Dexie for approved local metadata, TipTap notes; `source-evidence-guard`, `ascend-learning-engine`, `ascend-toolkit-governance`. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] Duplicate annotation save remains idempotent; original PDF hash identical before/after.
- [ ] Open a note and recover exact file/page; unreadable OCR is marked uncertain rather than generating unsupported text.
- [ ] A removed/unauthorized source fails safely and cached index respects learner permissions.

## UNVERIFIED and rights

No user data imported, no Reader account, no runtime annotation/reader test, no motion/3D/mobile/RTL/a11y or performance benchmark.

The prior registry records https://readwise.io/terms-of-service restrictions on commercial exploitation/resale of service material. No source extracts, UI, images, or Reader assets copied.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.

</details>
