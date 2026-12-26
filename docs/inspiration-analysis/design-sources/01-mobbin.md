# D01 — Mobbin

[D01 · سجل الفحص](../ACCESS_LEDGER.md#d01) · 2026-12-26 · [فهرس مصادر التصميم](../DESIGN_SOURCE_INDEX.md)

**Mobbin** · مكتبة تنقل بين شاشات وتدفقات الهاتف والويب. [المدخل المسجّل](https://mobbin.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · لم يُرسل طلب GET مخصص مراعاةً لحدود الوصول الآلي. لا يعرض قارئ الويب رمز HTTP الخام.
- **الدليل النصي** · اقتصر فحص المدخل في قارئ الويب على العنوان. كفى وصف الخدمة ودليل التكامل وشروطها. رُصد عنوان الصفحة عبر قارئ الويب فقط. لا تحقق من عمق حساب مجاني أو تكلفة استعلام.

## DOCUMENTED · المصدر وحقوق الأطراف الثالثة

[مرجع النطاق](https://docs.mobbin.com/overview)

[دليل الحقوق أو حدود الاستعمال](https://mobbin.com/terms) · تصنيف السجل السابق «مصدر حقوق». تقيّد المادة 3 الوصول الآلي والأعمال المشتقة وتدريب النماذج وفهرستها واختبارها. تسمح بأوجه محددة لـMCP وAPI ضمن حدودها، ولا تجيز تحويل نتائجهما إلى مكتبة مستقلة أو خدمة منافسة. لم أستدعِ البحث في المعرض أو أجمع لقطاته.

## PROPOSED · قرار تصميم مستقل

[R01 اليوم](../SCREEN_BY_SCREEN_ANALYSIS.md#r01) · [R20 الدخول والتثبيت](../SCREEN_BY_SCREEN_ANALYSIS.md#r20)

قارن داخليًا زمن الوصول إلى أول درس عبر الدخول أو التجربة باستخدام مخطط خطوات نصي من إعداد الفريق.

**اختبار قبول مستقبلي** · في رحلة حساب تجريبي اصطناعي يُحدّد المسار والعودة وخطوة الفشل دون أي لقطة خارجية.

## UNVERIFIED · حدود الوصول

لم تُفحص ملفات منشئين أو صور معرض أو محتوى خاص أو حساب مدفوع. لا ادعاء بسلامة كل ترخيص أو صلاحية المعالجة بالذكاء الاصطناعي. لا تُرفع أعمال الغير إلى أداة ولا يعاد توزيعها بناءً على هذا الوصف. [سياسة الفحص](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


- Review date: 2026-12-26
- Original registered source: https://mobbin.com/
- Current evidence: OBSERVED — official public landing-page text. No visual or interaction observation claimed.
- Historical registry direct HTTP: 200. This value was not independently repeated as a raw HTTP request during this review.

## Public service scope and audience
Official public homepage describes a library of shipped mobile/web application screens, including onboarding and design search. Textual catalogue description only; no individual creator works analyzed.

## Free-access status
Free account advertised alongside Pro, Team, Enterprise; depth of accessible free results not tested. API/MCP uses plan-governed credits; no calls or credits consumed.

## Rights and permitted use boundaries
[Official terms](https://mobbin.com/terms), sections 3–4, restrict automated derivative work, machine-learning training/indexing/evaluation and commercial automation absent permission. Documented API/MCP permission is plan-limited and does not license standalone repositories or individual assets. Treat this record as service-level metadata only; do not ingest gallery content or copy screens.

## PROPOSED — original ASCEND opportunity
Design original sign-in, first-use and empty states with progressive, purposeful disclosure; author an independent Arabic flow with one action per step.

## Proposed acceptance criteria
At 390px complete a three-step Arabic synthetic demo sign-in by keyboard or touch, preserve focus, show invalid-input guidance, and confirm no protected screenshot or component was imported.

## Evidence limitations
This record is limited to public product-description and legal-document evidence. No creator artwork, images, code, screenshots, videos, reference datasets, or marketplace previews were copied, analyzed as visual examples, or deposited in this repository. No authentication, credit-consuming request, download of assets, paid service, installation, or MCP tool invocation occurred. Live RTL, accessibility, mobile behavior, performance, motion and 3D were not tested. The recommendation and acceptance criteria concern a possible future ASCEND implementation; no implementation or test was performed. Review exact license, source revision, host access and scope before any future use.

</details>
