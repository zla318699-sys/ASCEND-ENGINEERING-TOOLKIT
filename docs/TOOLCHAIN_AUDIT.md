# Toolchain audit, 2026-12-23

What of this toolkit was really there, connected, called and proven while ASCEND STUDY was built. A name in a registry proves nothing, so each line below says what was seen. The same facts are in the `audit` part of every entry in `registries/`, and `python3 scripts/verify.py` refuses an entry that claims to be used without evidence.

The record of each task, with what went in and what came out, is in the app repository: `TOOLCHAIN_USAGE_LOG.md`.

## The words

| Status | Meaning |
|---|---|
| DISCOVERED | Its name is known. Nothing was opened |
| AVAILABLE | It was there and could be called, and was not |
| CONNECTED | It answered, for example to a sign-in or a search |
| INVOKED | It was called and its result was used |
| VERIFIED | It was called, and a test or a measurement shows that the result works |
| BLOCKED | It was wanted and could not be used. The reason is written |
| NOT APPLICABLE | It would not help here. The reason is written |

## What was found in the repository

- The registries, tokens, four skills and two documents were complete and readable. The three PowerShell scripts only read, or do nothing without a switch.
- No secret in any file or in the history.
- `scripts/verify.ps1` needs PowerShell. `scripts/verify.py` does the same checks, and more, with Python alone.
- The six palettes in `design-tokens/palettes.json` are the owner's. The app keeps their values in `packages/ade`, and derives the soft tones, the states and the dark rooms from them.
- `external/astryx` was fetched on its own, without `--recursive`, and measured in a copy of the app. It stays a reference.

## Decisions

- **Development tools stay here.** Nothing from this repository is copied into the app, except the values of the palettes.
- **One tool for one job.** Where the list offers two (Motion and React Spring, React Flow and Mermaid), one was chosen and the other is marked NOT APPLICABLE.
- **On the internet, for a trial (2026-12-24).** The owner asked to try the app on Supabase and Vercel. Both are on their free plans. Supabase holds one new project. So does Vercel, and an empty one is left in the owner's other account there, where the work began. Vercel is not in the owner's list; its command and its server were used for this alone, after the owner approved the sign-in. The results are in the app repository, `docs/reports/testing.md`.
- **Cost.** Nothing paid was used. Firecrawl was available and is billed per request, so it was left alone. n8n is free for internal use under its own licence, which is not an open-source licence.
- **Permissions.** GitHub writes went to the two ASCEND repositories only. In Google Drive, only searches were made. In Figma, one new file was created and no other was opened.
- **Agents.** The fourteen engineering agents in `agents/engineering` describe roles. The work itself was done by one session that followed those roles in turn; they were not run as separate workers.

## Repositories

