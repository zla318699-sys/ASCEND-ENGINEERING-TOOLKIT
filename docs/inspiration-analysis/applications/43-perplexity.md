# 43 — Perplexity

[A43 · سجل الفحص](../ACCESS_LEDGER.md#a43) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Additional** · لباحث يرجع من عبارة ملخّصة إلى مرجعها. [المدخل المسجّل](https://www.perplexity.ai/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 403 · `text/html` · رُفض الطلب.
- **الدليل النصي** · لم يكفِ ما استُخرج من المدخل. استُخدم دليل محرك الإجابات.

لم تجر محاولة عبور الرفض أو إرسال أي استعلام إلى الخدمة.

## DOCUMENTED · المبدأ وحدوده

[دليل محرك الإجابات والإحالات](https://www.perplexity.ai/help-center/en/articles/10354917-what-is-an-answer-engine-and-how-does-perplexity-work-as-one)

يصف الدليل تلخيص أدلة وربط الإجابة بمصادر يمكن الرجوع إليها. الوصول إلى الصفحة الأساسية منفصل عن هذا الدليل.

[دليل الحقوق أو حدود الاستعمال](https://www.perplexity.ai/en-GB/hub/legal/terms-of-service) · تصنيف السجل السابق «مصدر حقوق». لا يجيز الاستشهاد بمحرك البحث استنساخ الواجهة أو مقتطفات مصادره.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R07 اسأل](../SCREEN_BY_SCREEN_ANALYSIS.md#r07) · [R03 المكتبة](../SCREEN_BY_SCREEN_ANALYSIS.md#r03)

لكل عبارة عن خدمة في Windows دع الطالب يفتح الدليل الذي يخصها. إذا اختلف ملفّان، اعرض موضعي الاختلاف وامتنع عن ترجيح بلا سند.

- **الوسيلة** · فهرس مأذون في الخادم وMiniSearch للعناوين فقط. مهارة ascend-learning-engine للتحقق من التغطية. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · في سؤال من شقين يغطي الملف شقًا واحدًا. يظهر رقم الصفحة لذلك الشق، ولا تُلحق به إجابة مخمّنة عن الآخر.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

مطابقة كل استشهاد للادعاء أو زمن البحث. لم تُختبر وظيفة داخل المنتج أو تُقس مسافات الواجهة وألوانها تحت حمل كامل. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://www.perplexity.ai/
- Current evidence: https://www.perplexity.ai/help-center/en/articles/10354917-what-is-an-answer-engine-and-how-does-perplexity-work-as-one
- Current retrieval: official help/documentation fallback. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 403; final URL https://www.perplexity.ai/. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

Homepage current retrieval was one image (not inspected); earlier automated HTTP 403. Official help was retrievable and describes searching information, synthesizing responses and making sources available; it encourages independent source verification. No query was run.

**Audience:** Researchers and general information-seekers.

**UX principle and visual limits:** Make evidence visible alongside claims so users can independently inspect a source. Do not turn a citation into proof by appearance alone. Citation UI/visual styles and motion unverified.

## PROPOSED — original ASCEND adaptation

Ask / Library: original source-grounded tutor restricted to authorized StudyGuide/Exams/ExamsSolutions. Inline source/page references, compact evidence drawer and a clear unsupported/conflicting-source state. Explain one chunk then ask for recall. No paid external API or default public-web substitute.

**Candidate tools and skills:** MiniSearch/approved source index and `source-evidence-guard`, `ascend-learning-engine`, `ascend-design-system`; Vitest/Pytest and Playwright for evidence and access checks. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] Supported seeded claim resolves correct authorized file and exact page; conflicting or absent evidence yields explicit abstention.
- [ ] Citation links are keyboard reachable and accessible; no cross-tenant source is indexed or exposed.
- [ ] A question follow-up keeps source context without exposing answers before submission.

## UNVERIFIED and rights

No search or live answer test, paid API not used. Homepage sparse/previous 403 are retrieval constraints only. Motion/3D/visual/mobile/RTL/a11y and performance untested.

Registry https://www.perplexity.ai/en-GB/hub/legal/terms-of-service records limited service access/display rights, not wholesale UI/content reuse; independent source rights also apply.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.

</details>
