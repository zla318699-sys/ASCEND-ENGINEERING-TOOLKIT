# Motion and 3D opportunities — PROPOSED

## ماذا نقيس قبل اختيار الحركة؟

**OBSERVED** · من أصل 45 مقارنة عامة رصدت العينات 15 صفحة بحركة جارية على هدف ضمن مجال الارتفاع عند العرض الضيق الأول. في 7 من هذه الصفحات كان العدد صفرًا بعد Tab وتغيير تفضيل الحركة. تغيّر الرقم في [Structured](applications/24-structured.md) من 2 إلى 4 وفي [Forest](applications/26-forest.md) من 18 إلى 0. لا يعني ذلك فشلًا أو امتثالًا. [سجل الأرقام والطريقة](ACCESS_LEDGER.md). لم نختبر تشغيل مشهد ثلاثي الأبعاد أو صوت. في [PhET](applications/09-phet.md) أمكن تغيير عرض متغير بلوحة المفاتيح والرجوع في نسختين. **DOCUMENTED** · يصف [Rive](applications/31-rive.md) الانتقال المشروط، و[Cisco Packet Tracer](applications/10-cisco-packet-tracer.md) فحص حدث، و[Complete Anatomy](applications/12-complete-anatomy.md) العرض المكاني. نأخذ سؤال التعلّم من هذه المراجع دون نقل مشهد.

### PROPOSED · ما يحتاجه الطالب في كل حالة

