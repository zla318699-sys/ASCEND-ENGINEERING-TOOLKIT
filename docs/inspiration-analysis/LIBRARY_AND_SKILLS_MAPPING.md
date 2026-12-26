# Libraries, skills, plugins and MCP mapping — PROPOSED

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
