# ASCEND technical library catalogue — 2026-12-24

Scope: 15 requested libraries, 43 total upstream references (37 retained + 6 new). Nine were already referenced; eight of the fifteen are directly declared in the application manifest (including development dependencies). React Spring was already a reference, not a direct dependency. No installation, runtime test, application edit or deployment was performed by this catalogue update. The exact packages and upstream sources are in [technical-tools.json](../registries/technical-tools.json). Historical execution logs remain intact.

## Catalogue and task mapping

| Library | npm package | Upstream root licence | App declared range (read-only) | Adoption policy | Plan IDs |
|---|---|---|---|---|---|
| Motion | `motion` | MIT | ^15.0.3 | reuse-existing | 02.06, 03.05, 05.03, 11.04 |
| Three.js | `three` | MIT | ^0.188.0 | reuse-existing | 02.06, 05.03, 11.05 |
| React Three Fiber | `@react-three/fiber` | MIT | ^9.8.2 | reuse-existing | 02.06, 05.03, 11.05 |
| Drei | `@react-three/drei` | MIT | ^10.7.9 | reuse-existing | 02.06, 05.03, 11.05 |
| React Spring | `@react-spring/web` | MIT | Not directly declared | optional-alternative | 02.06, 05.03, 11.05 |
| Lottie | `lottie-web` | MIT | Not directly declared | optional-candidate | 02.06, 03.04, 05.03, 11.04 |
| React Flow | `@xyflow/react` | MIT | ^13.1.0 | reuse-existing | 05.06, 07.02, 11.04 |
| Apache ECharts | `echarts` | Apache-2.0 | Not directly declared | optional-alternative | 06.05, 07.04, 08.06, 09.04 |
| TipTap | `@tiptap/react` | MIT | Not directly declared | optional-candidate | 05.02, 05.05, 11.03, 11.04 |
| MiniSearch | `minisearch` | MIT | Not directly declared | optional-candidate | 04.06, 04.07, 11.05 |
| Dexie | `dexie` | Apache-2.0 | Not directly declared | optional-candidate | 03.06, 05.07, 07.03, 11.06 |
| Playwright | `@playwright/test` | Apache-2.0 | ^1.63.0 | reuse-existing-dev | 03.07, 11.02, 11.04, 11.05 |
| Vitest | `vitest` | MIT | ^5.1.2 | reuse-existing-dev | 00.05, 05.07, 06.06, 11.01 |
| axe-core | `@axe-core/playwright` | MPL-2.0 | ^4.14.1 | reuse-existing-dev | 02.04, 11.04 |
| Storybook | `@storybook/react-vite` | MIT | Not directly declared | optional-dev | 02.04, 02.07, 11.01, 11.04 |

## Evidence

