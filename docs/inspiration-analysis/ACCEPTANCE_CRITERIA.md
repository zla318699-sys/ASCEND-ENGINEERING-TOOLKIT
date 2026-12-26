# Acceptance criteria — proposed, not executed by this research

<a id="cases"></a>

## بوابات قرار قابلة للتكرار · PROPOSED

راجع [خطة P0 المصغّرة](P0_DELIVERY_GATES.md) لتسلسل الحالات، وإلزام G0 بالعزل قبل أي اختبار حالة. حالات التطبيق أدناه لم تُنفذ في متابعة مكتبة الإلهام.

هذه **حالات قبول مستقبلية** بمستخدمين ومواد اصطناعية في بيئة معزولة فقط. لفحوص الوثائق التي أُجريت راجع [تقرير التحقق](VERIFICATION.md). لا يوجد تشغيل لتطبيق ASCEND في هذه المهمة. تُحفظ مع كل نتيجة مستقبلية نسخة الكود والبيئة والمدخلات والنتيجة الفعلية وأصغر دليل غير حساس على النجاح أو الفشل.

| الرمز | العينة والفعل | النتيجة المطلوبة | ما يفشل الاختبار |
|---|---|---|---|
| T01 · [R20](SCREEN_BY_SCREEN_ANALYSIS.md#r20) | دخول تجريبي ثم تثبيت وإعادة فتح على هاتف فعلي ثم خروج في وضع الطيران | هوية التجربة واضحة وعزلها مستقل، والقشرة فقط تبقى متاحة وفق السياسة | ظهور اسم سابق أو ادعاء نجاح بهاتف محاكى فقط |
| T02 · [R03](SCREEN_BY_SCREEN_ANALYSIS.md#r03) و[R07](SCREEN_BY_SCREEN_ANALYSIS.md#r07) | ملفان بالاسم نفسه لإصدارين وصفحة ضعيفة واختبار سحب الإذن | تفتح الإحالة المقطع في النسخة المسموحة أو يشرح النظام تعذر التحقق | أي إحالة إلى اسم مطابق بلا هوية أو نص غير مسند |
| T03 · [R02](SCREEN_BY_SCREEN_ANALYSIS.md#r02) و[R15](SCREEN_BY_SCREEN_ANALYSIS.md#r15) | جواب اصطناعي مميز داخل المعيار. أعد فتح خطوة السؤال واستدعِ المساعدة | لا يظهر المفتاح في حمولة السؤال أو العنوان أو النص الميسر أو التلميح أو معاينة الملاحظة | غياب المفتاح بصريًا مع بقائه في البيانات |
| T04 · [R04](SCREEN_BY_SCREEN_ANALYSIS.md#r04) | اكتب محاولة ثم أعد إرسالها بنفس المعرّف من جهازين، وأضف إفادة ذهنية مختلفة | محاولة معتمدة واحدة للمعرّف الأول وموعد واحد، والثانية مصنّفة منفصلة | احتساب كشف الجواب وحده كصحة مثبتة |
| T05 · [R04](SCREEN_BY_SCREEN_ANALYSIS.md#r04) و[R12](SCREEN_BY_SCREEN_ANALYSIS.md#r12) | مرر ستة فواصل مستقلة ثم سلمًا مخصصًا وموعدًا قرب منتصف الليل | تاريخ محلي مفسر. أثر الفاصل وتأثير أي تعديل ظاهر كل على حدة | تجاهل التخصيص أو جدولة حدثين لنفس المحاولة |
| T06 · [R05](SCREEN_BY_SCREEN_ANALYSIS.md#r05) | ورقة 30 بندًا، الخط 200٪ ونافذة قصيرة ولوحة إدخال. أعد فتح البند 17 وسلّم عند انتهاء الوقت | لا تداخل ولا فقد ولا تسليمان. المعيار الموثوق وحده يسهم في النتيجة | كشف مبكر أو تكرار التسليم أو تصفير بند غير قابل للتصحيح |
| T07 · [R01](SCREEN_BY_SCREEN_ANALYSIS.md#r01) و[R06](SCREEN_BY_SCREEN_ANALYSIS.md#r06) | تأخر جلسة مع 250 دقيقة مطلوبة و210 متاحة وموعد غير قابل للنقل | يظهر عجز 40 دقيقة قبل أي اعتماد. الإلغاء يعيد ترتيب اليوم وموعد الامتحان | نقل صامت أو مهمة بحساب مزدوج |
| T08 · [R08](SCREEN_BY_SCREEN_ANALYSIS.md#r08) و[R16](SCREEN_BY_SCREEN_ANALYSIS.md#r16) | صفر محاولات وصفر صحيحة من اثنتين ونجاح بعد مساعدة | كل حالة لها وصف منفصل، ويمكن ربط العدد بأحداثه. لا تقدير رقمي لعينة فارغة | مؤشر نجاح قائم على وقت الصفحة |
| T09 · [R09](SCREEN_BY_SCREEN_ANALYSIS.md#r09) و[R19](SCREEN_BY_SCREEN_ANALYSIS.md#r19) | مؤسستان، مستخدم بدورين، رد متأخر ورابط تصدير بعد سحب العضوية | يصدّ الخادم كل طريق غير مأذون، ولا تظهر مسودة أو محادثة لطرف آخر | الاعتماد على إخفاء زر فقط |
| T10 · [R13](SCREEN_BY_SCREEN_ANALYSIS.md#r13) و[R14](SCREEN_BY_SCREEN_ANALYSIS.md#r14) | دورة في المتطلبات وعقدتان متشابهتا الاسم، اختبر الرسم والقائمة | نفس الهويات دون دوران غير منتهٍ، وشرح واضح للعائق | عنصر لا يصل إليه إلا مستخدم السحب |
| T11 · [R17](SCREEN_BY_SCREEN_ANALYSIS.md#r17) و[R18](SCREEN_BY_SCREEN_ANALYSIS.md#r18) | [عينة STP](LEARNING_SCENARIOS.md)، غيّر مدخلًا ثم أوقف وارجع وأعد دون WebGL | خطوتان متكافئتان في الرسم والجدول. استعادة المحطة عند فقد السياق | الرسم يعيد اختراع النتيجة أو يمنح درجة لمشهد عام |
| T12 · [R10](SCREEN_BY_SCREEN_ANALYSIS.md#r10) و[R11](SCREEN_BY_SCREEN_ANALYSIS.md#r11) | 108 تركيبات من اللون والأسلوب والوضع. خفض الحركة والتحكم كاملًا بالكيبورد | النتيجة مقروءة، التركيز ظاهر، والاختيار والتراجع ثابتان | ادعاء تغطية من 12 مجموعة ألوان فقط |
| T13 · [R21](SCREEN_BY_SCREEN_ANALYSIS.md#r21) و[R22](SCREEN_BY_SCREEN_ANALYSIS.md#r22) | استراحة انتهت بالخلفية ثم رابط مفقود ومورد خاص | استئناف واحد عندما يكون مأذونًا، ورسالة آمنة عند المنع، دون صوت مفروض | كشف اسم خاص أو العودة إلى حلقة خطأ |
| T14 · [R23](SCREEN_BY_SCREEN_ANALYSIS.md#r23) | تعارض تعديلين ثم محاولة خروج قبل إقرار الخادم | حفظ النسختين وتمييز المحلي عن المُرسل وتحذير واضح من غير المتزامن | الكتابة فوق نص المستخدم أو ظهور نصه بعد الخروج |

**صلة بالخطة.** تتبع T01 وT09 صلاحيات وتثبيت المنصة قبل التوسع التعليمي. تليها حراسة الأدلة والحالة والتقييم، ثم استنتاجات التقدم والمحاكاة. راجع [أولوية التجربة](IMPLEMENTATION_PRIORITIES.md) و[أداء المسار الأول](ACCESSIBILITY_AND_PERFORMANCE.md). لا تتطلب أمثلة التوثيق كتابة في قاعدة بيانات أو تفعيل خدمة.

## الصلة بخطة البناء

تُسند هذه المقارنة [حالات الاختبار](#cases) إلى أقرب بنود [خطة البناء](../MASTER_BUILD_PLAN.md). الربط اجتهاد تنظيمي. لا يعني وضع علامة إنجاز على مهمة أو تفويضًا بتعديل ملفات. البنود العامة 11.01 إلى 11.05 تسري بحسب نطاق كل تعديل. اختبار T14 يضيف حالة للملاحظات استنادًا إلى تصميم V4، ولا يفترض وجود بند مستقل لها في الخطة.

| حالة | أرقام الخطة | الجزء الذي يحتاج إثباتًا | طريقة الفحص المقترحة |
|---|---|---|---|
| T01 | 03.03، 03.04، 03.06، 03.07 | جلسة وهوية تجريبيتان وقشرة PWA | Playwright ثم هاتف فعلي وتجربة دون اتصال |
| T02 | 04.02، 04.04، 04.06 | هوية الملف وصفحته والتصريح الساري | Pytest لسحب الإذن ثم فتح الإحالة |
| T03 | 05.01، 05.04، 05.07 | استجابة السؤال والعودة وطلب المساعدة | اختبار عقد الخادم وفحص النص الميسّر والعنوان |
| T04 | 05.05، 07.01، 07.02 | معرّف محاولة فريد ومعيار متاح | Pytest للتكرار وVitest لحالة العرض |
| T05 | 07.03، 07.06 | وقت محلي وتخصيص الفاصل ومصدر القرار | ساعة مضبوطة ومقارنة المواعيد قبل التعديل وبعده |
| T06 | 06.03، 06.04، 06.06 | وقت نهاية معتمد ومحاولة متسقة وقرار تصحيح | خادم باختبار وقت اصطناعي ومتصفح وشاشة قصيرة |
| T07 | 08.01، 08.02، 08.03 | سعة متبقية وموعد ثابت وإقرار الطالب | Vitest لفرق السعة ثم رجوع من اقتراح لم يُعتمد |
| T08 | 06.05، 07.02، 07.04 | عينات الأخطاء ومصدر كل نتيجة | مقارنة المقام مع عدد المحاولات المؤهلة |
| T09 | 09.02، 09.03، 09.04، 09.06 | نطاق الفصل والدور والتصدير | اختبار حسابين اصطناعيين ثم منع وصول غير مأذون |
| T10 | 04.05، 05.06 | معرّف مفهوم، نوع الرابط واتجاهه | فحص دورة في الرسم وتكافؤ الترتيب النصي |
| T11 | 05.03، 05.04، 05.06 | يدخل السؤال قبل كشف نتيجة النموذج | تشغيل نفس التتابع خطوة خطوة في الجدول والرسم |
| T12 | 02.01، 02.06، 03.05، 11.04 | لوحة وأسلوب ووضع مستقلون | حالات مكوّن ثم فحص يدوي للعربية والسكون والبديل |
| T13 | 03.05، 08.04، 11.03 | المسار المأذون ووقت نهاية الفترة | إعادة فتح وحظر الاستدلال على محتوى محجوب |
| T14 | 05.07، 11.06 | نسخة المسودة وتأكيد الحفظ والاسترداد | تجربتا انقطاع مع اختيار النسخة قبل الخروج |

يحتفظ سجل الاختبار المقترح برقم الحالة ونسخة التطبيق والبيئة والمدخلات الاصطناعية والفعل والمطلوب والمشاهد وخلاصة نجاح أو فشل. عند الفشل سجل أقصر خطوات الاستعادة دون صور طالب أو رموز دخول.

---

<details>
<summary>الجولة الوثائقية الأولى وحالتها وقت التسجيل · 9c4e878</summary>


| Gate | Future measurable verification | Fail action |
|---|---|---|
| G01 source and approvals | exact baseline, current registry/license scope, approved task, no unlicensed assets/secrets/paid services; no Google Stitch | stop out-of-scope work |
| G02 data & isolation | dedicated disposable test DB rejects absent/configured app targets before connect/migration; two tenants x roles reject unauthorized API/cache | no DB integration / no release |
| G03 learning state | fixture Switching chapter: explain small chunk→stop→recall→submit→correct→link prior concept; answer hidden until attempt; source page matched | fail if unsupported claim or early reveal |
| G04 idempotence & review | same attempt ID replay produces exactly one attempt/event/review/XP; configurable due intervals 1/4/7/14/30/60 days; fake clock, no invented stats | repair before UI progress |
| G05 mobile / RTL | 320/390/392/768/1440; keyboard, 200% text, Arabic and embedded English, IME; no overflow/focus occlusion, 30-question timer readable | remediate only reproduced defects |
| G06 accessibility | axe no critical/serious violations in approved flows; normal text ≥4.5:1, keyboard and real screen reader if available; focus restored, labels, status | document physical device unavailable explicitly |
| G07 motion and simulation | deterministic synthetic STP lower priority then MAC tiebreak, ports/table/graph agree; reset/pause/step/replay; reduced motion and no-WebGL alternatives equivalent | no 3D-only or misleading effect |
| G08 performance | approved profile, initial JS ≤180KB gzip target, LCP ≤2.5s/INP ≤200ms/CLS≤0.1 targets; no idle offscreen GPU and playback optional; memory/disk gates | compare baseline and explain deviations, no hidden heavy build |
| G09 PWA / reliability | validate physical phone if available; demo login, install, offline capability accurately labeled, protected cache clears on logout; network error retry avoids duplicate attempt | not claim install equals offline |
| G10 app design | original design: ADE tokens / Figma layout; six palettes and nine styles, contrast, one primary action above fold; no copied reference scene, labels or art | refuse visual clone; maintain fallback |

For research-only delivery, required checks are 64 unique individual files, correct current classifications, valid JSON/relative links, preserved prior registry/refs including Astryx, documentation-only diff, no obvious secrets/media, private branch and Draft PR (not merged). No application acceptance test run here. Report each unmet gate honestly.

</details>
