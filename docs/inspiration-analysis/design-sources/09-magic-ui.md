# D09 — Magic UI

[D09 · سجل الفحص](../ACCESS_LEDGER.md#d09) · 2026-12-26 · [فهرس مصادر التصميم](../DESIGN_SOURCE_INDEX.md)

**Magic UI** · مكوّنات ويب مفتوحة وأخرى تجارية. [المدخل المسجّل](https://magicui.design/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · اقتصر فحص المدخل في قارئ الويب على العنوان. كفى الدليل العلني ومستند ترخيص المستودع. لم تُفتح قوالب مدفوعة أو تُثبّت أي وحدة.

## DOCUMENTED · المصدر وحقوق الأطراف الثالثة

[مرجع النطاق](https://magicui.design/docs)

[دليل الحقوق أو حدود الاستعمال](https://github.com/magicuidesign/magicui/blob/main/LICENSE.md) · تصنيف السجل السابق «نطاق محدد». رخصة MIT تخص النص البرمجي المشمول وتشترط إبقاء إشعارات الحقوق والإذن في النسخ ذات الصلة. لم يثبت انطباقها على قوالب Pro أو أمثلة الآخرين أو الصور. لا نستنتج ترخيصًا خاصًا للذكاء الاصطناعي على جميع مواد الموقع.

## PROPOSED · قرار تصميم مستقل

[R01 اليوم](../SCREEN_BY_SCREEN_ANALYSIS.md#r01) · [R08 مستواك](../SCREEN_BY_SCREEN_ANALYSIS.md#r08)

بيّن فرق عدد المراجعات بعد تصحيح موثوق بنص ثابت. لا تنشئ عدّادًا يصعد من الصفر عند كل فتح.

**اختبار قبول مستقبلي** · عند إتمام مراجعة واحدة ينقص الرقم مرة واحدة. إعادة الفتح أو تغيير السمة لا تعيد الإعلان الصوتي ولا تضيف حركة تلقائية.

## UNVERIFIED · حدود الوصول

لم تُفحص ملفات منشئين أو صور معرض أو محتوى خاص أو حساب مدفوع. لا ادعاء بسلامة كل ترخيص أو صلاحية المعالجة بالذكاء الاصطناعي. لا تُرفع أعمال الغير إلى أداة ولا يعاد توزيعها بناءً على هذا الوصف. [سياسة الفحص](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


- Review date: 2026-12-26
- Original registered source: https://magicui.design/
- Current evidence: OBSERVED — official public landing-page text. No visual or interaction observation claimed.
- Historical registry direct HTTP: 200. This value was not independently repeated as a raw HTTP request during this review.

## Public service scope and audience
Official homepage identifies a React/TypeScript/Tailwind/Motion open-source animation and effects library, separate Pro offering. No demo or component runtime tested.

## Free-access status
Open-source free components described publicly, separate paid Pro templates are out of scope.

## Rights and permitted use boundaries
[Repository LICENSE.md](https://github.com/magicuidesign/magicui/blob/main/LICENSE.md) establishes MIT for covered code. Preserve copyright and permission notices; unrelated Pro products, images, third-party assets and marketplace previews not automatically licensed. Verify exact component revision, deps and media before use; nothing imported now.

## PROPOSED — original ASCEND opportunity
Optional authored microfeedback after a persisted review or focus action using existing CSS/Motion rather than automatic install.

## Proposed acceptance criteria
Feedback triggered by actual event, hidden/instant where reduced motion is enabled, no perpetual animations/draws when idle, no layout shift; measure bundle delta and record license/version if a component is later justified.

## Evidence limitations
This record is limited to public product-description and legal-document evidence. No creator artwork, images, code, screenshots, videos, reference datasets, or marketplace previews were copied, analyzed as visual examples, or deposited in this repository. No authentication, credit-consuming request, download of assets, paid service, installation, or MCP tool invocation occurred. Live RTL, accessibility, mobile behavior, performance, motion and 3D were not tested. The recommendation and acceptance criteria concern a possible future ASCEND implementation; no implementation or test was performed. Review exact license, source revision, host access and scope before any future use.

</details>
