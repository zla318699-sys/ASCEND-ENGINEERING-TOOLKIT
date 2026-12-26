# D03 — Refero

[D03 · سجل الفحص](../ACCESS_LEDGER.md#d03) · 2026-12-26 · [فهرس مصادر التصميم](../DESIGN_SOURCE_INDEX.md)

**Refero** · توثيق رحلة من شاشات متتابعة ولوحات بحث. [المدخل المسجّل](https://refero.design/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · HTTP 200 · `text/html`
- **الدليل النصي** · كفت شروط الخدمة لوصف النطاق المسموح. البحث الكامل وامتيازات MCP تختلف حسب الخطة، ولم يُفتح مشروع أو اشتراك.

## DOCUMENTED · المصدر وحقوق الأطراف الثالثة

[مرجع النطاق](https://doc.refero.design/legal/terms-of-use)

[دليل الحقوق أو حدود الاستعمال](https://doc.refero.design/legal/terms-of-use) · تصنيف السجل السابق «مصدر حقوق». تنص المادتان 10 و13 على بحث وتصميم اعتيادي واستفادة من الأفكار بحسب الخطة، بما في ذلك حالات داخلية تجارية محددة. يُحظر النسخ الآلي خارج وظائف التنزيل الموثقة وإعادة التوزيع كمكتبة وتدريب النماذج وضبطها وتقييمها وبناء مجموعات بيانات. تبقى الحقوق الأصلية لكل طرف. لا تُرفع ملفات الطالب إلى أدوات البحث.

## PROPOSED · قرار تصميم مستقل

[R02 بيئة المذاكرة](../SCREEN_BY_SCREEN_ANALYSIS.md#r02) · [R05 الامتحانات](../SCREEN_BY_SCREEN_ANALYSIS.md#r05)

استعمل سجل حالات نصيًا يحمل اسم حالة السؤال وماذا يعرفه الطالب وما يجوز عرضه بعد كل انتقال، من دون صور من المنصة.

**اختبار قبول مستقبلي** · كل خطوة في رحلة الاختبار لها إجراء وسبب فشل وطريق استعادة. أي حالة يظهر فيها الحل قبل التسليم مرفوضة.

## UNVERIFIED · حدود الوصول

لم تُفحص ملفات منشئين أو صور معرض أو محتوى خاص أو حساب مدفوع. لا ادعاء بسلامة كل ترخيص أو صلاحية المعالجة بالذكاء الاصطناعي. لا تُرفع أعمال الغير إلى أداة ولا يعاد توزيعها بناءً على هذا الوصف. [سياسة الفحص](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


- Review date: 2026-12-26
- Original registered source: https://refero.design/
- Current evidence: DOCUMENTED — official fallback; current landing content incomplete or unavailable. No visual or interaction observation claimed.
- Historical registry direct HTTP: 200. This value was not independently repeated as a raw HTTP request during this review.

## Public service scope and audience
Official homepage returned a title but zero readable lines; public [terms](https://doc.refero.design/legal/terms-of-use), sections 10 and 12–13, document a service for browsing, saving, comparing and researching screens/flows, boards and AI-assisted tools. No visual gallery inspected.

## Free-access status
Ordinary design research and documented API/MCP use are plan-dependent; free quota or complete browsing access not verified.

## Rights and permitted use boundaries
Official terms allow ordinary internal design research as plan permits, plus specified reference uses. They prohibit unauthorized extraction, redistribution, a standalone competing content library, and use for model training/fine-tuning/evaluation. Third-party screenshots, logos, code, images and fonts retain separate rights; no third-party content imported or exported.

## PROPOSED — original ASCEND opportunity
Author our own small lesson → stop → recall → feedback flow reference, documenting task intent rather than reproducing any screens.

## Proposed acceptance criteria
Repeat a synthetic lesson after reload at exactly the prior step; verify the answer is hidden until an attempt, feedback links to source, RTL keyboard navigation works, and no reference images are committed.

## Evidence limitations
This record is limited to public product-description and legal-document evidence. No creator artwork, images, code, screenshots, videos, reference datasets, or marketplace previews were copied, analyzed as visual examples, or deposited in this repository. No authentication, credit-consuming request, download of assets, paid service, installation, or MCP tool invocation occurred. Live RTL, accessibility, mobile behavior, performance, motion and 3D were not tested. The recommendation and acceptance criteria concern a possible future ASCEND implementation; no implementation or test was performed. Review exact license, source revision, host access and scope before any future use.

</details>
