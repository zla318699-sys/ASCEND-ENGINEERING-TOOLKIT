# Cross-reference opportunity matrix

## مفاضلات يمكن قياسها

**PROPOSED** · يتقدم الدليل التعليمي وسهولة الوصول على الزخرفة. العمود الأخير يحدد ما يوقف المقترح. لم تُجمع بيانات طلاب ولم تتأكد فاعلية أي تغيير.

| قرار | ما تؤيده المصادر وحدود النقل | مقياس بعينة اصطناعية | قرار التوقف |
|---|---|---|---|
| استئناف واحد أم قوائم متنافسة؟ | [Things 3](applications/04-things-3.md) و[Todoist](applications/54-todoist.md) لتنظيم اليوم. لا يُستعار شكل أي قائمة | عدد الإجراءات المطلوبة للعودة من [R01](SCREEN_BY_SCREEN_ANALYSIS.md#r01) إلى آخر خطوة مصرح بها | أوقف التغيير إذا ضاعت المسودة أو زادت خطوات العودة |
| ما الذي يُحسب نجاحًا؟ | [Anki](applications/23-anki.md) للتقدير الذاتي و[Gizmo](applications/16-gizmo.md) لاختلاف الصيغ. لا يُستعار جدول منهما | مقدار الفرق بين المحاولات الفريدة والمصححة والمعانة في [R04](SCREEN_BY_SCREEN_ANALYSIS.md#r04) | أي انتقال من كشف الجواب إلى إتقان مثبت دون دليل |
| هل يستحق المساعد مساحة مستقلة؟ | [NotebookLM](applications/13-notebooklm.md) و[Khanmigo](applications/18-khanmigo.md) و[ChatGPT](applications/44-chatgpt.md) للإحالة والتوجيه | في مجموعة تغطي مصدرًا صحيحًا وآخر غائبًا وآخر محظورًا، عدّ الإحالات الصحيحة والامتناع الصحيح منفصلين | جواب غير مسند أو تسريب من [R07](SCREEN_BY_SCREEN_ANALYSIS.md#r07) قبل المحاولة |
| كيف نبرهن تحسن الخطأ؟ | [RemNote](applications/15-remnote.md) و[Duolingo](applications/11-duolingo.md) لربط بطاقة بموطن ضعف | إجابة مستقلة على سؤال مختلف لنفس المفهوم في [R16](SCREEN_BY_SCREEN_ANALYSIS.md#r16). اعرض حجم العينة | تكرار السؤال المحفوظ وحده يُغلق الخطأ |
| أين يفيد العمق؟ | [Complete Anatomy](applications/12-complete-anatomy.md) للموضع و[PhET](applications/09-phet.md) للمتغير و[Rive](applications/31-rive.md) للحالة | قارن عدد الأخطاء وزمن تحديد القطعة في قائمة ورسم ومجسّم، من دون خلط زمن التنزيل بزمن الفهم | لا تحسن موثوق، أو فقدان مدخل، أو عدم تكافؤ النص والنتيجة |
| ماذا يرى المدرس؟ | [Moodle](applications/42-moodle.md) و[Wayground](applications/41-wayground.md) للفصل بين نطاق الدور وشكل النشاط | عينة مؤسستين ودورين. مخرجات التقرير المسموح بها فقط في [R19](SCREEN_BY_SCREEN_ANALYSIS.md#r19) | ظهور النص الخاص أو كشف عضو عبر ترشيح مجموعة صغيرة |
| ماذا نفعل بمصادر التصميم؟ | [Mobbin](design-sources/01-mobbin.md) و[Refero](design-sources/03-refero.md) للمقارنة المنهجية، [Land-book](design-sources/05-land-book.md) و[21st.dev](design-sources/10-21st-dev.md) لحدود الجمع الآلي، [Magic UI](design-sources/09-magic-ui.md) لشروط الشفرة | رابط صاحب الحق وفئة الإذن لكل عنصر مقترح، ومقارنة نسختين من ASCEND دون إدخال محتوى خارجي | لا حق صريح للمادة أو للاستخدام المقصود. تبقى الفكرة العامة فقط |

### تغطية أوسع

[خريطة القرارات](SCREEN_BY_SCREEN_ANALYSIS.md) تربط مبادئ مستقلة بإطارات الهاتف والكمبيوتر. [دليل المواد السبع](LEARNING_SCENARIOS.md) يوضح كيف تتحول الفكرة إلى سؤال وتصحيح وموعد عودة. تبقى المقارنة العامة الأولى أدناه للرجوع إليها.

---

<details>
<summary>الجولة الوثائقية الأولى وحالتها وقت التسجيل · 9c4e878</summary>


Each idea is PROPOSED and mapped to acceptance in [screen matrix](SCREEN_BY_SCREEN_ANALYSIS.md). Prioritize educational benefit and existing stack before aesthetic novelty.

| Opportunity | Evidence references | ASCEND original adaptation | Cost / risk | Priority |
|---|---|---|---|---|
| Source first tutor | [NotebookLM](applications/13-notebooklm.md); [Khanmigo](applications/18-khanmigo.md); [Readwise Reader](applications/37-readwise-reader.md); [Perplexity](applications/43-perplexity.md); [ChatGPT](applications/44-chatgpt.md) | exact source IDs/pages and one guided question at a time; abstain | low dependency, high correctness | P0 |
| Recall engine | [Brilliant](applications/07-brilliant.md); [Duolingo](applications/11-duolingo.md); [RemNote](applications/15-remnote.md); [Gizmo](applications/16-gizmo.md); [Anki](applications/23-anki.md) | explicit state machine, no reveal before submit, only recorded mastery | data migration/duplicate events | P0 |
| Verified progress | [Apple Fitness+](applications/03-apple-fitness-plus.md); [Finch](applications/06-finch.md); [Forest](applications/26-forest.md); [Habitica](applications/52-habitica.md) | separate effort/mastery; transparent event ledger and original plant | no punitive streaks; no fake scores | P0 correctness / P1 visual |
| Realistic planner | [Things 3](applications/04-things-3.md); [Structured](applications/24-structured.md); [Sunsama](applications/25-sunsama.md); [Motion (planner)](applications/27-motion-planner.md); [Todoist](applications/54-todoist.md) | capacity-limited reschedule preview with timezone | no LLM needed | P1 |
| Original notes and map | [Obsidian](applications/19-obsidian.md); [Heptabase](applications/20-heptabase.md); [Milanote](applications/22-milanote.md); [Craft](applications/36-craft.md); [Goodnotes](applications/38-goodnotes.md) | concept/source IDs link to annotations, accessible list | private docs, role isolation | P1 |
| Interactive educational labs | [Labster](applications/08-labster.md); [PhET](applications/09-phet.md); [Cisco Packet Tracer](applications/10-cisco-packet-tracer.md); [Complete Anatomy](applications/12-complete-anatomy.md); [Mimo](applications/49-mimo.md) | deterministic 2D state, prediction/controls, optional labelled 3D | correctness before art; no vendor assets | P1/P2 |
| Safe teaching/assessment | [Knowt](applications/17-knowt.md); [Quizlet](applications/39-quizlet.md); [Kahoot](applications/40-kahoot.md); [Wayground](applications/41-wayground.md); [Moodle](applications/42-moodle.md) | cohort RBAC/rubric, accommodations and privacy | high authorization risk | P0 |
| Quiet navigation and recovery | [Headspace](applications/01-headspace.md); [Linear](applications/05-linear.md); [Arc](applications/47-arc.md); [Raycast](applications/48-raycast.md); [Figma](applications/50-figma.md) | predictable workspace, focus restoration, responsive layouts | low; avoid heavy effect | P0 |
| Optional calm space | [Endel](applications/02-endel.md); [LifeAt](applications/28-lifeat.md); [Calm](applications/45-calm.md); [Stoic](applications/46-stoic.md); [Focus To-Do](applications/53-focus-to-do.md) | silent optional rest; private reflection, stable timing | rights/privacy; silence default | P2 |
| Bounded spatial mode | [Muse](applications/21-muse.md); [visionOS](applications/29-visionos.md); [Spline](applications/30-spline.md); [Rive](applications/31-rive.md); [Monument Valley](applications/32-monument-valley.md); [Townscaper](applications/33-townscaper.md); [Rooms](applications/34-rooms.md) | own original scene only if semantic equivalent; no clone | GPU and access risk | P2 |

Design-source roles are documented in [source index](DESIGN_SOURCE_INDEX.md); no individual marketplace content used. Aim for no dependency beyond current manifest unless a measured gap justifies it.

</details>
