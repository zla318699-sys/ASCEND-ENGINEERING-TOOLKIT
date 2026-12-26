# 23. Anki

[A23 · سجل الفحص](../ACCESS_LEDGER.md#a23) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Knowledge** · لمتعلم يقيّم ما استطاع تذكّره قبل رؤية الإجابة. [المدخل المسجّل](https://apps.ankiweb.net/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.
- **Craft Anything** · نافذة 1280×800، مستند 1265×4290 بحالة `complete`. 28 رابطًا و0 نموذجًا و8 وسم صورة. هذه أعداد بنيوية فقط.

**Playwright** · عينة من [المسار العام](https://apps.ankiweb.net/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (20، 148) بحجم 350×96، خط 40px، محاذاة `start`، لون `#000000` | 4 منها 3 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (147، 204) بحجم 986×56، خط 48px، محاذاة `start`، لون `#000000` | 10 منها 10 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en`. لون خلفية `body` المصرّح به `#ffffff`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[دليل الدراسة وتقييم الإجابة بعد محاولة تذكّرها](https://docs.ankiweb.net/manual/studying)

تفرق الوثيقة بين التفكير، كشف الجواب وتقدير صعوبة تذكّره. التقييم الذاتي إشارة تختلف عن التصحيح بمعيار.

[دليل الحقوق أو حدود الاستعمال](https://github.com/ankitects/anki/blob/main/LICENSE) · تصنيف السجل السابق «نطاق محدد». للمستودع مكونات بشروط مختلفة منها AGPL. لا مقترح بنقل الشفرة أو الرزم الدراسية أو الشعار.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R04 المراجعة المتباعدة](../SCREEN_BY_SCREEN_ANALYSIS.md#r04) · [R16 دفتر الأخطاء](../SCREEN_BY_SCREEN_ANALYSIS.md#r16)

اختار تحليل الشاشات المبدأ أيضًا في [R08 مستواك](../SCREEN_BY_SCREEN_ANALYSIS.md#r08).

بعد سؤال عن جدول MAC سجّل محاولة مكتوبة أو اختيار «مش فاكر». افصل الإفادة الذهنية عن صحة مثبتة وحدد سبب موعد العودة.

- **الوسيلة** · Vitest مع ساعة ثابتة وDexie لطابور غير متصل. مهارة ascend-learning-engine للفصل بين الثقة والدقة. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · إعادة الإرسال بنفس المعرّف تحدّث الموعد مرة واحدة. لا يزيد كشف الجواب وحده عدد الإجابات المصححة الصحيحة.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

مواعيد المحرك على مجموعة حقيقية أو مزامنة هاتف. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


- Registered URL: https://apps.ankiweb.net/
- Public source inspected: https://apps.ankiweb.net/
- Evidence class: DOCUMENTED (official landing-page content); full runtime UNVERIFIED
- Audience: Students and other people memorising difficult material.

## Evidence

Decks group cards; learners rate recall to schedule future reviews. Media and layout customisation are available; desktop and AnkiDroid are described as free, while iOS is a purchase. Public page describes a deck and review graphic; neither image nor card interaction was inspected.

## Original ASCEND application (PROPOSED)

Review, Mistake Notebook and Library: show a single source-linked Arabic recall prompt, then wait for an actual answer before evaluation and a configurable next due date (defaults 1/4/7/14/30/60 days where applicable). Keep source links and mistakes tied to the verified concept. Anki's scheduling method is not being replicated or claimed.

## Candidate tools and skills (not installation)

Dexie for local state, Vitest for scheduler/state tests and Playwright for keyboard flow; `ascend-learning-engine`, `ascend-design-system`, `test-driven-development` as guidance.

## Proposed acceptance criteria (not yet executed)

Using a seeded item, prove answer hidden before submission, source opens correct page, chosen rating produces exactly one durable schedule update, reload restores due cards, replay of same attempt does not double-count XP. Fake clock tests exact ASCEND-configured intervals; test mixed Arabic/English RTL and keyboard.

## Rights and cost

Scoped license: AGPL-3.0-or-later core with BSD-3-Clause contributions and other component-specific licenses; documentation and logo have distinct conditions. No reuse of its code, logo or decks proposed. [Official license](https://github.com/ankitects/anki/blob/main/LICENSE), read directly.

## Scope and limitations

- Reviewed: 2026-12-26. Existing registry `registries/inspiration-library.json` records a prior unauthenticated direct GET of the registered URL with HTTP 200 and no guarantee of full access. This review retrieved public official page text via a web reader; it did not repeat raw HTTP status checks.
- DOCUMENTED describes public official claims; PROPOSED describes original ASCEND concepts and future acceptance gates. No visual screenshot inspection, authenticated application runtime, performance, audio playback, 2D/3D motion, loading/error/empty state, RTL, screen reader or physical mobile-device test was performed. No purchases, account or payment setup.
- Preserve existing registry rights evidence; this report authorises no asset reuse. Verify current free plan, exact package/version and license before adoption. No installation, code copy, production change or deployment.

</details>