- Base Toolkit commit: `14891ab539af3f863bbf942ad910a8d74cd9ba28`; Astryx gitlink: `451e6df8ff6cb5f3d0a2627bbdf8fb2922cde01b` at `external/astryx`. All existing entries preserved; registry counts adjusted; no dependency copied or downloaded.
- App manifest: [apps/web/package.json](https://github.com/zla318699-sys/Ascend-/blob/main/apps/web/package.json), blob `49b87240806d49b26a36736fb6ec881787a4eb99`. React ^19.3.1, Vite ^8.4.5, TypeScript ~5.9, Node >=22.18. Declared version ranges are not an installation report.
- Canonical repository metadata and root licence texts read from GitHub for all 15. A licence blob SHA records the exact examined content; default-branch links can change. For exact package versions and dependencies, inspect published stable release package and licence before adoption, not just root licence. No transitive/security audit or GPU/mobile performance measurements were performed here.

| Library | License source (blob SHA) | Package-manifest evidence when inspected |
|---|---|---|
| Motion | [MIT](https://github.com/motiondivision/motion/blob/main/LICENSE.md) `81110442c72270dd317667cc52181522647401f2` | [manifest](https://github.com/motiondivision/motion/blob/main/packages/motion/package.json) `a7ad49f07d5c65a32066660a4cf95ff9739bf55f`; observed `15.0.3` |
| Three.js | [MIT](https://github.com/mrdoob/three.js/blob/dev/LICENSE) `8ada2a5f982916b0ba4b7a0aa7de347587e745d7` | [manifest](https://github.com/mrdoob/three.js/blob/dev/package.json) `cccf4de140f89207f86fcb766395bb925417dc1e`; observed `0.188.0` |
| React Three Fiber | [MIT](https://github.com/pmndrs/react-three-fiber/blob/master/LICENSE) `493cfb3c8335c31bea327e0e27a8cb22004111d7` | [manifest](https://github.com/pmndrs/react-three-fiber/blob/master/packages/fiber/package.json) `98861a99704cb0f18a6dfd0397da429a2a40ea68`; observed `9.8.1` |
| Drei | [MIT](https://github.com/pmndrs/drei/blob/master/LICENSE) `55e1bd7f9a4bcd86361e735f17d740ee35757c7b` | [manifest](https://github.com/pmndrs/drei/blob/master/package.json) `59f228229f86a66129544d9ad7d18fb4b17b7ea8`; observed `0.0.0-semantic-release` |
| React Spring | [MIT](https://github.com/pmndrs/react-spring/blob/next/LICENSE) `a926771a85a09870f8799e988d8f191ef00ae44a` | [manifest](https://github.com/pmndrs/react-spring/blob/next/targets/web/package.json) `b34daf7d692995908e0fb430f6d11f3f4ccee42e`; observed `11.0.0-beta.3` |
| Lottie | [MIT](https://github.com/airbnb/lottie-web/blob/master/LICENSE.md) `9c1cd7cb84357f4aa3d57ff961cd37d993055ef5` | [manifest](https://github.com/airbnb/lottie-web/blob/master/package.json) `05491030fdc45d7d1c47743b6d9d6e8d6b81a284`; observed `5.13.0` |
| React Flow | [MIT](https://github.com/xyflow/xyflow/blob/main/LICENSE) `072ff46d7c23dd8e18ccba11aa6563f14e524312` | [manifest](https://github.com/xyflow/xyflow/blob/main/packages/react/package.json) `c9370a1321f0037200da46f19278e698bcaa8e62`; observed `13.1.0` |
| Apache ECharts | [Apache-2.0](https://github.com/apache/echarts/blob/master/LICENSE) `c633765305b658c2b42837d2b72071d73c0379c5` | [manifest](https://github.com/apache/echarts/blob/master/package.json) `ca0c9a3596771b759761f244702dba83152f2ed6`; observed `6.1.0` |
| TipTap | [MIT](https://github.com/ueberdosis/tiptap/blob/main/LICENSE.md) `4b28a553b563cc04587a3768c11755512ad42638` | [manifest](https://github.com/ueberdosis/tiptap/blob/main/packages/react/package.json) `1350857481f6d2e05b84fb618ed5e2f47959440d`; observed `3.30.3` |
| MiniSearch | [MIT](https://github.com/lucaong/minisearch/blob/master/LICENSE.txt) `30922d0947fbb0be92af59f0f0a7340a222b9eb8` | [manifest](https://github.com/lucaong/minisearch/blob/master/package.json) `0fffa449ddf446ab8510dae2d5a19e1ff2926b74`; observed `7.3.0` |
| Dexie | [Apache-2.0](https://github.com/dexie/Dexie.js/blob/master/LICENSE) `e06d2081865a766a8668acc12878f98b27fc9ea0` | [manifest](https://github.com/dexie/Dexie.js/blob/master/package.json) `2402fe7aa7b45a81d19ee8d938753cd9688b9e8a`; observed `4.4.7` |
| Playwright | [Apache-2.0](https://github.com/microsoft/playwright/blob/main/LICENSE) `df112373eb2e23e459bf93ec412be1764dc5a38b` | App declared range only; verify exact package release before install |
| Vitest | [MIT](https://github.com/vitest-dev/vitest/blob/main/LICENSE) `0e5771dddf4e96ebc77c349f53fc763b910e63c0` | App declared range only; verify exact package release before install |
| axe-core | [MPL-2.0](https://github.com/dequelabs/axe-core/blob/develop/LICENSE) `be2cc4dfb609fb6c38f6365ec345bded3350dd63` | App declared range only; verify exact package release before install |
| Storybook | [MIT](https://github.com/storybookjs/storybook/blob/next/LICENSE) `c471193f579c9932de81221ec10008b5c68b2260` | [manifest](https://github.com/storybookjs/storybook/blob/next/code/frameworks/react-vite/package.json) `bb1fd5a71a4adc0101c10f37f258729624cb80b0`; observed `11.2.0-alpha.1` |

React Spring official docs: https://www.react-spring.dev/docs/getting-started (React 19 line; older React uses v9). Storybook official framework requirements: https://storybook.js.org/docs/get-started/frameworks/react-vite and https://storybook.js.org/docs/get-started/install. Source branch metadata showed a React Spring beta and Storybook alpha; do not install these without explicit approval. The observed TipTap React peer range includes React 19. The observed Storybook react-vite next-branch peer range includes Vite 8. Those are compatibility signals, not proof of stable published versions resolving. Motion, Fiber, Drei and React Flow source ranges are indexed in the JSON. Lottie, ECharts, MiniSearch and Dexie were reviewed as standalone JS libraries; test build and actual use before integrating.

## Safe usage / install workflow (future approved app change only)

1. Read the app AGENTS.md, existing package.json and lockfile. Confirm clean isolated branch, rollback point, sufficient RAM and disk. No production interaction, no automatic downloads from this toolkit.
2. For a task select the item and linked skills/role. Prefer existing declared ranges; do not add a second implementation for the same responsibility. If a candidate fills a measured gap, inspect stable versions with `npm view <package>@<exact-version> version peerDependencies engines license --json` in the authorized app context; inspect release source/licence and transitive licence/security. Pin exact versions and preserve lockfile; no `--force` or `--legacy-peer-deps` to conceal conflicts. Never use prerelease accidentally.
3. An optional candidate may be installed only after approval, using `npm install --save-exact <package>@<approved-version>` for runtime or `npm install -D --save-exact <package>@<approved-version>` for dev-only. For TipTap use aligned core, pm and chosen OSS extensions; for Storybook align `storybook` and `@storybook/react-vite` plus necessary dev-only peers. No blanket install-all script. Root licence does not authorize Pro/cloud services or third-party media.
4. In approved development only, run `npm ls`, `npm run check`, `npm run build`, `npm run budget`, `npm run e2e`; run applicable API tests, verify no regression, Arabic/RTL, keyboard, reduced motion, offline, resource limits. Use the 180KB initial gzip budget in the app; lazy 3D, no idle render loop, dispose resources. For local IndexedDB test logout isolation, quota and migrations. For visual tests capture empty and populated state, actual canvas render on capable GPU, fallback and browser traces; mark GPU/physical device verification blocked if unavailable.
5. Record actual commands/results, exact version/commit, peer resolution, licence/security scan, visual evidence, cost and rollback. Await owner review. No tests or tools are claimed executed merely because listed.

## Integration boundaries
- **Motion** — 2D transitions, shared elements, state feedback. ADE motion tokens; 110–240 ms; reduced-motion, no duplicate motion runtime; test bundle and trace. Skills: ascend-design-system, ascend-motion-review. Roles: animation-engineer, frontend-engineer, qa-engineer.
- **Three.js** — Original educational models, seed/pot, and subject simulation geometry. Lazy chunks; WebGL2 optional; demand render; dispose resources; no continuous idle draw. Skills: ascend-motion-review, ascend-learning-engine. Roles: three-d-engineer, animation-engineer, performance-engineer.
- **React Three Fiber** — React canvas integration for interactive subject and memory palace scenes. React 19 / three peer range must match pinned release; existing app uses v9.8.2; do not infer release from default-branch v9.8.1. Skills: ascend-motion-review, ascend-learning-engine. Roles: three-d-engineer, frontend-engineer, performance-engineer.
- **Drei** — Opt-in camera controls, loaders and scene helpers. Tree-shake imports; avoid extra environments and continuous effects; verify against fiber 9 and three version. Skills: ascend-motion-review, ascend-learning-engine. Roles: three-d-engineer, performance-engineer.
- **React Spring** — Physics motion only where Motion cannot meet a measured requirement. Use React 19-compatible stable release; do not use v9 or beta by default, do not duplicate Motion for same feature. Skills: ascend-motion-review, ascend-toolkit-governance. Roles: animation-engineer, performance-engineer, code-reviewer.
- **Lottie** — Lightweight original vector animation for onboarding and educational feedback. Evaluate SVG/canvas renderer and file size, stop offscreen, destroy instances, local original JSON only; no remote asset or music licensing assumption. Skills: ascend-motion-review, ascend-design-system. Roles: animation-engineer, ui-ux-designer, performance-engineer.
- **React Flow** — Interactive concept map, prerequisites and learning links. Existing React 19 peer-compatible on inspected default branch; preserve keyboard/list fallback, lazy render large maps. Skills: ascend-learning-engine, ascend-design-system. Roles: frontend-engineer, product-architect, qa-engineer.
- **Apache ECharts** — Charts for exam patterns, progress and mastery if Recharts cannot serve. No React wrapper required; modular imports and disposal; do not ship both chart libraries for same task; accessible tables. Skills: ascend-design-system, ascend-learning-engine. Roles: frontend-engineer, performance-engineer, qa-engineer.
- **TipTap** — Technical reports and study notes editing. Core OSS only; align @tiptap/core, @tiptap/pm and selected extensions; sanitize output and verify keyboard/RTL; no paid Pro extensions/cloud/collaboration. Skills: ascend-learning-engine, ascend-design-system, ascend-toolkit-governance. Roles: frontend-engineer, security-engineer, qa-engineer.
- **MiniSearch** — Local full-text search for approved study content. No React runtime peer declared in inspected manifest; evaluate Arabic normalization, memory, indexing scope and tenant isolation; do not replace semantic retrieval. Skills: ascend-learning-engine, ascend-toolkit-governance. Roles: frontend-engineer, backend-engineer, performance-engineer.
- **Dexie** — Typed IndexedDB access for offline review queue and notes. Use local Dexie only; preserve Workbox/current storage and migrations; clear on sign-out and test per-user isolation, quota and sync; no Dexie Cloud. Skills: ascend-learning-engine, ascend-toolkit-governance. Roles: frontend-engineer, database-engineer, security-engineer.
- **Playwright** — Browser journey, mobile/RTL, animation and fallback visual evidence. Dev-only; use current browser binaries; no live production writes; verify integration against configured environment. Skills: ascend-toolkit-governance, ascend-motion-review. Roles: qa-engineer, performance-engineer.
- **Vitest** — Unit and component regression tests. Reuse Vite-aligned existing suite; no second runner; run failing test then passing test in authorized project. Skills: ascend-toolkit-governance, ascend-learning-engine. Roles: qa-engineer, frontend-engineer, code-reviewer.
- **axe-core** — Automated accessibility scans; core through existing Playwright adapter. MPL-2.0 root: respect file-level obligations for covered modifications; complement with manual keyboard/contrast checks; not an accessibility guarantee. Skills: ascend-design-system, ascend-toolkit-governance. Roles: qa-engineer, ui-ux-designer.
- **Storybook** — Isolated stories for 8 styles, six palettes, empty/error/loading states and motion. Dev-only; inspect stable peer range for Vite 8, React 19 and TS 5.9; observed next branch alpha is not an installation recommendation; no Chromatic paid/cloud requirement. Skills: ascend-design-system, ascend-motion-review, ascend-toolkit-governance. Roles: ui-ux-designer, figma-specialist, frontend-engineer, qa-engineer.

## Local toolkit validation

`python3 scripts/verify.py` verifies inventory integrity, unique normalized repository names/URLs, exact requested set, links to existing roles/skills/tasks, disabled installation, evidence fields and scope. `python3 -m unittest discover -s scripts -p 'test_technical_tools.py'` exercises positive and tampered input scenarios. These checks do not fetch upstream packages, prove licence compliance, resolve peers or test product runtime. PowerShell verifier is a manifest-presence check only.

### Recorded verification (2026-12-24)

- Reconstructed 46 original text blobs in an isolated review directory and verified their Git blob SHA-1s against the base tree.
- `python3 scripts/verify.py`: PASS — 14 agents, five registries, 15 technical tools, no secret-pattern match.
- `python3 -m unittest discover -s scripts -p 'test_technical_tools.py'`: 10/10 passed (valid input and nine tampering cases).
- PowerShell execution and npm installation, peer resolution, security/transitive licence review and product runtime testing remain unverified.
