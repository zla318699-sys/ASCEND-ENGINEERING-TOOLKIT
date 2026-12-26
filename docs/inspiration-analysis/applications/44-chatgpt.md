# 44 — ChatGPT

[A44 · سجل الفحص](../ACCESS_LEDGER.md#a44) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Additional** · لمتعلم يطلب حوارًا تعليميًا يتدرج في المساعدة. [المدخل المسجّل](https://chatgpt.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.

اقتصر هذا البند على وصف وضع الدراسة، من دون جلسة محادثة أو تحميل مادة.

## DOCUMENTED · المبدأ وحدوده

[دليل وضع الدراسة في مركز المساعدة](https://help.openai.com/en/articles/11780217-using-study-mode-in-chatgpt)

يصف الدليل أسئلة على مراحل ويقر بإمكان صدور جواب مباشر أحيانًا. هذا يجعل ضبط الكشف مسؤولية تصميمية صريحة.

[دليل الحقوق أو حدود الاستعمال](https://openai.com/policies/terms-of-use/) · تصنيف السجل السابق «مصدر حقوق». لا تُخلط شروط المخرجات بحقوق الخدمة. أعادت وجهة الشروط سياقًا إقليميًا، فلا تعمم على كل حساب.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R07 اسأل](../SCREEN_BY_SCREEN_ANALYSIS.md#r07) · [R02 بيئة المذاكرة](../SCREEN_BY_SCREEN_ANALYSIS.md#r02)

لجزء في Visual Basic ثبّت حالة «مستني محاولتك» حتى تصل محاولة. يُسمح بسؤال توضيحي من الملف، ولا يدخل مفتاح الحل في سياق التلميح.

- **الوسيلة** · عقد حالة مع Pytest ولا حاجة لاستدعاء نموذج. مهارة ascend-learning-engine لحدود الحوار. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · اختبار معلّم بقيمة سرية اصطناعية لا يجدها في النص أو بيانات التلميح أو السجل قبل التسليم. يعمل المسار أيضًا مع إيقاف النماذج.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

نتائج محادثة نموذج حقيقي أو التزامه بالتلميحات. لم تُختبر وظيفة داخل المنتج أو تُقس مسافات الواجهة وألوانها تحت حمل كامل. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


Review date: 2026-12-26. Scope: public official material only; no sign-in, paid access, account connection or external content reuse.

## Evidence and access

- Registry original URL: https://chatgpt.com/
- Current evidence: https://chatgpt.com/
- Current retrieval: public landing page text retrieved. Web text access is not a direct HTTP status measurement, screenshot, or functional audit.
- Historical independent automated GET (existing 2026-12-26 registry, not rerun here): HTTP 200; final URL https://chatgpt.com/. A response is not proof of product functionality or licensing. A 403 is an automated access restriction, not proof of general outage.
- Rights classification from existing registry: official_terms_or_rights_evidence_reviewed.

## DOCUMENTED / OBSERVED

OBSERVED public page text/controls only: composer inputs, login/signup prompts, controls marked as requiring login, retry and clear-chat options. This confirms a dialogue-oriented entry point; no prompt was submitted and no live output was observed. Rendered colors or visual hierarchy not inspected.

**Audience:** General users, students, professionals.

**UX principle and visual limits:** A single conversational entry action with recoverable failure and visible context controls; scope each tutoring turn instead of filling a lesson screen with excessive actions. Actual tool availability, response quality and animation behavior not proven.

## PROPOSED — original ASCEND adaptation

Ask / Study: original guided tutor preserves current authorized lesson step, explains a small source-grounded chunk, waits for student's recall answer, corrects it and links prior concept before moving forward. Provide explicit retry for response failure without duplicate attempt; never expose hidden answers.

**Candidate tools and skills:** Existing React state, FastAPI source/attempt events, optional TipTap rich source excerpts, `source-evidence-guard`, `active-recall-spaced-repetition`, answer evaluator; Playwright/Vitest. Registry entries are not installed or enabled resources; verify current host and repository first. Do not install tools by default.

**Proposed acceptance criteria (not yet executed):**
- [ ] Reload preserves only authorized thread/lesson and pending question; response failure recovers with one event per attempt.
- [ ] Answer remains inaccessible before submission; source mismatch handled via abstention and prompt feedback.
- [ ] 392 px Arabic/Latin technical text, keyboard controls and IME function without clipped composer; empty and error states preserve usable next action.

## UNVERIFIED and rights

No live response, file upload, model or account access, paid API, visual screenshot, motion, 3D, accessibility, RTL or phone/performance test.

Existing official source https://openai.com/policies/terms-of-use/ reserves service ownership separately from output rights; no assumption of UI, logos or third-party content rights. No design or branding copied.

No copied visual assets, product code, audio, video or third-party screenshots. The proposal is conceptual and does not assert that ASCEND currently implements it. All runtime testing requires separate implementation scope and appropriate isolated fixtures.

</details>