| Name | Status | Version | Licence | Evidence, or why not |
|---|---|---|---|---|
| obra/superpowers | INVOKED | 7.1.0 | MIT | Skill calls: brainstorming, writing-plans, test-driven-development, verification-before-completion. Installed as a plugin, not from this list. |
| vercel-labs/agent-skills | DISCOVERED |  |  | Not opened. The react-best-practices skill was taken from the Vercel plugin (Apache-2.0). |
| anthropics/skills | DISCOVERED |  |  | Not opened. The host already carries its own skills. |
| facebook/react | VERIFIED | 19.3.1 | MIT | The web app: unit and browser tests pass. |
| vitejs/vite | VERIFIED | 8.4.5 | MIT | Production build and its size check. |
| tailwindlabs/tailwindcss | VERIFIED | 4.3.5 | MIT | Every page. Its own palette is switched off in favour of ADE. |
| motiondivision/motion | VERIFIED | 15.0.3 | MIT | The frame that travels in the switching diagrams, loaded only there. |
| mrdoob/three.js | VERIFIED | 0.188.0 | MIT | The 3D plant, with a drawing as fallback. |
| pmndrs/react-three-fiber | VERIFIED | 9.8.2 | MIT | The 3D plant. |
| pmndrs/drei | VERIFIED | 10.7.9 | MIT | The computer that turns in Computer Services: its controls, rounded parts and adaptive sharpness. Seen on a phone and a desktop size, by day and by night. |
| pmndrs/react-spring | NOT APPLICABLE |  |  | Motion is the motion library of the stack. Two would do one job. |
| xyflow/xyflow | VERIFIED | 13.1.0 | MIT | The concept map, with the same concepts as a list. |
| mermaid-js/mermaid | NOT APPLICABLE |  |  | Teaching diagrams need steps, right-to-left labels and a still version. They are drawn in the app. |
| shadcn-ui/ui | NOT APPLICABLE |  |  | Native elements carry the behaviour and ADE carries the look. Copying a second set would need the same restyling as writing them. |
| lucide-icons/lucide | VERIFIED | 1.96.0 | ISC | Icons on every page. |
| recharts/recharts | VERIFIED | 3.11.3 | MIT | Two charts, each with a table. |
| vite-pwa/vite-plugin-pwa | VERIFIED | 2.0.0 | MIT | Install and offline tests. |
| GoogleChrome/workbox | VERIFIED | 7.4.1 | MIT | The service worker. |
| fastapi/fastapi | VERIFIED | 0.168.1 | MIT | 132 operations. |
| sqlalchemy/sqlalchemy | VERIFIED | 2.1.10 | MIT | Every table and query. |
| sqlalchemy/alembic | VERIFIED | 1.20.1 | MIT | Two migrations; CI compares them with the models. |
| postgres/postgres | VERIFIED | 17.12 | PostgreSQL | Row-level policies tested with a role that owns nothing. |
| pgvector/pgvector | VERIFIED | 1.0.0 | PostgreSQL | Meaning search, off by default. |
| mozilla/pdf.js | VERIFIED | 6.5.438 | Apache-2.0 | The page reader. |
| py-pdf/pypdf | VERIFIED | 7.4.0 | BSD-3-Clause | Arabic text with its places on the page. |
| tesseract-ocr/tesseract | VERIFIED | 5.3.4 | Apache-2.0 | A scanned Arabic page read in a clean Ubuntu. |
| vitest-dev/vitest | VERIFIED | 5.1.2 | MIT | Unit tests of the web app. |
| pytest-dev/pytest | VERIFIED | 9.2.0 | MIT | Tests of the API. |
| microsoft/playwright | VERIFIED | 1.63.0 | Apache-2.0 | Every journey on a phone and a desktop. |
| dequelabs/axe-core | VERIFIED | 4.14.1 | MPL-2.0 | Every page, and contrast in twelve looks. |
| GoogleChrome/lighthouse | VERIFIED | 13.9.1 | Apache-2.0 | Performance report of the app. |
| n8n-io/n8n | VERIFIED | 2.50.19 | Sustainable Use License: free for internal use, not open source | Three workflows imported, published and run against the app. |
| BerriAI/litellm | NOT APPLICABLE |  |  | The app talks to five free services through one small client. A proxy would cost memory a 7 GB computer needs. |
| walidboulanouar/freefall | DISCOVERED |  |  | Not opened. Nothing in the app needs it. |
| gitleaks/gitleaks | VERIFIED | 8.30.1 |  | History scanned: no leaks. Part of CI. |
| semgrep/semgrep | VERIFIED |  |  | Six rule sets over both languages. Part of CI. |
| meta/astryx | VERIFIED | 451e6df | MIT | Built into a test copy of the app and measured: +159.5 KB of script and +51 KB of styles, compressed. Kept as a reference (decision 4 in the app). |

## Skills

| Name | Status | Version | Licence | Evidence, or why not |
|---|---|---|---|---|
| writing-plans | INVOKED | 7.1.0 |  | superpowers:writing-plans, 17:01 UTC. Output: docs/superpowers/plans in the app. |
| test-driven-development | INVOKED | 7.1.0 |  | superpowers:test-driven-development, 17:01 UTC. Tests written and seen failing first. |
| systematic-debugging | AVAILABLE |  |  | Installed. Its steps were followed from the plan, but the skill itself was not called. |
| verification-before-completion | INVOKED | 7.1.0 |  | superpowers:verification-before-completion, 23:13 UTC. Output: docs/reports/directive.md in the app, every requirement with its proof. |
| figma-use | INVOKED | 2.2.211 |  | figma:figma-use, 17:08 UTC, before every write to the Figma file. |
| figma-generate-design | INVOKED | 2.2.211 |  | figma:figma-generate-design, 17:08 UTC. Output: the phone and desktop screens. |
| figma-design-to-code | AVAILABLE |  |  | Not needed: the Figma file and the code were written from the same ADE tokens, not one from the other. |
| figma-code-connect | BLOCKED | 2.2.211 |  | get_code_connect_suggestions on the Button component, 22:42 UTC: "None of the unmapped components in this selection can be connected to code." Links are kept in a published library, which needs a paid Figma plan. Each component carries the path of its code in its description instead. |
| arabic-ux-microcopy | INVOKED | 1.0.0 |  | antigravity-portable-duet:arabic-ux-microcopy, 18:33 UTC. Output: src/i18n/ar.ts. |
| educational-motion-review | INVOKED | 1.0.0 |  | antigravity-portable-duet:educational-motion-review, 18:33 UTC. Every moving diagram has a still version. |
| react-best-practices | INVOKED | 0.58.3 | Apache-2.0 | vercel:react-best-practices, 18:59 UTC. |
| figma-3d-transforms | NOT APPLICABLE |  |  | The plant is drawn and modelled in code from the same numbers. |
| control-browser | NOT APPLICABLE |  |  | No skill of this name on the host. Playwright drove the browser. |
| composio | BLOCKED |  |  | No plugin, skill or server of this name was available to the session. |
| create-plugin | NOT APPLICABLE |  |  | Nothing here had to become a plugin. |