| موضع القرار | ماذا يتعلم؟ | أبسط تمثيل | متى يضاف العمق؟ | كيف يكشف الاختبار فشل الاقتراح؟ |
|---|---|---|---|---|
| [R01](SCREEN_BY_SCREEN_ANALYSIS.md#r01) و[R08](SCREEN_BY_SCREEN_ANALYSIS.md#r08) | الفرق بين المحاولة الصحيحة وفتح الصفحة | سطر فرق واحد بعد حفظ الحدث. علامة نباتية أصلية اختيارية | لا حاجة | عُد من الخلفية مرتين. تكرار النمو إخفاق |
| [R02](SCREEN_BY_SCREEN_ANALYSIS.md#r02) و[R15](SCREEN_BY_SCREEN_ANALYSIS.md#r15) | موضع التوقف والانتقال إلى التذكر | يختفي الشرح عند أمر الطالب ويصل التركيز إلى السؤال فورًا | لا حاجة | تأخير الحجب حتى نهاية التلاشي قد يكشف المفتاح |
| [R04](SCREEN_BY_SCREEN_ANALYSIS.md#r04) و[R16](SCREEN_BY_SCREEN_ANALYSIS.md#r16) | أي جزء يحتاج تصحيحًا | نص يعين السبب وصفحة المصدر بعد المحاولة | لا حاجة | قارئ الشاشة يعلن نتيجة واحدة ومصدرًا صحيحًا |
| [R13](SCREEN_BY_SCREEN_ANALYSIS.md#r13) | كيف يسبق مفهومٌ آخر | عقدة وجارتان وقائمة علاقات نصية | لا حاجة | إذا اختفى اتجاه العلاقة في وضع السكون فالرسم ناقص |
| [R18](SCREEN_BY_SCREEN_ANALYSIS.md#r18) · شبكات | ماذا يغيّر اختيار الجذر؟ | جدول بالمدخلات ثم تمييز فرق واحد في SVG بعد التوقع | لا يبرر ترتيب الكابلات تجسيم قرار منطقي | إرجاع خطوة يعيد المقارنة والمدخلات والسبب، مع بقاء المحاولة الأولى |
| [R17](SCREEN_BY_SCREEN_ANALYSIS.md#r17) · الحاسب | أين يقع الجزء وما الذي يحجبه؟ | مقطع مسمّى ولوحة أجزاء بأزرار | نموذج أصلي لقطعة معزولة عندما لا يفي المسقط بعلاقة الاتجاه | يفشل القرار إن تغيّرت تسمية الجزء أو نتيجة السؤال عند انقطاع WebGL |
| [R11](SCREEN_BY_SCREEN_ANALYSIS.md#r11) | ما ترتيب مواضع استدعاء ثلاثة مفاهيم؟ | قائمة ومسار اختياري على رسم ساكن | مشهد يُفتح باختيار صريح بعد مقارنة الفائدة بالقائمة | غياب طريق نصي أو زيادة التشتيت دون تحسن تذكّر سبب كافٍ لإيقاف التوسّع |
| [R21](SCREEN_BY_SCREEN_ANALYSIS.md#r21) | متى أعود وإلى أي جزء؟ | نص وقت وعودة فورية | لا حاجة لصوت أو حركة مستمرة | لا تعيد الراحة نفسها ولا تمنح إتقانًا |

### حالة قابلة للتحقق قبل تحميل مشغّل رسومي

1. سجّل رقم خطوة ومدخلًا واحدًا وتوقع الطالب. لا يحدّد زمن الرسم صحة الإجابة. في السؤال يبقى كل من النص والرسم والمساعدة خاليًا من المفتاح.
2. بعد المحاولة اعرض سبب الفرق مع المصدر. خطوات الشرح التفاعلية يقدّمها الطالب ويوقفها ويعيدها. انتقالات الواجهة القصيرة وحدها تتبع ADE ضمن 110–240ms حين تلزم. مع تقليل الحركة استبدل الانتقال بحالة نهائية مباشرة.
3. لا تحمّل Three.js أو Fiber أو Drei في البداية. عند الاختيار تحقق من القدرة، وأوقف الرسم عند السكون ومغادرة الشاشة. عند فقدان السياق احتفظ بالخطوة في قائمة وبنفس إجراءات الرجوع والشرح. لا تمنح نقطة بسبب تبديل العرض.
4. قارن بين قائمة ورسم ومشهد لعينة واحدة بترتيب متوازن. سجّل صحة الاسترجاع دون مساعدة والأخطاء وزمن الوصول للجزء وكلفة التحميل. تفاوت النتيجة بسبب اختلاف إتاحة التحكم يوقف اعتماد المشهد. لا توجد نتائج تجربة متعلمين في هذه المسودة.

[ضوابط الأداء والإتاحة](ACCESSIBILITY_AND_PERFORMANCE.md) · [مبررات الأدوات وبدائلها](LIBRARY_AND_SKILLS_MAPPING.md) · [عينات الدروس](LEARNING_SCENARIOS.md).

---

<details>
<summary>الجولة الوثائقية الأولى وحالتها وقت التسجيل · 9c4e878</summary>


No actual third-party motion/audio/3D behavior measured. Review [source records](APPLICATION_INDEX.md); principles from Rive, PhET, Labster, Spline, Rooms, visionOS only, no copying or asset import. No WebGL by default on low-memory device. CSS/SVG/Motion first, React Flow where topology semantics justify. Separate interface motion (110–240ms typical ADE tokens) from slow, controllable instructional playback.

| Event | Original 2D first | Optional 3D / condition | Semantics/test |
|---|---|---|---|
| Start/resume lesson | focus anchor + subtle state transition | none | exact prior step after reload, no scroll/focus jump |
| Correct/incorrect recall | small check or error text and icon, visible source | none | answer hidden until submit; event exactly once; feedback announced |
| Switching frame/STP | SVG arrows / React Flow edge highlight plus MAC table and port state | optional labelled network rack only if same state; no vendor models | root election and learning rules from authorized material; reset/pause/step/replay; keyboard text table equivalent |
| Processor | register/ALU step diagram, instruction lane | original component explode/isolate, lazy Three/R3F/Drei | canonical deterministic educational event, label selection and 2D equivalent |
| Computer Services | step-labelled schematic | own PC shape optional, never proprietary CAD | show only verified curriculum details; accessible inspection |
| Database | synthetic ERD and query trace | none | PGlite or mock only if justified, never live app DB |
| Visual Basic | code & predictable output/highlight | none | no arbitrary untrusted code; source-aligned examples |
| Windows & Reports | schematic file/flow or source-linked editor | none | no operating-system UI clone; text equivalent |
| Terrarium/progress | event-controlled original CSS/SVG still | optional one low-poly plant | no duplicate growth, no idle/offscreen animation or default automatic WebGL |
| Memory Palace | ordered concept list, nested breadcrumb | lazy original hotspot room after user chooses | common concept IDs; no 3D-only completion route, static fallback |

Avoid flashing, autoplay, involuntary parallax and idle loop. prefers-reduced-motion yields instantaneous/static state, but preserve equivalent educational controls. No unlicensed sound; no default audio. Use Lottie only asset-specific license plus measured bundle benefit; React Spring only if Motion cannot meet a validated physics requirement; no duplicate engines by default. Verify graphics disposed on route exit and no offscreen rendering. See [performance gates](ACCESSIBILITY_AND_PERFORMANCE.md).

</details>
