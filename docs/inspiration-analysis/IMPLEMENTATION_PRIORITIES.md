# Implementation priorities — separate authorized tasks only

## خطة التنفيذ المصغّرة بعد مراجعة ChatGPT

التسلسل التفصيلي الآن [P0 delivery gates](P0_DELIVERY_GATES.md): G0 (الأساس وعزل DB قبل التشغيل) ثم P0-A إلى P0-F (PWA وموبايل، مصدر، دورة تعلم، مراجعة/idempotence، صلاحيات موسعة، امتحان). الجدول التالي خريطة الأولويات الأصلية، وليس مجموعة مهام متزامنة. لا يبدأ تعديل التطبيق من هذا التوثيق.

## ما الذي يستحق التحقق أولًا؟

**PROPOSED** · الأولوية تخص اختبار الفرضية أو سد فجوة مثبتة. لا يعني ورود خاصية هنا أنها غائبة. وثائق التطبيق تصف أجزاء فعلية، ولم تُشغّل نسخة التطبيق في هذه المراجعة. يحتفظ [مسار البناء](../MASTER_BUILD_PLAN.md) بترتيب المراحل والموافقات. لا يبدأ هنا تنفيذ أو نشر.

| الترتيب | النطاق | لماذا الآن | تجربة القرار |
|---|---|---|---|
| P0.1 | [الدخول وPWA](SCREEN_BY_SCREEN_ANALYSIS.md#r20) و[الإعدادات](SCREEN_BY_SCREEN_ANALYSIS.md#r12) و[الاستعادة](SCREEN_BY_SCREEN_ANALYSIS.md#r22) | لا قيمة لدرس لا يمكن العودة إليه بهوية صحيحة | تأكد من فحص الدخول التجريبي والتثبيت على هاتف حقيقي وانعزال مساحتين. إذا غاب دليل الهاتف، يظل الاختبار مفتوحًا |
| P0.2 | [المكتبة](SCREEN_BY_SCREEN_ANALYSIS.md#r03) و[دروس المادة](SCREEN_BY_SCREEN_ANALYSIS.md#r14) و[اسأل](SCREEN_BY_SCREEN_ANALYSIS.md#r07) | صحة المصدر تسبق أي ادعاء معرفي | اختبر نسختين من ملف وصفحة ناقصة الصلاحية وسؤالًا تغطيه جملة واحدة فقط. الاستشهاد الصحيح أو الامتناع نتيجة مقبولة |
| P0.3 | [اليوم](SCREEN_BY_SCREEN_ANALYSIS.md#r01) و[المذاكرة](SCREEN_BY_SCREEN_ANALYSIS.md#r02) و[الدرس](SCREEN_BY_SCREEN_ANALYSIS.md#r15) و[المراجعة](SCREEN_BY_SCREEN_ANALYSIS.md#r04) | الاختيار الأول وصدقية المحاولة يؤثران في كل عودة | نفّذ [السيناريو من جزء صغير إلى يوم المراجعة](LEARNING_SCENARIOS.md) مع انقطاع وتكرار وإجابة ذهنية ومساعدة جانبية |
| P0.4 | [الامتحان](SCREEN_BY_SCREEN_ANALYSIS.md#r05) و[الفصول](SCREEN_BY_SCREEN_ANALYSIS.md#r09) و[تفاصيل الفصل](SCREEN_BY_SCREEN_ANALYSIS.md#r19) | عدالة الوقت وعدم كشف البيانات أهم من تحسين لوحة النتائج | اختبر 30 بندًا مع تيسير شخصي وصلاحيتين متقاطعتين وتصدير تقرير بعد سحب الإذن |
| P1.1 | [الأخطاء](SCREEN_BY_SCREEN_ANALYSIS.md#r16) و[المستوى](SCREEN_BY_SCREEN_ANALYSIS.md#r08) و[الأسبوع](SCREEN_BY_SCREEN_ANALYSIS.md#r06) و[الملاحظات](SCREEN_BY_SCREEN_ANALYSIS.md#r23) | حوّل دليل التعثر إلى فعل له وقت ويحفظ كلام صاحبه | أعد خطأً بسؤال آخر ثم افحص وعد المزامنة وتغير موعد واحد ومقدار الفائض |
| P1.2 | [الخريطة](SCREEN_BY_SCREEN_ANALYSIS.md#r13) و[الاستوديو](SCREEN_BY_SCREEN_ANALYSIS.md#r17) و[المحاكاة](SCREEN_BY_SCREEN_ANALYSIS.md#r18) و[المظهر](SCREEN_BY_SCREEN_ANALYSIS.md#r10) | فائدة الرسم تأتي من تفسير علاقة محددة | قارن الجدول والرسم ونسخة غياب WebGL على العينة نفسها، ثم افحص كل نمط على نص عربي حقيقي الطول |
| P2 | [قصر الذاكرة](SCREEN_BY_SCREEN_ANALYSIS.md#r11) و[الراحة](SCREEN_BY_SCREEN_ANALYSIS.md#r21) | يمكن تقديم درس كامل دون تحريك بيئة أو تشغيل صوت | لا توسع قبل مقارنة أثر المكان بالقائمة، ودقة العودة، وكلفة التحميل والخمول |

### نقاط قرار قبل كتابة أي مكوّن جديد

- توثق [قرارات دورة التعلم](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/docs/adr/0007-the-cycle-is-a-state-machine.md) حراسة خطوات الخادم. الأولوية إثبات أن الحجب يغطي العنوان والمساعدة والتعليقات وجهازًا ثانيًا، دون استحداث محرّك موازٍ.
- تصف [وثيقة الاستوديو](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/docs/adr/0016-a-simulation-is-a-model-with-a-player.md) مشغّلًا موحدًا. اختبر أولًا نموذجًا له مدخلات ومخرجات معروفة، ثم أضف تمثيلًا آخر إذا حسّن الفهم.
- تبقى [الملاحظات](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/docs/adr/0014-notes-live-on-the-device-first.md) خاصة. أعطِ سلامة النسختين أثناء التعارض أولوية على أدوات التنسيق.
- لا يؤخذ اختيار أداة أو دفع رسوم أو رفع ملفات خاصة أو نشر تغيير من هذا السلم. قِس الفارق على النسخة المستهدفة أولًا.

---

<details>
<summary>الجولة الوثائقية الأولى وحالتها وقت التسجيل · 9c4e878</summary>


## P0 — integrity / usability before decoration
1. Current baseline: compare app 0.3.1 or newer source/reports; read existing tests, identify reproduced issues, not duplicate changelog fixes. Record exact baseline Git SHA and app target; no deployment assumption.
2. Test resource/tenant gates: synthetic identical attempts, exact source citation, no pre-reveal, authenticated RBAC, save/reload, null/empty data truth. Postgres fail-closed isolated test DB before any real SQL connection.
3. Keyboard/RTL mobile Study and Exam: one clear action + source, usable input, scroll safe sticky footer, 30 question 200% text. PWA install/login proof with synthetic account only.
4. Source-first Ask/Review/Lesson: independent domain-specific source guards, corrections, due schedule; no external paid API and no fabricated score.

## P1 — utility and genuine interactivity
Capacity planner, searchable Library, linked Concept Map/Mistake Notebook, teacher class assessment insight; first deterministic Switching STP and MAC forwarding experiment with controls/prediction/replay. Then CPU and other subject labs in simplest 2D first. Original Botanical layout, coherent tokens, actual event-backed plant, six palettes/nine style variants; accessibility/QA before visuals.

## P2 — optional enhancement only
Opt-in spatial Memory Palace and 3D soft-realism only where pedagogical value and budget measured; original simple scenes and equivalent 2D; optional calm Break. No default WebGL, no imported unlicensed assets; no model cloning, no paid Lottie templates/3D assets. Optional technical candidates only after explicit decision and isolated benchmark.

Workflow: plan → bounded change → red test → minimal implementation → green test → verify → document evidence → draft PR. Owner chooses implementation/release explicitly; do not deploy automatically. [Acceptance](ACCEPTANCE_CRITERIA.md) is the handoff.

</details>