## Plugins

| Name | Status | Version | Licence | Evidence, or why not |
|---|---|---|---|---|
| Zain GitHub Skills | BLOCKED |  |  | No plugin of exactly this name on the host. zain-design-engineering 1.0.0 and zain-duet-study-engineering 0.1.0 were there and were not called. |
| Zain Antigravity Port | INVOKED | 1.0.0 |  | Installed as antigravity-portable-duet. Both of its skills were called. |
| Context7 | CONNECTED |  |  | Used through its server; see mcp-servers.json. |
| Figma | INVOKED | 2.2.211 |  | Four of its skills were called, and its server wrote the file. |
| GitHub | INVOKED |  |  | Pushes, the pull request and CI through the gh command, limited to the two ASCEND repositories. |
| Google Drive | CONNECTED |  |  | Three searches through its server; see mcp-servers.json. |
| Supabase | INVOKED |  |  | 2026-12-24. Its skill was read before the set-up was written. PostgreSQL still runs on the owner's computer; Supabase is for the trial that the owner asked for. |
| Composio | BLOCKED |  |  | Not on the host. |
| Mobbin | NOT APPLICABLE |  |  | Its server was listed and not used: the visual direction came from the owner's own files. |

## MCP servers

| Name | Status | Version | Licence | Evidence, or why not |
|---|---|---|---|---|
| Context7 | VERIFIED |  |  | Documentation read for Vite PWA, Tailwind CSS, Motion, React Router, React Flow, SQLAlchemy, FastAPI, PDF.js, Recharts, React Three Fiber, Drei, n8n, Vite, Rolldown, Psycopg, Schemathesis, Ollama and Groq. |
| Figma | VERIFIED |  |  | File psPCqa0x8PyhvFvDJDfbpw: variables, components, screens, prototype. One version saved by name. |
| GitHub | AVAILABLE |  |  | The gh command did the same work; the server was not called. |
| Playwright | AVAILABLE |  |  | Its server was listed and not called. Playwright itself ran every browser test. |
| Chrome DevTools | BLOCKED |  |  | No server of this name in the session. Playwright's protocol session throttled the processor and the network instead. |
| DeepWiki | BLOCKED |  |  | No server of this name in the session. |
| Microsoft Learn | BLOCKED |  |  | No server of this name in the session. |
| tldraw | BLOCKED |  |  | No server of this name in the session. The flows are in the Figma file. |
| Google Drive | INVOKED |  |  | Three searches. The approved study folders were not found, so nothing was read or downloaded. The owner has to share or name the folder. |
| Wolfram | BLOCKED |  |  | No server of this name in the session. Arithmetic is checked by code. |
| Supabase | VERIFIED |  |  | 2026-12-24. At the owner's request it made one free project, ascend-study, ran ASCEND's set-up there and checked it: no table can be read with the public key, and no security advice is open. Two older projects were read and not changed. |

## 2026-12-24 — technical catalog supplement

The historical execution audit above is unchanged. The requested 15 entries are indexed in [technical-tools.json](../registries/technical-tools.json); nine references were already in the upstream registry, six are new. The root licence and canonical GitHub repository were read for all 15, and the existing app manifest was read without edits. This is metadata review, NOT proof of installation or runtime integration. No historical `VERIFIED` or `NOT APPLICABLE` status has been changed. React Spring now has current MIT licence evidence, but the reason for preferring Motion remains. All optional candidates are disabled for automatic install. See [detailed evidence and compatibility gates](TECHNICAL_TOOLCHAIN.md).
