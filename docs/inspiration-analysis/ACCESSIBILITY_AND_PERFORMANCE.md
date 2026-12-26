# Accessibility and performance — proposed release gates

## فحص ثابت للألوان والميزانية · 2026-12-26

**OBSERVED** — قورنت عينتان منفصلتان. الأولى [قيم ADE المصدّرة إلى Figma](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/packages/ade/figma-variables.json) عند نسخة التطبيق `61eb620`، والثانية [لوحات عدّة الهندسة](../../design-tokens/palettes.json) كما تستعملها [المعاينة المستقلة](../../design-preview/index.html). لا يصح استبدال قيم ADE بقيم المعاينة. هذا حساب رقمي للمدخلات، وليس اختبارًا بصريًا لنسخة منشورة.

### ألوان ADE المصمتة

وفق [تعريف التباين](https://www.w3.org/TR/WCAG22/#dfn-contrast-ratio) حُوّلت كل قناة sRGB من 8 بت إلى المجال 0–1. إذا كانت القناة ≤0.04045 قسمت على 12.92، وإلا استُخدم الأس 2.4 بعد جمع 0.055 والقسمة على 1.055. تحسب الإضاءة بالأوزان 0.2126 و0.7152 و0.0722 ثم تقسم الإضاءة الأعلى زائد 0.05 على الأدنى زائد 0.05. التقريب للعرض فقط. استُبعد مفتاح `shape` غير اللوني.

| اللوحة | الوضع | text / surface | text-muted / surface | on-primary / primary | focus / bg | field-border / field | on-accent / accent |
|---|---|---:|---:|---:|---:|---:|---:|
| Snow White | light | 11.50 | 5.22 | 5.21 | 5.22 | 3.60 | 5.66 |
| Snow White | dark | 12.34 | 8.87 | 7.63 | 7.63 | 6.44 | 10.63 |
| Sage Whiskers | light | 12.38 | 5.54 | 8.73 | 8.27 | 3.69 | 5.72 |
| Sage Whiskers | dark | 13.09 | 9.46 | 7.59 | 7.59 | 6.75 | 8.19 |
| Cream Fur | light | 13.34 | 5.25 | 6.13 | 5.97 | 3.72 | 5.46 |
| Cream Fur | dark | 12.84 | 9.25 | 11.52 | 11.52 | 6.63 | 7.90 |
| Kitten Caramel | light | 11.77 | 5.75 | 5.51 | 5.09 | 3.89 | 6.57 |
| Kitten Caramel | dark | 12.90 | 9.31 | 9.09 | 9.09 | 6.71 | 11.20 |
| Coffee Brown | light | 14.16 | 5.80 | 6.36 | 5.73 | 4.05 | 7.53 |
| Coffee Brown | dark | 14.05 | 10.10 | 9.39 | 9.39 | 7.14 | 10.63 |
| Ocean Granite | light | 11.86 | 5.49 | 6.98 | 6.71 | 3.63 | 7.67 |
| Ocean Granite | dark | 13.01 | 9.36 | 10.63 | 10.63 | 6.75 | 7.33 |

من أصل 72 زوجًا محسوبًا، يحقق **72** الحدود المختارة لهذه الأزواج المصمتة. الحد المستهدف للمتن الرئيسي على الورق 7 وفق [توجيه المنتج](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/PRODUCT.md)، و4.5 للنص العادي و3 لحدود التحكم اللازمة والتمييز غير النصي عند انطباقهما. أقل قيمة للمتن 11.50 وأقل قيمة للحد المدروس 3.60. لا يُعد هذا شهادة WCAG ولا اختبار 108 تركيبات. لا تشمل العينة الشفافية والظلال وتراكب الصور والخطوط وحالات التفاعل. [معيار النص](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) · [التباين غير النصي](https://www.w3.org/TR/WCAG22/#non-text-contrast).

### المعاينة الأصلية داخل Toolkit

| اللوحة | متن على سطح | أبيض على اللون البارز | مسار الشريط على السطح | الجزء المملوء إلى الفارغ | نص ثانوي بعتامة 70٪ | وصف البطاقة بعتامة 80٪ |
|---|---:|---:|---:|---:|---:|---:|
| Snow White | 9.91 | 5.33 | 1.45 | 3.57 | 4.06 | 4.06 |
| Sage Whiskers | 8.72 | 9.08 | 2.16 | 4.04 | 3.72 | 6.53 |
| Cream Fur | 13.24 | 6.37 | 1.40 | 4.34 | 4.86 | 4.78 |
| Kitten Caramel | 8.77 | 5.41 | 1.78 | 2.90 | 3.62 | 4.14 |
| Coffee Brown | 14.06 | 6.65 | 1.87 | 3.39 | 4.95 | 4.94 |
| Ocean Granite | 8.87 | 7.17 | 1.54 | 4.51 | 3.77 | 5.29 |

- **OBSERVED** — تعرض المعاينة 9 من 12 ساعة و75٪، بينما يحدد `.line:after` عرضًا ثابتًا قدره 68٪. الفارق 7 نقاط مئوية. هذا الرصد يخص HTML التاريخي قبل الإصلاح اللاحق؛ لا تعميم على التطبيق.
- **تقدير حسابي** — آخر عمودين يمزجان لون النص مع خلفيته قناة بقناة إلى أقرب قيمة 8 بت قبل حساب التباين. أربع لوحات تحت 4.5 للنص الثانوي ولوحتان تحتها لوصف البطاقة بهذا الافتراض. في Kitten Caramel يبلغ التباين بين جانبي الشريط 2.90. هذا يستدعي فحصًا موجهًا عند الاعتماد على الفرق لفهم القيمة. وجود النسبة نصيًا يغيّر تقييم الحاجة الدلالية للشريط.
- **PROPOSED** — استخدم مصدر قيمة واحدًا للنسبة والنص والتمثيل الدلالي. للمتن المساند اختر رمزًا مقروءًا مسبقًا بدل خفض عتامة المجموعة. اختبر المقام الصفري كحالة «لسه مفيش هدف» منفصلة.

### إصلاح المعاينة بعد المراجعة

تم تصحيح مصدر التباين في نسخة المسودة فقط: native progress بقيم 9/12 والنص من القيم نفسها، مع إخفاء القياس عند غياب الهدف. فاحص [verify-preview.mjs](../../scripts/verify-preview.mjs) مرّ على الحالات العشر والسمات الست بعد فشله على الأصل. لا ندّعي تحقق الشكل بعد الإصلاح؛ نتائج 18 حالة في القسم التالي تخص النسخة القديمة ذات البصمة المذكورة.

### اختبار المعاينة المحلية دون اتصال (قبل الإصلاح)

**OBSERVED** · في 2026-12-26 الساعة 07:11:51 UTC، طابق ملف [المعاينة](../../design-preview/index.html) بصمة Git `162042dda239a9c6cb718edc1b2cc92b8e3c4bdc` على main قبل فتحه. حمّله Playwright محليًا في Chrome 159.0.8154.113 بلا اتصال، بلغة عربية وإعداد تقليل الحركة. حدّدنا كل زر سمة ثم ضغطنا Enter. هذه تجربة للمعاينة التوضيحية وحدها.

| النافذة | اتجاه الجذر | عرض الوثيقة في اللوحات الست | تم تعيين زر واحد مضغوط وبقي التركيز عليه | ارتفاع زر السمة | النسبة النصية | عرض المساحة المملوءة |
|---|---|---|---|---:|---:|---:|
| 320×844 | rtl | 320 | 6 من 6 | 43px | 75٪ | 68٪ |
| 390×844 | rtl | 390 | 6 من 6 | 43px | 75٪ | 68٪ |
| 1280×800 | rtl | 1280 | 6 من 6 | 43px | 75٪ | 68٪ |

- بلغ عدد طلبات الشبكة المرصودة وأخطاء الصفحة صفرًا. لم يظهر تجاوز أفقي على مستوى المستند في الحالات الـ18. لا يثبت ذلك عدم اقتطاع عنصر داخلي. احتفظ كل اختيار بحالة `aria-pressed` فريدة، وطابق الزر `:focus-visible`. لم يُختبر مسار Tab كاملًا أو نطق قارئ الشاشة.
- طابق العرض المحسوب لعنصر `::after` نسبة الشيفرة 68٪ في 18 من 18 حالة، فيما ظل النص 75٪. ظهر عنوانان من المستوى الأول، ولم نجد `progress` أو دور `progressbar`. يمكن أن يظل الشريط تزيينيًا إذا كان النص المرافق كاملًا. الأفضل أن ينتجا من قيمة واحدة.
- ارتفاع صندوق زر السمة 43px في هذه البيئة. يحتاج التحقق من مساحة اللمس الفعلية عند تطبيق هدف 44px الداخلي. لا يستنتج من هذا وحده إخفاق وفق WCAG.
- **حالة اختبار سلبية مقترحة** · في بيانات المثال غيّر البسط إلى 6 والمقام إلى 12 ثم إلى صفر. قارن النص والنسبة والبديل الساكن بالقيمة نفسها، واشترط عدم عرض نجاح افتراضي عند غياب الهدف.

### حدود الأداء وقرارات التحميل

يحدد [فاحص الميزانية](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/apps/web/scripts/budget.mjs) حدًا مقداره 180 KiB من JavaScript مضغوطًا بـgzip، مع القسمة على 1024، لمسارات الدخول واليوم والجلسة. يشمل السلاسل المستوردة مباشرة ويفحص أسماء أجزاء ثقيلة. توجد أيضًا أرقام Brotli للمنقول ولا ينبغي طرحها من سقف gzip.

| مسار من [تقرير قياس سابق](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/docs/reports/performance.md) | gzip المسجل في التقرير | الفارق التقريبي عن 180 | القرار المقترح |
|---|---:|---:|---|
| [الدخول](SCREEN_BY_SCREEN_ANALYSIS.md#r20) | 161 | 19 | لا حاجة لمحرّك حركة أو مكتبة رسوم في المسار الحرج |
| [اليوم](SCREEN_BY_SCREEN_ANALYSIS.md#r01) | 174 | 6 | الإجراء والنص أولًا، حمّل التحليلات عند فتحها |
| [الجلسة](SCREEN_BY_SCREEN_ANALYSIS.md#r02) | 178 | 2 | أجّل القارئ والمحرر والخريطة إلى الطلب |

**DOCUMENTED** — الأرقام تاريخية ومدوّرة. تشير [ملاحظات سابقة](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/docs/known-issues.md) إلى 175 لليوم، لذا نُسب 174 هنا إلى عمود gzip في التقرير، بلا ادعاء قياس حديث أو هامش مضمون. يذكر [قرار Astryx](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/docs/adr/0004-astryx-as-a-reference.md) كلفة سابقة قدرها 159.5 KB JS و51 KB CSS في تجربة خمسة مكوّنات. يبقى Astryx مرجعًا اختياريًا، ولا حاجة لتنزيله للتحقق من ثبات الدليل.

### بروتوكول قبول مقترح

1. **الأجهزة واللغة** — 320 و390 و392 و768 و1280 و1440 بكسل CSS، عربي RTL وإنجليزي LTR. اجمع تكبير النص 200٪ واختبار إعادة التدفق عند عرض 320 كفحصين مستقلين. اختبر IME وأطراف الشاشة في R02 وR05 وR15. الأسبقية للأدوات الأصلية، والأسماء اللاتينية والشفرة والأوقات معزولة الاتجاه. [إعادة التدفق](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html).
2. **التفاعل** — ترتيب Tab يماثل المهمة، والرجوع يعيد التركيز، ولا يغطّي الشريط العنصر النشط. استهدف 44 بكسل وفق مواصفة المنتج. افصل هذا عن [حد 24 بكسل CSS واستثناءاته في WCAG 2.2 AA](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html). لا يثبت axe-core سلامة القراءة. يلزم فحص قارئ شاشة حقيقي ونطق العربية المختلطة.
3. **السكون** — مع `prefers-reduced-motion: reduce` وغياب WebGL، قارن معرفات الخطوات والنتيجة والإحالة بنفس العينة. يجب أن تعمل لوحة المفاتيح دون سحب، وألا يظل الرسم يستهلك إطارات بعد الاستقرار أو مغادرة الصفحة.
4. **القياس لاحقًا** — افصل بدءًا باردًا ودافئًا، ثبّت الجهاز والنسخة والشبكة، سجّل حجم كل مسار، وحدد الهدف LCP ≤2.5 ثانية وINP ≤200 مللي ثانية وCLS ≤0.1 وفق تقرير المشروع. ميّز نتائج المختبر عن بيانات الزوار. لا تعدّ وصول الهاتف إلى القشرة اختبارًا لعمل الدرس بلا اتصال.
5. **المقارنة** — يسجل [تغيير 0.3.1](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/CHANGELOG.md) إصلاحات لشريط التركيز ومؤقت الاختبار وتذييل الدرس. تعامل معها كاختبارات عدم انتكاس. لا يوجد تشخيص لخلل حالي في الإنتاج.

**UNVERIFIED** — لم نشغّل تطبيق ASCEND أو نبنه أو نختبر هاتفًا فعليًا أو الحسابات. رقم RAM الوارد في الجولة السابقة سياق احترازي لتلك البيئة. شملت هذه الجولة فحوص وثائق وبيانات ومعاينة Toolkit الخفيفة ومراجع عامة وفق [سجل الأدلة](ACCESS_LEDGER.md).

---

<details>
<summary>الجولة الوثائقية الأولى وحالتها وقت التسجيل · 9c4e878</summary>


**Not measured in this review.** Current app 0.3.1 manifest and changelog read only; changelog documents sticky/focus, exam and lesson fixes. Revalidate fresh baseline before any patch. Reference product claims not benchmarks.

- Responsive 320, 390/392, 768 and 1440px, Arabic RTL-first with LTR English terms/code via semantic direction; no horizontal overflow at 200% text or IME; focus stays visible and logical; sticky bars respect safe area.
- WCAG AA 4.5:1 normal text, 3:1 large/icon controls where applicable; semantic headings, names and focus-visible; axe and keyboard manual checks, real Android TalkBack if available. Do not claim screen reader from automated audit alone. No color-only meaning; no gesture-only actions. Status/errors live region; autocomplete/dialog combobox keyboard and focus return.
- Reduced motion and pause/step/replay for educational animation; no automatic audio. Static equivalence and GPU unavailable fallback. No idle/offscreen draws; flush resources on route exit; lazy-load 3D and do not make it required.
- Initial JS target ≤180 KB gzip (verify current baseline rather than claiming met); target LCP ≤2.5s, INP ≤200ms, CLS ≤0.1 under agreed mobile/lab profile; document hardware, viewport, CPU/network and exact run. Real timings not collected here. Targets subject to baseline/owner approval.
- Limited Windows RAM: available ≥1.5 GiB before any build/test, disk capacity verified, no user apps closed, no heavy downloads. Use synthetic data/isolated test DB fail-closed before any DB connection or migration; no normal DB fallback.
- PWA: demo account isolation, login/install tested on real Android if possible; offline capability explicit (installable ≠ offline); cache only authorized content, logout clears protected local cache; distinguish app runtime tests from simulated browser.
- No paid tooling or vendor synchronous service required. Log dependencies/unavailable tools, exact license/size/version/fallback, approvals; no unverified tests. See [Gates](ACCEPTANCE_CRITERIA.md).

</details>
