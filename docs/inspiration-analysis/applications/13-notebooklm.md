# 13. NotebookLM

[A13 · سجل الفحص](../ACCESS_LEDGER.md#a13) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**AI** · لباحث أو طالب يراجع إجابة على ضوء مصادر مختارة. [العنوان الأصلي](https://notebooklm.google.com/) · [notebook.google.com/](https://notebook.google.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · 301 → [notebook.google.com](https://notebook.google.com/) · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة العرض العام بعد انتقال العنوان. استُخدمت مساعدة المنتج لتوثيق الإحالات.
- **Craft Anything** · نافذة 390×844، مستند 390×844 بحالة `complete`. 6 رابطًا و0 نموذجًا و3 وسم صورة. هذه أعداد بنيوية فقط.

**Playwright** · عينة من [المسار العام](https://notebook.google.com/trynow) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 390px | `H1` عند (76، 266) بحجم 239×117، خط 48px، محاذاة `center`، لون `#000000` | 5 منها 5 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H1` عند (128، 200) بحجم 398×160، خط 80px، محاذاة `start`، لون `#000000` | 5 منها 5 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولغة الجذر `en-US`. لون خلفية `body` المصرّح به `#ffffff`، ولا يُستنتج منه اللون خلف النص. تساوى عرض المستند مع عرض النافذة الضيقة وقت القياس.
- انتقل أول Tab إلى `A`، داخل حدود النافذة، وطابق `:focus-visible`.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[دليل المحادثة وفتح الإحالة في موضعها، تحت اسم Gemini Notebook](https://support.google.com/gemininotebook/answer/16179559?hl=en) · [مرجع مكمّل](https://support.google.com/gemininotebook/answer/16164461?hl=en)

تتيح الإحالة العودة إلى المقطع الذي يدعم الرد. اختيار المصدر وزيارة الموضع فعلان منفصلان.

[دليل الحقوق أو حدود الاستعمال](https://support.google.com/gemininotebook/answer/17004255?hl=en) · تصنيف السجل السابق «مصدر حقوق». يختلف الإطار حسب نوع الحساب ومصدر المادة. الإحالة إلى ملف لا تعني جواز مشاركته.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R03 المكتبة](../SCREEN_BY_SCREEN_ANALYSIS.md#r03) · [R07 اسأل](../SCREEN_BY_SCREEN_ANALYSIS.md#r07)

اختار تحليل الشاشات المبدأ أيضًا في [R13 خريطة المفاهيم](../SCREEN_BY_SCREEN_ANALYSIS.md#r13).

في سؤال عن سجل المعالج، ضع رقم الصفحة قرب العبارة المدعومة. يعيد إغلاق القارئ الطالب إلى نفس السطر والسؤال. عند ضعف القراءة اذكر ذلك صراحة.

- **الوسيلة** · PDF.js عند فتح المصدر وMiniSearch لفهرس العناوين المأذون فقط. مهارة ascend-learning-engine للتحقق من سند الجواب. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · ضع ملفين يحملان الاسم نفسه وصلاحيتين مختلفتين. افتح معرّف الملف والصفحة الصحيحين، ثم اسحب الإذن وتأكد من إزالة المقتطف.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

دقة الاستشهاد بملفات خاصة أو توليد ملخصات صوتية. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


**تحقق / verification:** 2026-12-26 · PUBLIC_LANDING_RETRIEVED · product capability DOCUMENTED, not runtime-tested.

## Evidence and provenance

Registry's historical direct HTTP GET: 200; final URL https://notebook.google.com/. This is the earlier unauthenticated HTTP audit, not a new measurement. Today the official public content was retrieved using web-open/search (text and accessible descriptions; no rendered product screenshots inspected).

Fresh public sources:
- https://notebook.google.com/
- https://support.google.com/gemininotebook/answer/16179559?trk=public_post_comment-text
- https://support.google.com/gemininotebook/answer/16164461?co=GENIE.Platform%3DDesktop&hl=en

No sign-in, purchase, provider contact, or protected-access bypass. No external application runtime was invoked. Public page retrieval does not prove availability of live features, pricing or licensing.

## Audience and product purpose — DOCUMENTED
Students and researchers seeking source-grounded assistance.

The current official landing presents the product as Gemini Notebook; it describes source-grounded help plus mind maps, decks and audio/video summaries. Official chat help documents citations to the supplied source which can open the relevant passage. Sign-in entry visible; no private notebook opened.

## UX interpretation — analysis, not a pixel audit
Evidence is part of the answer, not an afterthought. Separate source selection from the assistant response and let learners open a specific cited passage.

The public text describes capability and information groups only. Exact product layout, colors, spacing, animation timing, responsive RTL accessibility, empty/loading/error states, performance and live interactions remain UNVERIFIED unless expressly noted. Official product claims about outcomes are not independently verified.

## ASCEND original direction — PROPOSED
Ask / Library: build a source selector with authorized StudyGuide, Exams and ExamsSolutions, plus verifiable answer citations (file ID, page, passage). For a Switching question, identify the source page supporting a MAC table rule; say the material does not support an answer instead of fabricating.

### Visual, interaction and accessibility proposal
Desktop split panel; mobile one content column with an accessible source sheet and source count. Cite via focusable chips/text and maintain scroll position when returning. Use original Botanical tokens and no copied brand, media or external source uploads.

Keep ADE authoritative for design tokens, Botanical Luxury identity and RTL, Figma for layouts, short 110–240 ms local motions where appropriate, with prefers-reduced-motion, text contrast, keyboard focus and static fallbacks. The ASCEND design proposal is original and not a clone. Use source-grounded small chunks, attempt before solution, correction linked to prior concept, and spaced retrieval where applicable.

### Candidate tools and skills — not installation status
MiniSearch when justified, current PDF viewing/API and existing TipTap where relevant, Vitest; source evidence guard, ascend-learning-engine; no dependency on a proprietary hosted notebook.

### Acceptance (future tests, not executed)
Seed two PDFs with known passages. Each grounded response links to the exact valid file/page, highlights the relevant passage or says precise page unavailable; out-of-corpus question abstains; other tenant source fetch fails. Verify focus return on 390px RTL.

## Rights and access limits

Carried forward from existing registry audit: **official_terms_or_rights_evidence_reviewed**. Google's Gemini Notebook help identifies applicable terms by account and says copyrighted material must not be shared without required rights. Product-generated output ownership and third-party source rights must be assessed separately; this is not a UI asset license.

Prior official rights evidence links:
- https://policies.google.com/terms
- https://support.google.com/gemininotebook/answer/17004255?hl=en

Reference only. No permission to reproduce or redistribute interface screenshots, icons, illustrations, model geometry, source code or third-party assets is inferred. Specific asset rights and terms must be separately verified; no account connection or paid service required for this proposal.

Neither citations nor generative accuracy tested in the live product. No private source, generated media, account, or free limits inspected.

[Registry evidence](../../../registries/inspiration-library.json) · [Direct HTTP and rights audit](../../inspiration/DIRECT_HTTP_AND_RIGHTS_AUDIT_2026-12-26.md)

</details>
