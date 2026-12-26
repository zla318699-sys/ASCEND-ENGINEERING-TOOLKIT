# 39 — Quizlet

[A39 · سجل الفحص](../ACCESS_LEDGER.md#a39) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Additional** · لطالب يختار هيئة اختبار تدريبي ويقرأ نتيجته. [المدخل المسجّل](https://quizlet.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 403 · `text/html` · رُفض الطلب.
- **الدليل النصي** · تعذر قراءة المدخل. استُخدم دليل الاختبار الرسمي.

توقف الفحص المباشر عند الرفض.

## DOCUMENTED · المبدأ وحدوده

[دليل التدريب في وضع الاختبار](https://help.quizlet.com/hc/en-us/articles/360030642972-Studying-with-Test)

يفصل الدليل اختيار عدد البنود وأنماطها عن إرسال الاختبار ومراجعة النتيجة. لا يثبت فتحه إتاحة كل الأوضاع للحساب المجاني.

[دليل الحقوق أو حدود الاستعمال](https://quizlet.com/tos) · تصنيف السجل السابق «مصدر حقوق». رفض المدخل طلب عميل الفحص. دليل وضع الاختبار لا يجيز نقل مجموعات أو محتوى مدفوع.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R05 الامتحانات](../SCREEN_BY_SCREEN_ANALYSIS.md#r05) · [R04 المراجعة المتباعدة](../SCREEN_BY_SCREEN_ANALYSIS.md#r04)

استعمل بنكًا مصرحًا به في قواعد البيانات بوضعين واضحين، تدريب يسمح بالتصحيح بعد البند واختبار يؤجله لنهاية الورقة.

- **الوسيلة** · عقد FastAPI لتوقيت التصحيح وVitest لقفل النمط. مهارة ascend-learning-engine لحجب مفاتيح الامتحان. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · إعادة تحميل البند الرابع تبقيه في وضع الامتحان. يحجب ظهور الحل في الاستجابة وصفحة المراجعة حتى التسليم المعتمد.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

الحد المجاني الحالي وبدء جلسة على الحساب. لم تُختبر وظيفة داخل المنتج أو تُقس مسافات الواجهة وألوانها تحت حمل كامل. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://quizlet.com/
- Current evidence: https://help.quizlet.com/hc/en-us/articles/360030841732-Studying-on-Quizlet
- Current retrieval: official help/documentation fallback. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 200; final URL https://quizlet.com/. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

The homepage failed in the web retrieval despite historical HTTP 200. Official help was accessible and documents flashcards, progressively challenging Learn questions, Test, several practice activities and material-derived practice tests. Many features have subscription limits; no live set was opened.

**Audience:** School/college learners, teachers preparing practice materials.

**UX principle and visual limits:** Give each mode a distinct purpose (retrieval, guided practice, timed exam). Prioritize understanding and spaced review rather than only speed or streaks; actual visual transitions and question UI were not observed.

## PROPOSED — original ASCEND adaptation

Review / Exam Arena / Mistake Notebook: build original prompt sets only from authorized subject PDFs. Recall starts with a question and no answer; wrong attempts queue a targeted retry after feedback with configurable 1/4/7/14/30/60-day intervals and a written or multiple-choice format. Separate graded exams from forgiving review mode.

**Candidate tools and skills:** `ascend-learning-engine`, `active-recall-spaced-repetition`, `source-evidence-guard`, answer evaluator; Vitest and isolated Pytest for deterministic scheduling/grading; no Quizlet API or copied deck. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] One incorrect response records source/concept/mistake and schedules a targeted retry; replay does not grant extra XP or review.
- [ ] Answer and rubric are undisclosed until submission; submitted grade matches approved source evidence.
- [ ] Exam timer and progress survive reload; review mode is not forced timed; duplicate attempts do not distort mastery.

## UNVERIFIED and rights

Homepage retrieval failure is tool-specific, not proof service offline. No logged-in live activity or visual/motion/3D/mobile/RTL/a11y tests. No subscription or content copying.

Prior https://quizlet.com/tos restricts premium redistribution and access; no copying third-party decks, questions or graphics. Existing rights audit only.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.

</details>
