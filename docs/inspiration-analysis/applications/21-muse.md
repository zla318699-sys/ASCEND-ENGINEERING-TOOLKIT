# 21. Muse

[A21 · سجل الفحص](../ACCESS_LEDGER.md#a21) · 2026-12-26 · [فهرس التطبيقات](../APPLICATION_INDEX.md)

**Knowledge** · لمن يبني أفكاره تدريجيًا داخل لوحات متداخلة. [العنوان الأصلي](https://museapp.com/) · [allume.com/](https://allume.com/)

## OBSERVED · ما وصل إليه الفحص

- **طلب المدخل** · 301 → [allume.com](https://allume.com/) · تعذّر اكتمال الرد مرتين، عند مهلة 16 ثم 35 ثانية.
- **الدليل النصي** · قرأ قارئ الويب وصف Allume، ويؤيد الدليل انتقال الاسم من Muse. لم يكتمل الطلب المحلي.

**Playwright** · لم يكتمل القياس (`net::ERR_CONNECTION_TIMED_OUT`).

## DOCUMENTED · المبدأ وحدوده

[صفحة Allume ومدخل اللوحات المتداخلة بعد تغيير الاسم](https://allume.com/) · [مرجع مكمّل](https://allume.com/allume-faq/)

تصف الصفحة لوحة تحتوي لوحات أخرى مع صندوق وارد للأفكار. يوضح دليل المزود أن اسم Muse تغيّر.

[دليل الحقوق أو حدود الاستعمال](https://allume.com/terms) · تصنيف السجل السابق «مصدر حقوق». تغير الاسم موثق. لا تُفهم منه إحالة حقوق لوحات المستخدمين إلى مشروع آخر.

## PROPOSED · قرار قابل للاختبار في ASCEND

[R11 قصر الذاكرة](../SCREEN_BY_SCREEN_ANALYSIS.md#r11) · [R13 خريطة المفاهيم](../SCREEN_BY_SCREEN_ANALYSIS.md#r13)

في قصر الذاكرة مثّل الحاسب كمسار من الجهاز إلى القطعة إلى سؤالها. اعرض المسار نصيًا في كل مستوى كي لا يعتمد الرجوع على التكبير.

- **الوسيلة** · React Router لمسار قابل للعودة وSVG لنقاط الاختيار. مهارة ascend-design-system لمسار القراءة في RTL. [حالة الترشيح والبدائل والكلفة](../LIBRARY_AND_SKILLS_MAPPING.md).
- **اختبار قبول مستقبلي** · من المستوى الثالث، يرجع الضغط مرة إلى القطعة نفسها. يعمل المسار بالقائمة وحدها ويُرفض رابط لا يخص الطالب.
- يشمل الاختبار [العربية واللمس ولوحة المفاتيح والبديل الساكن](../ACCESSIBILITY_AND_PERFORMANCE.md). لا يُنقل أصل من المرجع.

## UNVERIFIED · ما بقي مفتوحًا

تنفيذ الإيماءات العميقة وحفظ الموضع في تطبيق حي. لم تُختبر وظيفة داخل المنتج أو تُقس مسافات الواجهة وألوانها تحت حمل كامل. لم تُفحص تجربة قارئ شاشة أو هاتف فعلي أو اكتمال RTL أو أداء التحميل. لم يُتحقق من الصوت أو مشهد 3D أو دورة الفراغ والتحميل والخطأ داخل المنتج. [كيف يُقرأ القياس](../METHODOLOGY_AND_EVIDENCE.md).

---

<details>
<summary>الجولة الأولى عند 9c4e878 · النتائج والحدود التالية تخص تلك الجولة فقط</summary>


**تحقق / verification:** 2026-12-26 · PUBLIC_LANDING_RETRIEVED · product capability DOCUMENTED, not runtime-tested.

## Evidence and provenance

Registry's historical direct HTTP GET: 200; final URL https://allume.com/. This is the earlier unauthenticated HTTP audit, not a new measurement. Today the official public content was retrieved using web-open/search (text and accessible descriptions; no rendered product screenshots inspected).

Fresh public sources:
- https://allume.com/
- https://allume.com/allume-faq/

No sign-in, purchase, provider contact, or protected-access bypass. No external application runtime was invoked. Public page retrieval does not prove availability of live features, pricing or licensing.

## Audience and product purpose — DOCUMENTED
People doing deep thinking and visual ideation on mobile/tablet/Mac.

Registry preserves name Muse; public page explicitly presents current name Allume, announces v4.0 Liquid Glass and AI/MCP, documents whiteboards nested inside boards and light/dark themes. No device application or MCP tested.

## UX interpretation — analysis, not a pixel audit
A nested canvas helps represent context at several scales, while maintaining orientation and an explicit return route.

The public text describes capability and information groups only. Exact product layout, colors, spacing, animation timing, responsive RTL accessibility, empty/loading/error states, performance and live interactions remain UNVERIFIED unless expressly noted. Official product claims about outcomes are not independently verified.

## ASCEND original direction — PROPOSED
Memory Palace / Concept Map: original 2D nested concept boards with breadcrumb, root/class/chapter hierarchy, and optional visual depth only if it clarifies relationships. Example: Switching room → STP chapter → election scenario → source-linked recall.

### Visual, interaction and accessibility proposal
Use quiet Botanical depth, limited gradients, accessible breadcrumb; preserve focus and selected concept on return. Reduced motion disables animated zoom; canonical accessible list/2D works without WebGL. Do not copy brand or proprietary Liquid Glass assets.

Keep ADE authoritative for design tokens, Botanical Luxury identity and RTL, Figma for layouts, short 110–240 ms local motions where appropriate, with prefers-reduced-motion, text contrast, keyboard focus and static fallbacks. The ASCEND design proposal is original and not a clone. Use source-grounded small chunks, attempt before solution, correction linked to prior concept, and spaced retrieval where applicable.

### Candidate tools and skills — not installation status
React Flow or CSS panels, Motion for optional bounded transitions, ascend-design-system and motion review; no external Allume MCP.

### Acceptance (future tests, not executed)
Navigate three nested levels with touch and keyboard; breadcrumb returns to prior board/focus and correct concept; 2D/list exposes same recall actions; reduced-motion and no-WebGL modes preserve all states.

## Rights and access limits

Carried forward from existing registry audit: **official_terms_or_rights_evidence_reviewed**. Allume retains rights; official FAQ identifies Muse rename.

Prior official rights evidence links:
- https://allume.com/terms
- https://allume.com/allume-faq/

Reference only. No permission to reproduce or redistribute interface screenshots, icons, illustrations, model geometry, source code or third-party assets is inferred. Specific asset rights and terms must be separately verified; no account connection or paid service required for this proposal.

No actual nested board UI, theme colors, transitions, MCP access, Apple device support, price or asset license validated beyond official documentation.

[Registry evidence](../../../registries/inspiration-library.json) · [Direct HTTP and rights audit](../../inspiration/DIRECT_HTTP_AND_RIGHTS_AUDIT_2026-12-26.md)

</details>
