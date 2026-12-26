# D08 — Aceternity UI

[D08 · سجل الفحص](../ACCESS_LEDGER.md#d08) · 2026-12-26 · [فهرس مصادر التصميم](../DESIGN_SOURCE_INDEX.md)

**Aceternity UI** · عروض مكوّنات وتفاعلات للويب. [المدخل المسجّل](https://ui.aceternity.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · اقتصر فحص المدخل في قارئ الويب على العنوان. كفى وصف المنتج وصفحتا الشروط والترخيص. لم يُنزّل عنصر أو يُفترض أن عرضًا مجانيًا يشمل ملفات Pro.

## DOCUMENTED · المصدر وحقوق الأطراف الثالثة

[مرجع النطاق](https://ui.aceternity.com/licence)

[دليل الحقوق أو حدود الاستعمال](https://ui.aceternity.com/terms) · تصنيف السجل السابق «مصدر حقوق». تحجز الشروط العامة حقوق المواد ما لم يرد استثناء. ترخيص Pro يتناول العنصر المرخّص وحدود استخدامه في منتج، ويقيّد إعادة طرحه كقالب أو عنصر مستقل. الإشارة إلى أدوات الوكلاء لا تمنح حق تدريب أو نسخ العرض أو مواده المضمّنة.

## PROPOSED · قرار تصميم مستقل

[R10 استوديو الشكل](../SCREEN_BY_SCREEN_ANALYSIS.md#r10) · [R21 الاستراحة](../SCREEN_BY_SCREEN_ANALYSIS.md#r21)

ارسم حدّ تركيز محليًا برموز ADE حول تحكم المؤقت. تجنب مؤثرًا دائريًا دائمًا أو أي مكوّن مستورد.

**اختبار قبول مستقبلي** · يبقى الحد واضحًا في كل وضع ويختفي الانتقال في تقليل الحركة. لا إضافة لحزمة أو ملف وسائط خارجي.

## UNVERIFIED · حدود الوصول

لم تُفحص ملفات منشئين أو صور معرض أو محتوى خاص أو حساب مدفوع. لا ادعاء بسلامة كل ترخيص أو صلاحية المعالجة بالذكاء الاصطناعي. لا تُرفع أعمال الغير إلى أداة ولا يعاد توزيعها بناءً على هذا الوصف. [سياسة الفحص](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


- Review date: 2026-12-26
- Original registered source: https://ui.aceternity.com/
- Current evidence: OBSERVED — official public landing-page text. No visual or interaction observation claimed.
- Historical registry direct HTTP: 200. This value was not independently repeated as a raw HTTP request during this review.

## Public service scope and audience
Official homepage advertises React, Tailwind and Motion component catalogue: glass, card interaction, bento and perspective effect categories. No component demos or code executed.

## Free-access status
Free components and paid templates/blocks advertised. No paid purchase, installation or MCP invocation.

## Rights and permitted use boundaries
[General terms](https://ui.aceternity.com/terms) restrict IP reuse unless specifically licensed. [Aceternity Pro license](https://ui.aceternity.com/licence) permits licensed end-product use, not redistributing source items as stock/components/marketplace assets, and third-party assets have separate conditions. Free item exact file/license must be checked rather than assuming Pro terms apply.

## PROPOSED — original ASCEND opportunity
Create a restrained original CSS glass/card surface with persistent clear focus; use existing Motion/CSS, avoid heavy template or decorative pointer-only effects.

## Proposed acceptance criteria
RTL 390px layouts, keyboard focus equal to hover, 110–240ms typical feedback, static reduced-motion state, no unapproved dependency or noticeable performance regression; exact file/license review before any optional import.

## Evidence limitations
This record is limited to public product-description and legal-document evidence. No creator artwork, images, code, screenshots, videos, reference datasets, or marketplace previews were copied, analyzed as visual examples, or deposited in this repository. No authentication, credit-consuming request, download of assets, paid service, installation, or MCP tool invocation occurred. Live RTL, accessibility, mobile behavior, performance, motion and 3D were not tested. The recommendation and acceptance criteria concern a possible future ASCEND implementation; no implementation or test was performed. Review exact license, source revision, host access and scope before any future use.

</details>
