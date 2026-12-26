# Libraries, skills, plugins and MCP mapping — PROPOSED

## قراءة ملفات القفل والترخيص · 2026-12-26

**OBSERVED** — [تعريف الويب](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/apps/web/package.json) و[قفله](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/apps/web/package-lock.json)، و[تعريف معرض المكوّنات](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/apps/storybook/package.json) و[قفله المنفصل](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/apps/storybook/package-lock.json) تخص نفس التزام التطبيق `61eb620`. توجد 8 تبعيات مباشرة للويب و3 للتطوير وواحدة في Storybook من قائمة المرشحين. لا يوجد إثبات لتثبيتها على جهاز تشغيل التطبيق في هذه الجولة. الثلاثة الأخرى خارج التعريفين.

تشير خانة «السجل» إلى تطابق **المستودع** في [قائمة main](../../registries/repositories.json)، أو ظهوره في [مقترح الأدوات](https://github.com/zla318699-sys/ASCEND-ENGINEERING-TOOLKIT/blob/aad82d6e7d0f553b290674bf1e6f5c6d9bbf2c49/registries/technical-tools.json) فقط. [طلب 3](https://github.com/zla318699-sys/ASCEND-ENGINEERING-TOOLKIT/pull/3) مسودة منفصلة. أُعيدت قراءة ملفات الترخيص الـ15 من المصدر عند الالتزام الذي يفتحه كل رابط، وطابقت بصمات الملفات الـ15 ما في المقترح. وثيقة المشروع الأساسية لا تثبت رخصة كل إضافة أو أصل أو تبعية عابرة. رابط الترخيص مثبت لمراجعة الفرع الصاعد، وليس ضمانًا أن الالتزام نفسه إصدار npm في القفل.

| الحزمة | السجل | النطاق | المصرّح به | القفل | رخصة المصدر | بداية بصمة الملف |
|---|---|---|---|---|---|---|
| `motion` | main | ويب | ^15.0.3 | 15.0.3 | [MIT](https://github.com/motiondivision/motion/blob/95c12c662dafdc03a923567d930a132b33e585f4/LICENSE.md) | `81110442c722` |
| `three` | main | ويب | ^0.188.0 | 0.188.0 | [MIT](https://github.com/mrdoob/three.js/blob/0fe7e6bb91025073059da5e532e569a2e0f377a0/LICENSE) | `8ada2a5f9829` |
| `@react-three/fiber` | main | ويب | ^9.8.2 | 9.8.2 | [MIT](https://github.com/pmndrs/react-three-fiber/blob/d23a8b4b6415ba8df3516a37d379c076c5343e28/LICENSE) | `493cfb3c8335` |
| `@react-three/drei` | main | ويب | ^10.7.9 | 10.7.9 | [MIT](https://github.com/pmndrs/drei/blob/cde4f6aedb2a8a2cc22ea6b6b5209ce4dca3d823/LICENSE) | `55e1bd7f9a4b` |
| `@react-spring/web` | main | مؤجل | — | — | [MIT](https://github.com/pmndrs/react-spring/blob/40c3ce882117b05f8f597e00026ba385d218bc04/LICENSE) | `a926771a85a0` |
| `lottie-web` | #3 | مؤجل | — | — | [MIT](https://github.com/airbnb/lottie-web/blob/bede03d25d232826e0c9dca1733d542d8a7754fb/LICENSE.md) | `9c1cd7cb8435` |
| `@xyflow/react` | main | ويب | ^13.1.0 | 13.1.0 | [MIT](https://github.com/xyflow/xyflow/blob/69efc8ec49fd8521326898377a568ece0870da7b/LICENSE) | `072ff46d7c23` |
| `echarts` | #3 | مؤجل | — | — | [Apache-2.0](https://github.com/apache/echarts/blob/51b1f214ab522b2737f2833b43a55b42fa219dc2/LICENSE) | `c633765305b6` |
| `@tiptap/react` | #3 | ويب | ^3.35.3 | 3.35.3 | [MIT](https://github.com/ueberdosis/tiptap/blob/f0b50fe113903669a9d2a633ae38f59260f2c4fe/LICENSE.md) | `4b28a553b563` |
| `minisearch` | #3 | ويب | ^7.3.0 | 7.3.0 | [MIT](https://github.com/lucaong/minisearch/blob/a8bcf33828a1aa35de8f0334c7396a756f5737ce/LICENSE.txt) | `30922d0947fb` |
| `dexie` | #3 | ويب | ^4.4.7 | 4.4.7 | [Apache-2.0](https://github.com/dexie/Dexie.js/blob/c293506814563ee55b5b2f5075370f271c7af87e/LICENSE) | `e06d2081865a` |
| `@playwright/test` | main | تطوير | ^1.63.0 | 1.63.0 | [Apache-2.0](https://github.com/microsoft/playwright/blob/e37c0154b5ba3016ff215a628dd05238c6c993e7/LICENSE) | `df112373eb2e` |
| `vitest` | main | تطوير | ^5.1.2 | 5.1.2 | [MIT](https://github.com/vitest-dev/vitest/blob/6dcac14e55bd7143081a03f0d3fedf1c67d515e3/LICENSE) | `0e5771dddf4e` |
| `@axe-core/playwright` | main | تطوير | ^4.14.1 | 4.14.1 | [MPL-2.0](https://github.com/dequelabs/axe-core/blob/a2d21d2becd4d3c6fe391b5b54f48b71119e744d/LICENSE) | `be2cc4dfb609` |
| `@storybook/react-vite` | #3 | Storybook | 11.1.0 | 11.1.0 | [MIT](https://github.com/storybookjs/storybook/blob/6d462d75cebc8b5cd281d6315a50a397437de03e/LICENSE) | `c471193f579c` |

**PROPOSED** — البدائل التالية تحافظ على React 19 وTypeScript وVite وTailwind v4 وFastAPI وSQLAlchemy وAlembic وPostgreSQL 17. لا تغيير تبعيات، ولا تجربة مدفوعة. لا تساوي تقديرات الأثر قياسًا. راجع [ميزانية الدخول واليوم والدرس](ACCESSIBILITY_AND_PERFORMANCE.md).

| المرشح | التوافق وحدود الاستنتاج | المهمة والبديل وما يُقاس |
|---|---|---|
| Motion | يدعم React وDOM 19 وفق القفل. لا يُحمل محرك آخر لمجرد تلاشي زر. | انتقال بين مرحلتين. CSS يكفي لتلوين التركيز. قِس الجزء المؤجل وأوقف التحريك غير اللازم. |
| Three.js | نطاق Three في Fiber وDrei يقبل 0.188.0. يلزم جهاز قادر على الرسم وفقد السياق حالة عادية. | عزل مكوّن حاسب مكانيًا بعد طلبه. البديل SVG مع قائمة، دون تحميل نموذج مسبقًا. راقب زمن الإطار والذاكرة بعد المغادرة. |
| React Three Fiber | نطاق React وDOM من 19 إلى ما دون 19.4، وThree من 0.156. تطابق 19.3.1 و0.188.0 حسابيًا. | اربط مشهدًا اختياريًا بحالة React. ابدأ بقائمة. عند تفعيل الرسم استخدم الطلب عند التغيير وافحص الخمول. |
| Drei | يتطلب Fiber 9 وReact 19 وThree من 0.159. افحص المساعدات المستوردة ولقطة القفل الفعلية. | مساعد محدد فقط عند الحاجة للكاميرا أو التحكم. أزرار اتجاه أصلية أبسط. قِس الطلبات الإضافية وتحرير الموارد. |
| [React Spring](https://github.com/pmndrs/react-spring/blob/40c3ce882117b05f8f597e00026ba385d218bc04/targets/web/package.json) | الفرع الذي فُحص يحمل 11.0.0-beta.3 ويذكر React 19. هذا وصف مصدر وليس توصية بإصدار تجريبي. | يُؤجّل ما لم يثبت احتياج تعليمي لحركة فيزيائية لا تحققها الأدوات الحالية. قارن Motion وحده ولا تجمع المحرّكين. |
| [Lottie](https://github.com/airbnb/lottie-web/blob/bede03d25d232826e0c9dca1733d542d8a7754fb/package.json) | ملف المصدر يحمل 5.13.0. ترخيص المشغّل مستقل عن الرسم. لا دليل على اختبار ربطه بالتطبيق. | تسلسل قصير مع زر إيقاف عند وجود أصل مصرح به. البديل SVG بحالات. قِس المشغّل وملف البيانات والصور المضمّنة مجتمعة. |
| React Flow | React وDOM من 18 وNode من 20. تحقّق من بديل غير بصري للعقد والمنافذ. | تصفح علاقات أو تعديل شبكة. قائمة ثابتة لسلاسل المتطلبات الصغيرة. أجّل الحزمة واختبر وقت التحديد عند زيادة العقد. |
| [Apache ECharts](https://github.com/apache/echarts/blob/51b1f214ab522b2737f2833b43a55b42fa219dc2/package.json) | ملف المصدر يحمل 6.1.0. لا يثبت أن حزمة متصفح مختارة تلائم الميزانية أو تحقق متطلبات الإتاحة. | مؤجل حتى يعجز جدول أو Recharts عن عرض قياس حقيقي. عند تجربة مستقلة قارن كلفة الرسم والخطوط والحجم بالشاشة نفسها. |
| TipTap | React 19 مقبول. يلزم تطابق core وpm عند 3.35.3، وكلاهما بهذه النسخة في القفل. | محرر التقارير عند فتحه فقط. حقل نص يكفي للاستدعاء. قِس بدء المحرر والكتابة العربية بعد منع الامتدادات المدفوعة. |
| MiniSearch | لا شرط React مباشر في بيانات القفل. اختبر تقطيع العربية دون إفساد الرموز الإنجليزية أو البحث بالنص الأصلي. | فهرس عناوين مأذونة محدود. عند كبره استخدم بحث الخادم. قِس الذاكرة وزمن البناء وأزل الفهرس عند الخروج. |
| Dexie | يدخل في نطاق IndexedDB، وتبقى حدود السعة والترحيل والكتابة الخاصة مسارات فشل تحتاج أجهزة فعلية. | مسودة وطابور دون اتصال لكل مساحة. عند فشل التخزين اعرض الحفظ عبر الخادم أو عدم الحفظ صراحة. لا تخزن مفاتيح الإجابات. |
| Playwright | Node من 20. يقفل Playwright 1.63.0 نواة داخلية 1.63.0 كما توجد نواة 1.66.1 في جذر القفل. تحقق من مسار المحرك قبل المقارنة. | مسارات لوحة المفاتيح والعودة والصلاحيات. الفحص اليدوي بديل محدود. اختبارات التطوير خارج مسار الطالب ولا تنزيل لمتصفحات هنا. |
| Vitest | يقبل Vite 8. قيد Node يبدأ بفروع 22.12 و24 و26 فأحدث وفق القفل. تحقق من الفرع الفعلي في CI. | مصفوفة الساعة والحالات. بديل لدالة خالصة هو اختبارات Node المدمجة. لا تُشحن أدوات الاختبار إلى الواجهة. |
| axe-core | يغلف axe-core 4.14.1 ويقبل playwright-core من 1.0.0. Node من 22.12. فرّق بين رخصة الغلاف ومشروع الفحص. | رصد الأسماء والأدوار وبعض مشكلات التباين. قارئ شاشة واختبار يدوي مكملان. خارج حزمة التطبيق. |
| Storybook | مساحة مستقلة بها React 19.3.0 وVite 8.4.6 وStorybook 11.1.0. لا تفترض مطابقة جميع إصدارات الويب. | معرض حالات عناصر ASCEND. استخدم صفحة اختبار معزولة إن لم يلزم المعرض. لا تخلط الـpreview مع بناء الواجهة. |

**ملاحظة توافق** — يعلن الويب `Node >=22.18` لكن `react-router@8.5.5` في القفل يذكر `>=22.22.0`. فمثلًا 22.18.0 يحقق إعلان المشروع وحده ويفشل في مطابقة هذا القيد. هذا فرق بين وصفين يحتاج اختيار إصدار متوافق وفحصًا قبل بناء مقبل، ولا يثبت فشل تثبيت حالي. توجد نسخ مختلفة لبعض الأدوات بين مسودة #3 والقفل، ومنها Fiber وTipTap. لا تستبدل القفل من جدول الترشيح.

### ما أمكن استخدامه في الجلسة

| النطاق | الدليل الحالي | القرار |
|---|---|---|
| [المهارات الأربع المحلية](../../skills) | قُرئت ملفات التصميم والتعلّم والحركة والحوكمة | تعليمات للمراجعة، دون تثبيت حزمة |
| [المهارات الخارجية الـ15](../../registries/skills.json) | تظهر في فهرس الجلسة figma-use وfigma-generate-design وfigma-design-to-code وfigma-code-connect وfigma-3d-transforms وarabic-ux-microcopy وreact-best-practices وcomposio وcreate-plugin | استُخدم دليل figma-use للقراءة. الظهور لا يثبت إمكانية النشر أو الاستحقاق. لم تتأكد من الفهرس تسميات writing-plans وtest-driven-development وsystematic-debugging وverification-before-completion وeducational-motion-review وcontrol-browser بالاسم نفسه |
| [الإضافات التسع](../../registries/plugins.json) | GitHub وFigma استجابا. ظهرت أدوات Context7 وGoogle Drive وSupabase وComposio وMobbin | لا اتصال مطلوب بالحسابات الأخرى. ظهور مسارات Zain GitHub Skills وZain Antigravity Port في دليل المهارات لا يختبر الإضافة كاملة |
| [خوادم MCP الأحد عشر](../../registries/mcp-servers.json) | GitHub وFigma استُخدما. ظهرت واجهات Playwright وContext7 وGoogle Drive وSupabase | لم تظهر في فهرس الأدوات تسميات مستقلة لـChrome DevTools وDeepWiki وMicrosoft Learn وtldraw وWolfram. لا استنتاج عن تثبيتها خارج هذه الجلسة |
| Craft Anything | متاح فعليًا خارج قائمة main ذات الأحد عشر. [الطريقة والحدود](METHODOLOGY_AND_EVIDENCE.md) | لا تعديل للإعداد الدائم أو توليد أصول أو مشروع إعادة بناء |

القفل يذكر أيضًا Recharts 3.11.3 وReact Router 8.5.5 وWorkbox Precaching 7.4.1 برخص MIT، وPDF.js عبر pdfjs-dist 6.5.438 برخصة Apache-2.0. فحص البيانات الثابتة محدود، ولم يُفحص أمن شجرة التبعيات أو توافق كل جهاز. لا ينشئ أي بند في هذه الصفحة إذن تثبيت أو اعتماد.

---

<details>
<summary>الجولة الوثائقية الأولى وحالتها وقت التسجيل · 9c4e878</summary>


Current application read-only [manifest](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/apps/web/package.json) (0.3.1; blob 1bc762125ce9f905f20a63786fc0abe8ed0fe9b1), [Storybook](https://github.com/zla318699-sys/Ascend-/blob/61eb620ef63877434d4d7caa81454799c33bc6b9/apps/storybook/package.json). Technical source [PR #3](https://github.com/zla318699-sys/ASCEND-ENGINEERING-TOOLKIT/pull/3) still draft/unmerged [pinned metadata](https://github.com/zla318699-sys/ASCEND-ENGINEERING-TOOLKIT/blob/aad82d6e7d0f553b290674bf1e6f5c6d9bbf2c49/registries/technical-tools.json). License links and compatibility gates are from that prior metadata review; exact pinned release and assets must be checked before adoption. Manifest declaration is not an installed/runtime claim. **12 of 15 candidates declared** across web/dev and separate Storybook; three not declared. No installs, activation or version changes here.

| Tool | Package | Declared range | Prior upstream license evidence | Selection / caveat |
|---|---|---|---|---|
| Motion | `motion` | ^15.0.3 | [MIT](https://github.com/motiondivision/motion/blob/main/LICENSE.md) | Use existing CSS for simple states; Motion only meaningful transitions/educational control; 110–240ms UI and reduced motion. |
| Three.js | `three` | ^0.188.0 | [MIT](https://github.com/mrdoob/three.js/blob/dev/LICENSE) | Only optional original labelled scenes; 2D SVG fallback, lazy chunks/dispose, no forced WebGL. |
| React Three Fiber | `@react-three/fiber` | ^9.8.2 | [MIT](https://github.com/pmndrs/react-three-fiber/blob/master/LICENSE) | Use existing React wrapper only if justified by interactive lesson; demand frameloop, no offscreen render. |
| Drei | `@react-three/drei` | ^10.7.9 | [MIT](https://github.com/pmndrs/drei/blob/master/LICENSE) | Selective helper imports; avoid extra 3D scene loaders or external models by default. |
| React Spring | `@react-spring/web` | not declared | [MIT](https://github.com/pmndrs/react-spring/blob/next/LICENSE) | Not declared; measured optional physics alternative, do not ship duplicate engine without benefit. |
| Lottie | `lottie-web` | not declared | [MIT](https://github.com/airbnb/lottie-web/blob/master/LICENSE.md) | Not declared; original SVG/CSS first, optional asset-specific license and payload trial. |
| React Flow | `@xyflow/react` | ^13.1.0 | [MIT](https://github.com/xyflow/xyflow/blob/main/LICENSE) | Use current @xyflow/react for graph/port simulations; accessible semantic list/table and deterministic canonical state. |
| Apache ECharts | `echarts` | not declared | [Apache-2.0](https://github.com/apache/echarts/blob/master/LICENSE) | Not declared; Recharts already present; charts require real records, accessible table, no extra runtime until measured gap. |
| TipTap | `@tiptap/react` | ^3.35.3 | [MIT](https://github.com/ueberdosis/tiptap/blob/main/LICENSE.md) | Declared; reuse existing editor and exact source links, no paid extensions needed; inspect version compatibility and sanitization. |
| MiniSearch | `minisearch` | ^7.3.0 | [MIT](https://github.com/lucaong/minisearch/blob/master/LICENSE.txt) | Declared; index authorized local metadata/Arabic and English terms; existing server access guards; no global private index. |
| Dexie | `dexie` | ^4.4.7 | [Apache-2.0](https://github.com/dexie/Dexie.js/blob/master/LICENSE) | Declared; scoped local cache/offline progress, version migrations; logout clears sensitive data; app server remains authority. |
| Playwright | `@playwright/test` | ^1.63.0 | [Apache-2.0](https://github.com/microsoft/playwright/blob/main/LICENSE) | Declared dev; synthetic 390px RTL keyboard/focus/reload/role tests; not evidence of physical mobile. |
| Vitest | `vitest` | ^5.1.2 | [MIT](https://github.com/vitest-dev/vitest/blob/main/LICENSE) | Declared dev; pure state/clock/idempotence/guard tests; add Pytest for backend contract only with isolation. |
| axe-core | `@axe-core/playwright` | ^4.14.1 | [MPL-2.0](https://github.com/dequelabs/axe-core/blob/develop/LICENSE) | Declared @axe-core/playwright dev wrapper, not screen-reader proof; manual keyboard/TalkBack. |
| Storybook | `@storybook/react-vite` | 11.1.0 (separate Storybook workspace) | [MIT](https://github.com/storybookjs/storybook/blob/next/LICENSE) | Separate app dev only; tokens/variants/focus/error/empty catalogue; never include in production bundle. |

Existing PDF.js (pdfjs-dist), Recharts, React Router, Workbox, fonts + current stack remain. No new n8n/Google Stitch/cloud-paid dependencies. Use synthetic local data if authorized later, never mix separate ASCEND codebases. Preserve Astryx as optional reference.

## Skill routing and tool status
Main [37 repos](../../registries/repositories.json), [15 external skills](../../registries/skills.json), [9 plugins](../../registries/plugins.json), [11 MCP servers](../../registries/mcp-servers.json). Four local skills in [skills](../../skills): ascend-design-system, ascend-learning-engine, ascend-motion-review, ascend-toolkit-governance. Registry audit labels from Dec 23 are historical, not host runtime. PR #3 expands the list but is not merged.

| Task | Choose skill(s) from current catalog | Tools / actual evidence in this review |
|---|---|---|
| Plan / test | writing-plans, test-driven-development, systematic-debugging, verification-before-completion, ascend-toolkit-governance | GitHub connector successfully read and wrote only docs Git objects; no app test execution |
| Design RTL and accessibility | ascend-design-system, figma-use, figma-generate-design, arabic-ux-microcopy, react-best-practices | Figma connector listed but not invoked; no Figma edits. Mobbin service metadata only; no Mobbin search, gallery ingest or credits. |
| Design to implementation | figma-design-to-code, figma-code-connect | original layout/flows governed by existing file, not generated assets. Verify Figma access in target host before any modification. |
| Purposeful motion/3D | ascend-motion-review, educational-motion-review, figma-3d-transforms | existing Motion/React Flow, optional Three etc. No runtime testing. |
| Education | ascend-learning-engine; source-evidence-guard / active-recall-spaced-repetition / misconception-detector from user study skill bundle if discoverable on target | require authentic authorized StudyGuide/Exams/ExamsSolutions and verified deterministic data; do not infer bundled user skills are in Toolkit registry or target host. |
| QA | verification-before-completion, systematic-debugging | Playwright / Chrome DevTools / Context7 public docs / test tools as needed on approved target, not called for application QA here |
| Public evidence | control-browser if needed, Context7 documentation on future engineering, GitHub read-only evidence | ordinary web reader used for fresh official public evidence; Craft Anything 0.7.0 verified local MCP read calls, website access denied via consent gate; restricted, no persistent server enablement. |

Remaining plugins and servers (Google Drive, Supabase, Composio, DeepWiki, Microsoft Learn, tldraw, Wolfram) are references only in this work. No data reads or external logins needed. No need to install more skills or add a paid API.

</details>
