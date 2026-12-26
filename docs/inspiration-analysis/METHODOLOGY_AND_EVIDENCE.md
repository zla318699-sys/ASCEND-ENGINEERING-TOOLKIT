# Methodology and evidence — 2026-12-26

## متابعة قابلة للتدقيق · 2026-12-26

الأساس هو [main عند a692402](https://github.com/zla318699-sys/ASCEND-ENGINEERING-TOOLKIT/tree/a6924023a790fdd8e05355363321404aeab6e492) ثم [نسخة المسودة السابقة](https://github.com/zla318699-sys/ASCEND-ENGINEERING-TOOLKIT/tree/9c4e87868c2d33f677430a81766b64b38b01111c). حُفظت صفوفها ووقائعها في مواضعها التاريخية، وأُضيفت قراءة مستقلة حتى لا تتضاعف المراجع أو طلبات الدمج. راجع [سجل الوصول](ACCESS_LEDGER.md) و[نتائج فحص الوثائق](VERIFICATION.md).

### من أين جاءت الأرقام؟

1. قُرئت تعليمات الجذر و[خطة البناء](../MASTER_BUILD_PLAN.md) و[جدول الإلهام](../inspiration/README.md) و[التدقيق السابق](../inspiration/DIRECT_HTTP_AND_RIGHTS_AUDIT_2026-12-26.md) و[السجل](../../registries/inspiration-library.json). العدد 54 في الحقل الرئيسي يخص التطبيقات. مصفوفة مصادر التصميم فيها عشرة عناصر أخرى. أعدنا تتبع الملفات الثمانين التي تضمّنتها المسودة والموارد الأصلية بما فيها gitlink. الفروع والطلبات قورنت بالمحتوى، وتبقى [مسودة الأدوات #3](https://github.com/zla318699-sys/ASCEND-ENGINEERING-TOOLKIT/pull/3) مرجعًا منفصلًا.
2. استُخدم GitHub للقراءة في [تعريف التطبيق](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/apps/web/package.json) وخطة المنتج وقرارات التعلم والتصميم والقفل وتقارير القياس. استُخدم موصل Figma عبر `create_session` و`get_metadata` على بنية الملف المأذون. قياس 23 زوج إطار وعناوينه لا يختبر الشاشات المبنية. لا تحرير ولا تصدير صور. [الروابط إلى كل إطار](SCREEN_BY_SCREEN_ANALYSIS.md) و[حالة الأدوات والرخص](LIBRARY_AND_SKILLS_MAPPING.md).
3. يقرأ عميل Python urllib طلب GET دون مصادقة حتى الترويسات مع فحص HTTPS والعناوين العامة وحد للتحويل. مهلة 16 ثانية ثم 35 للعناوين المنتهية بمهلة. يوجد 63 طلبًا لأصول مختلفة و3 متابعات. يختلف ذلك عن قارئ الويب الذي أعاد وصفًا عامًا أو نتيجة فهرسة رسمية أو وثيقة بديلة. لم نعتبر 200 نجاح منتج أو 403 عطلًا عامًا. عند رفض الزيارة نكتفي بالأدلة المتاحة ولا نعبر الحاجز.
4. دليل القراءة النصية يغطي 45 مدخل تطبيق بنص وصفي و9 بوثيقة بديلة و10 مصادر تصميم بمعلومات الخدمة وشروطها. تُسجّل حالات مثل Arc ضمن النصوص التاريخية. في الجولة السابقة كان التقسيم 53 و11 باستخدام معيار مختلف. لا تُجمع الجولتان.
5. معيار المتصفح مستقل. نحسب مرجعًا واحدًا عند توافر نص مستخرج يزيد على 40 محرفًا ومرشح تفاعل واحد على الأقل في كل من العرضين دون رفض. تمت تجربة 47 تطبيقًا في Playwright عبر 49 زيارة مداخل. تحققت الشروط في 45، منها Cisco وKhanmigo بعد اختيار الوجهة المتخصصة أو الحالية. استندت 9 تطبيقات و10 مصادر تصميم إلى الوثائق دون هذه المقارنة. تتساوى صدفةً أعداد مداخل التطبيقات ذات النص وذات القياس وتختلف أسماؤها. في الفئة الأولى وحدها مثلًا [Muse](applications/21-muse.md)، وفي الثانية وحدها [Duolingo](applications/11-duolingo.md).
6. مجموعات الأدلة متداخلة. داخل العينة المقاسة اختُبر فتح عنصر تفاصيل وإغلاقه في [Headspace](applications/01-headspace.md)، [Obsidian](applications/19-obsidian.md)، [Forest](applications/26-forest.md)، وتحكم واحد داخل محاكاة لدى [PhET](applications/09-phet.md) بلغتين. لا جلسة حساب ولا شراء ولا تقييم تعليمي كامل. لا نعد اختبار أداة التصميم أو المعاينة المحلية تطبيقًا إضافيًا.

### Craft Anything MCP

**OBSERVED** · بدأت القراءة بـ`core_investigation_show` و`core_session_show`. استجاب الإصدار 0.7.0 على Windows x86_64 في وضع clean-room دون مشروع أو هدف محدد. سجلت `core_brief_write` القيود و`core_plan_update` المراحل في ذاكرة الجلسة. كشف `list_toolsets` 17 مجموعة، كانت core مفعلة وحدها أولًا. الأرقام التالية من كتالوج الخادم ولا تثبت الإذن بالتشغيل.

`core` 38 · `native` 55 · `apple` 14 · `formats` 38 · `managed` 8 · `android` 14 · `java` 6 · `adb` 24 · `browser` 24 · `javascript` 11 · `runtime` 14 · `frida` 9 · `application` 17 · `database` 1 · `projects` 32 · `setup` 22 · `build` 7

- فُعّلت browser فقط بـ`enable_toolset`. بقي عدد الأدوات المرئية في واجهة المضيف 38 دون تحديث قائمة الاستدعاء. تحقّقنا من النقل المحلي stdio بالأمرين `initialize` و`tools/list`. أظهرت الجلسة المقيّدة بعد التفعيل 32 أداة بينها `web_site_open` و`web_site_close` و`web_page_screenshot_take` و`web_pixels_compare` و`web_walkthrough_check`. من أدوات المتصفح استُعمل الفتح والإغلاق فقط.
- أوقف `consent_required` المحاولة الأولى قبل الإذن. بعد موافقة صريحة على تصفح الصفحات العامة فقط، أضيف إذن التشغيل المؤقت `--allow-run` إلى الوضع المقيد مع `--allow-web` لتشغيل المتصفح. قصر الغلاف الاستدعاءات على قائمة محددة، مع `signed_in=false` ودون ربط متصفح شخصي. لا تفعيل دائم ولا جسر سحابي أو جلسة موقّعة أو تصوير أو إعادة بناء.
- أُغلقت الجلسات الأربع عشرة. أعاد Anki معرّفًا في التجربة الأولى. في الدفعة التالية استُخدمت `core_hypothesis_record` و`core_hypothesis_update` و`core_finding_record` لوقائع المستند المتاحة و`core_unknown_add` لحدود الاستنتاج و`core_handoff_write` لتسليم الجلسة. تخص المعرّفات الـ13 استجابات الفتح، ومنها صفحة رفض Calm. بقي Brilliant دون معرّف بسبب المهلة. لم تُنشأ ملفات مشروع Craft.

### طريقة قراءة DOM والحركة

استُخدم Playwright محلي متاح مسبقًا بإصدار `1.66.0-alpha-2026-12-10` مع Chrome 159 في سياقات جديدة منفصلة. هذا مستقل عن قفل التطبيق. فُحصت الموارد على الجهاز واستخدم متصفح واحد في الوقت نفسه. حُظرت التنزيلات وعمّال الخدمة والطلبات بخلاف GET وHEAD والصور والوسائط والخطوط الخارجية ومجموعة من نطاقات القياس. كُتم الصوت وعُطّل تسريع GPU. قد تؤثر هذه القيود وتوقيت الزيارة في كل الأبعاد والحركات.

- نافذة 390×844 وبيئة en-US. عينة بعد اكتمال تحليل DOM بنحو 1900ms، أو 6200ms للمحاولات التكميلية. تقاطُع نطاق رأسي مع النافذة وصندوق غير صفري وخصائص عرض ظاهرة لا يعني قابلية النقر أو غياب حجب بعنصر آخر. العنوان المبلّغ هو أول مرشح h1 أو h2 أو دور عنوان بنص يتجاوز محرفين بعد استبعاد صندوق أصغر من 8px في أي بعد أو خارج النطاق الأفقي. الإحداثيات من أعلى اليسار بوحدات CSS. استُبعدت قيم الألوان التي لم تتحول إلى ست خانات. لا ادعاء بمعرفة الخلفية المركبة أو التقاط البكسلات.
- بعد Tab بنحو 180ms فُحص عنصر التركيز وحدوده، ثم تقليل الحركة بنحو 440ms ثم إعادة التحجيم إلى 1280×800 بنحو 850ms. يُعدّ ما كان جاريًا من `document.getAnimations()` وله هدف ضمن المجال الرأسي. العينة الواسعة تحت تقليل الحركة. الوقت والتركيز والحجم متغيرات متداخلة، فلا استنتاج سببي. عند توافر عنصر تفاصيل مغلق خارج نموذج أو حوار اختُبر Enter مرتين دون إرسال.
- فحص محاكاة PhET مستقل عن المدخل. اقتصرت طلبات HTTPS على النطاق الرسمي للمحاكاة، مع حظر الوسائط الشبكية وتشغيل تقليل الحركة، ومقارنة حقول الاختيار وتغير النص دون حفظه. [إعادة الاختبار والنتائج](applications/09-phet.md) · [معاينة Toolkit دون اتصال](ACCESSIBILITY_AND_PERFORMANCE.md).

### معنى الوسوم

**OBSERVED** واقعة تخص العميل والوقت المحددين. **DOCUMENTED** وصف من مرجع أو ملف، مع بيان نطاقه. **PROPOSED** قرار أصلي أو اختبار مستقبلي. **UNVERIFIED** ما بقي بلا قياس كافٍ. لا يُشتق إذن من أي وسم. تاريخ الجولات واحد وترتيبها يُعرف من الالتزام، ومن موضع التفاصيل التاريخية القابلة للطي.

---

<details>
<summary>الجولة الوثائقية الأولى وحالتها وقت التسجيل · 9c4e878</summary>


1. Read main README, AGENTS, master build plan, existing inspiration guide, registry and raw HTTP/rights audit. Main base `a6924023a790fdd8e05355363321404aeab6e492`; 54 + 10 exactly (registry count 54 means apps only). PR #4 merged; #3 remains draft/unmerged. Main registry files repositories, skills, plugins, MCP read; technical registry exists on PR #3, not main. Current app manifest read only 0.3.1; no app source or deployment altered. GitHub push allowed, repo private. The owner requested the latest ChatGPT research prompt as the scope; no model identity claim.
2. Individual official public site retrieval and alternate official documents, no accounts, queries containing private material, purchases, third-party downloads, screenshots or media. Categorize actual content as landing / official-fallback; all 64 have current service-level documentary evidence. Exact pages and access limitations in records. Text/image labels are not pixel evidence. No visual runtime, no mobile interaction, no animation, no accessibility/3D/performance measurement. Usage restricted design galleries: only service/terms metadata, no AI extraction of underlying creators' works.
3. Historical direct GET evidence retained, not reissued: 60×200, Dribbble 202, Moodle/Perplexity/Behance 403. Fresh text retrieval differs (e.g. Moodle official landing now retrieved, Perplexity fallback docs, Dribbble text accessible); not a new raw HTTP measurement. JS shells for PhET/Cisco/Duolingo; alternate sources for Monument Valley, Rooms, Quizlet, Perplexity, Habitica; Refero/Land-book/Behance design-source fallback. Arc sunset is documented; use historical principle only; Muse → Allume, NotebookLM page labels Gemini Notebook, Wayground formerly Quizizz. Preserve original registry names/URLs.
4. Rights classifications retained: 51 official terms/evidence reviewed, 9 scoped licenses, 2 partial, 2 unresolved. Not licenses to copy gallery content, product UI, screenshots, audio, fonts, models, code or media. Even a free/OSS project does not give blanket rights to brand assets. RemNote, Focus To-Do partial; LifeAt, Recent unresolved; no contact or reuse. No AI-training rights inferred.

## Craft Anything MCP check (actual)
- Environment: authorized Windows computer; existing CLI code signature Valid (Learning Machines Inc); existing Codex MCP registration points at installed CLI. No configuration edited, no installer, no bridge. Native tool not exposed in this Dot session; direct local standard JSON-RPC via existing signed CLI in restricted clean-room mode.
- `initialize` => server craft-anything 0.7.0, MCP protocol 2024-11-05. `tools/list` listed Essentials (restricted visible inventory). `core_session_show` => clean_room=true, project=null, active_target=null, targets=[], evidence_records=0. `list_toolsets` => Essentials enabled; Native, Apple, Formats, .NET, Android, Java, Connected phone, Websites, Electron/JS, Runtime, Frida, Comparing/Rebuilding, Databases, Projects, Setup, Building disabled.
- Second isolated session with restricted clean-room + allow web: `enable_toolset(browser)` returned visible_tools=32; `tools/list` included web_site_open etc. Other groups not enabled; no deep, capture, rebuild, asset generation or device changes. `web_site_open` attempted on public PhET About signed out, headless, 390×844 => isError=true, code consent_required. No browser page opened via this MCP, and no attempt to bypass its consent, no persistent config changed. The read-only connection is verified; public-source research used the ordinary web reader instead. **No claim of Craft-derived app observations or cloud integration.**

## Evidence labels
- OBSERVED: actual public textual labels/page contents retrieved, never imply visual render or interactive behavior.
- DOCUMENTED: official descriptions and documentation; not independent test.
- PROPOSED: original ASCEND adaptation / acceptance, unimplemented here.
- UNVERIFIED: product behind account, private/premium, visuals, accessibility, live motion, audio/3D, speed, free entitlements, actual rights not explicitly proven. Distinguish historical data.

All changes are documentation and additive links/metadata only to an independent Draft PR; no app modification, no merge/deploy.

</details>
