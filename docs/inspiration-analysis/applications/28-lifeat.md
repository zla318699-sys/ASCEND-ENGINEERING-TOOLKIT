# 28. LifeAt

[A28 · سجل الفحص](../ACCESS_LEDGER.md#a28) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Planning** · لطالب يريد فصل أدوات التركيز عن محتوى العمل. [المدخل المسجّل](https://lifeat.io/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · أمكن قراءة وصف عام من المدخل أو وجهته. لا حكم على إتاحة المنتج الكامل أو الخطة المجانية.
- **Craft Anything** · نافذة 390×844، مستند 390×9221 بحالة `complete`. 204 رابطًا و0 نموذجًا و48 وسم صورة. هذه أعداد بنيوية فقط.

**Playwright** · عينة من [المسار العام](https://lifeat.io/) دون حساب.

| النافذة | عرض المستند | أول عنوان مؤهّل ضمن العينة، بالبكسل | عناصر محتملة ضمن النطاق الرأسي | حركات جارية |
|---|---:|---|---|---:|
| 390×844 | 474px | `H2` عند (30، 115) بحجم 331×72، خط 28px، محاذاة `center`، لون `#333333` | 5 منها 3 روابط | 0 |
| 1280×800 مع تقليل الحركة | 1280px | `H2` عند (206، 210) بحجم 868×70، خط 64px، محاذاة `center`، لون `#333333` | 9 منها 6 روابط | 0 |

- الاتجاه المحسوب `ltr`، ولم يُرصد وسم لغة غير فارغ على الجذر. لون خلفية `body` المصرّح به `#f9f7f6`، ولا يُستنتج منه اللون خلف النص. زاد عرض المستند 84px على عرض النافذة. يستحق ذلك اختبار تجاوز أفقي بتحميل كامل قبل الحكم.
- انتقل أول Tab إلى `BUTTON`، داخل حدود النافذة، وطابق `:focus-visible`.
- لم تُلتقط حركة جارية على هدف ضمن المجال الرأسي في عينتي العرض الضيق. قد تظل هناك حركة بوسائل أخرى أو في وقت مختلف. لا يحدد العدّ غرض الحركة أو مسارها أو قيمتها التعليمية.

## DOCUMENTED · المبدأ وحدوده

[فصل إدارة المهام وخلفية المكان والصوت](https://lifeat.io/) · [مرجع مكمّل](https://lifeat.io/pricing)

يضع العرض المهام وأجواء التركيز في مساحة واحدة. يصف خيارات عرض وصوت ولا يثبت استحقاقها مجانًا.

[دليل الحقوق أو حدود الاستعمال](https://lifeat.io/terms) · تصنيف السجل السابق «غير محسوم». الاستثناء غير محسوم. ظهر عنوان لصفحة الشروط دون نص موضوعي في قارئ الويب. لم تُستعمل خلفية أو مادة صوتية.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R02 بيئة المذاكرة](../SCREEN_BY_SCREEN_ANALYSIS.md#r02) · [R21 الاستراحة](../SCREEN_BY_SCREEN_ANALYSIS.md#r21)

في كتابة تقرير افصل «هدوء» عن «حفظ الملاحظة». أخفِ الجوانب البصرية مع إبقاء عنوان المصدر ووضع الحفظ والمدة أمام الطالب.

- **الوسيلة** · CSS من ADE لتقليل العناصر من دون وسائط خارجية. مهارة ascend-design-system لثبات موضع الكتابة. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · التبديل بين الهدوء والوضع العادي يحفظ موضع المؤشر والنص. لا يبدأ طلب وسائط أو صوت ولا يتوقف الحفظ.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

الحركة والصوت وحقوق الخلفيات وشروط الخدمة الكاملة. التفاعل مع مدخل عام لا يثبت سلوك المنتج داخليًا. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


- Registered URL: https://lifeat.io/
- Public source inspected: https://lifeat.io/
- Evidence class: DOCUMENTED (official landing-page content); full runtime UNVERIFIED
- Audience: Students, remote workers and other knowledge workers using focus workspaces.

## Evidence

Site describes a collection of ambient virtual workspaces, moving wallpaper, focus audio, timer, notes, tasks and calendar. Embedded media and linked demo are not viewed or played; no audio or animation runtime claim.

## Original ASCEND application (PROPOSED)

Study Environment/Break: original static, calm workspace with user-controlled focus timer and task list, optional separately rights-cleared ambience only. Off by default; no externally hosted scene or audio required. Keep the next learning action visible.

## Candidate tools and skills (not installation)

CSS/Motion and local timer/Dexie, Vitest and Playwright; `educational-motion-review`, `ascend-motion-review`.

## Proposed acceptance criteria (not yet executed)

At 390px first action and timer visible; background/reload timer correct; mute state persists; reduced motion/low-resource setting uses static scene and no hidden animation/GPU loop. No audio autoplay or third-party asset request.

## Rights and cost

UNRESOLVED. Fresh [official terms](https://lifeat.io/terms) exposes only an iframe; [linked legal document](https://lifeat.crisp.help/en-us/article/terms-of-service-dw4g0o/?bust=1703184591811) could not be retrieved via public web tool. Prior audit already recorded unresolved rights; preserve owner-approved reference-only exception. No import, redistribution, wallpaper/video/sound or screenshots reuse. Free entitlements not verified.

## Scope and limitations

- Reviewed: 2026-12-26. Existing registry `registries/inspiration-library.json` records a prior unauthenticated direct GET of the registered URL with HTTP 200 and no guarantee of full access. This review retrieved public official page text via a web reader; it did not repeat raw HTTP status checks.
- DOCUMENTED describes public official claims; PROPOSED describes original ASCEND concepts and future acceptance gates. No visual screenshot inspection, authenticated application runtime, performance, audio playback, 2D/3D motion, loading/error/empty state, RTL, screen reader or physical mobile-device test was performed. No purchases, account or payment setup.
- Preserve existing registry rights evidence; this report authorises no asset reuse. Verify current free plan, exact package/version and license before adoption. No installation, code copy, production change or deployment.

</details>
