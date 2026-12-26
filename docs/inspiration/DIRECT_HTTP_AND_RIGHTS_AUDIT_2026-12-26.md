# ASCEND Inspiration Library — direct HTTP and rights audit

Review date: 2026-12-26. Scope: 54 products + 10 design sources. An unauthenticated Python urllib HTTP GET was issued for each of the 64 original URLs, with an 18-second per-request timeout, a proxy, 8 concurrent workers, and a generic ASCEND audit user agent. Redirects were followed and the final URL and status recorded. Only response headers were required for the 64 landing-page checks. A 200 does not prove the page or its full content is usable, licensed, or accessible in every geography/session. A 403 may be an automated-client restriction. A 202 requires further interpretation. No attempt to bypass access controls was made.

Results: 60 HTTP 200, one HTTP 202 (Dribbble), three HTTP 403 (Moodle, Perplexity and Behance). All 64 requests produced an HTTP response. Reference names, original URLs and prior evidence remain in the registry. The historical Godly URL redirects to Recent; Recent's [official information page](https://recent.design/info) identifies it as succeeding Godly, so the catalog now points to https://recent.design/ while retaining the original URL.

| # | Reference | Original requested URL | GET status | Final URL | Interpretation |
|---|---|---|---:|---|---|
| 1 | \\|H\\|e\\|a\\|d\\|s\\|p\\|a\\|c\\|e\\| | https://www.headspace.com/ | 200 | https://www.headspace.com/ | HTTP response, content and product functionality not verified |
| 2 | \\|E\\|n\\|d\\|e\\|l\\| | https://endel.io/ | 200 | https://endel.io/ | HTTP response, content and product functionality not verified |
| 3 | \\|A\\|p\\|p\\|l\\|e\\| \\|F\\|i\\|t\\|n\\|e\\|s\\|s\\|+\\| | https://www.apple.com/apple-fitness-plus/ | 200 | https://www.apple.com/apple-fitness-plus/ | HTTP response, content and product functionality not verified |
| 4 | \\|T\\|h\\|i\\|n\\|g\\|s\\| \\|3\\| | https://culturedcode.com/things/ | 200 | https://culturedcode.com/things/ | HTTP response, content and product functionality not verified |
| 5 | \\|L\\|i\\|n\\|e\\|a\\|r\\| | https://linear.app/ | 200 | https://linear.app/ | HTTP response, content and product functionality not verified |
| 6 | \\|F\\|i\\|n\\|c\\|h\\| | https://finchcare.com/ | 200 | https://finchcare.com/ | HTTP response, content and product functionality not verified |
| 7 | \\|B\\|r\\|i\\|l\\|l\\|i\\|a\\|n\\|t\\| | https://brilliant.org/ | 200 | https://brilliant.org/ | HTTP response, content and product functionality not verified |
| 8 | \\|L\\|a\\|b\\|s\\|t\\|e\\|r\\| | https://www.labster.com/ | 200 | https://www.labster.com/ | HTTP response, content and product functionality not verified |
| 9 | \\|P\\|h\\|E\\|T\\| | https://phet.colorado.edu/ | 200 | https://phet.colorado.edu/ | HTTP response, content and product functionality not verified |
| 10 | \\|C\\|i\\|s\\|c\\|o\\| \\|P\\|a\\|c\\|k\\|e\\|t\\| \\|T\\|r\\|a\\|c\\|e\\|r\\| | https://www.netacad.com/ | 200 | https://www.netacad.com/ | HTTP response, content and product functionality not verified |
| 11 | \\|D\\|u\\|o\\|l\\|i\\|n\\|g\\|o\\| | https://www.duolingo.com/ | 200 | https://www.duolingo.com/ | HTTP response, content and product functionality not verified |
| 12 | \\|C\\|o\\|m\\|p\\|l\\|e\\|t\\|e\\| \\|A\\|n\\|a\\|t\\|o\\|m\\|y\\| | https://3d4medical.com/ | 200 | https://3d4medical.com/ | HTTP response, content and product functionality not verified |
| 13 | \\|N\\|o\\|t\\|e\\|b\\|o\\|o\\|k\\|L\\|M\\| | https://notebooklm.google.com/ | 200 | https://notebook.google.com/ | HTTP response, content and product functionality not verified |
| 14 | \\|S\\|t\\|u\\|d\\|y\\|F\\|e\\|t\\|c\\|h\\| | https://www.studyfetch.com/ | 200 | https://www.studyfetch.com/ | HTTP response, content and product functionality not verified |
| 15 | \\|R\\|e\\|m\\|N\\|o\\|t\\|e\\| | https://www.remnote.com/ | 200 | https://www.remnote.com/ | HTTP response, content and product functionality not verified |
| 16 | \\|G\\|i\\|z\\|m\\|o\\| | https://gizmo.ai/ | 200 | https://gizmo.ai/ | HTTP response, content and product functionality not verified |
| 17 | \\|K\\|n\\|o\\|w\\|t\\| | https://knowt.com/ | 200 | https://knowt.com/ | HTTP response, content and product functionality not verified |
| 18 | \\|K\\|h\\|a\\|n\\|m\\|i\\|g\\|o\\| | https://www.khanacademy.org/khan-labs | 200 | https://www.khanacademy.org/khan-labs | HTTP response, content and product functionality not verified |
| 19 | \\|O\\|b\\|s\\|i\\|d\\|i\\|a\\|n\\| | https://obsidian.md/ | 200 | https://obsidian.md/ | HTTP response, content and product functionality not verified |
| 20 | \\|H\\|e\\|p\\|t\\|a\\|b\\|a\\|s\\|e\\| | https://heptabase.com/ | 200 | https://heptabase.com/ | HTTP response, content and product functionality not verified |
| 21 | \\|M\\|u\\|s\\|e\\| | https://museapp.com/ | 200 | https://allume.com/ | HTTP response, content and product functionality not verified |
| 22 | \\|M\\|i\\|l\\|a\\|n\\|o\\|t\\|e\\| | https://milanote.com/ | 200 | https://milanote.com/ | HTTP response, content and product functionality not verified |
| 23 | \\|A\\|n\\|k\\|i\\| | https://apps.ankiweb.net/ | 200 | https://apps.ankiweb.net/ | HTTP response, content and product functionality not verified |
| 24 | \\|S\\|t\\|r\\|u\\|c\\|t\\|u\\|r\\|e\\|d\\| | https://structured.app/ | 200 | https://structured.app/ | HTTP response, content and product functionality not verified |
| 25 | \\|S\\|u\\|n\\|s\\|a\\|m\\|a\\| | https://www.sunsama.com/ | 200 | https://www.sunsama.com/ | HTTP response, content and product functionality not verified |
| 26 | \\|F\\|o\\|r\\|e\\|s\\|t\\| | https://www.forestapp.cc/ | 200 | https://www.forestapp.cc/ | HTTP response, content and product functionality not verified |
| 27 | \\|M\\|o\\|t\\|i\\|o\\|n\\| \\|(\\|p\\|l\\|a\\|n\\|n\\|e\\|r\\|)\\| | https://www.usemotion.com/ | 200 | https://www.usemotion.com/ | HTTP response, content and product functionality not verified |
| 28 | \\|L\\|i\\|f\\|e\\|A\\|t\\| | https://lifeat.io/ | 200 | https://lifeat.io/ | HTTP response, content and product functionality not verified |
| 29 | \\|v\\|i\\|s\\|i\\|o\\|n\\|O\\|S\\| | https://developer.apple.com/visionos/ | 200 | https://developer.apple.com/visionos/ | HTTP response, content and product functionality not verified |
| 30 | \\|S\\|p\\|l\\|i\\|n\\|e\\| | https://spline.design/ | 200 | https://spline.design/ | HTTP response, content and product functionality not verified |
| 31 | \\|R\\|i\\|v\\|e\\| | https://rive.app/ | 200 | https://rive.app/ | HTTP response, content and product functionality not verified |
| 32 | \\|M\\|o\\|n\\|u\\|m\\|e\\|n\\|t\\| \\|V\\|a\\|l\\|l\\|e\\|y\\| | https://www.monumentvalleygame.com/ | 200 | https://www.monumentvalleygame.com/ | HTTP response, content and product functionality not verified |
| 33 | \\|T\\|o\\|w\\|n\\|s\\|c\\|a\\|p\\|e\\|r\\| | https://www.townscapergame.com/ | 200 | https://www.townscapergame.com/ | HTTP response, content and product functionality not verified |
| 34 | \\|R\\|o\\|o\\|m\\|s\\| | https://rooms.xyz/ | 200 | https://rooms.xyz/ | HTTP response, content and product functionality not verified |
| 35 | \\|N\\|o\\|t\\|i\\|o\\|n\\| | https://notion.so/ | 200 | https://www.notion.com/ | HTTP response, content and product functionality not verified |
| 36 | \\|C\\|r\\|a\\|f\\|t\\| | https://www.craft.do/ | 200 | https://www.craft.do/ | HTTP response, content and product functionality not verified |
| 37 | \\|R\\|e\\|a\\|d\\|w\\|i\\|s\\|e\\| \\|R\\|e\\|a\\|d\\|e\\|r\\| | https://readwise.io/read | 200 | https://readwise.io/read | HTTP response, content and product functionality not verified |
| 38 | \\|G\\|o\\|o\\|d\\|n\\|o\\|t\\|e\\|s\\| | https://www.goodnotes.com/ | 200 | https://www.goodnotes.com/ | HTTP response, content and product functionality not verified |
| 39 | \\|Q\\|u\\|i\\|z\\|l\\|e\\|t\\| | https://quizlet.com/ | 200 | https://quizlet.com/ | HTTP response, content and product functionality not verified |
| 40 | \\|K\\|a\\|h\\|o\\|o\\|t\\| | https://kahoot.com/ | 200 | https://kahoot.com/ | HTTP response, content and product functionality not verified |
| 41 | \\|W\\|a\\|y\\|g\\|r\\|o\\|u\\|n\\|d\\| | https://wayground.com/ | 200 | https://wayground.com/ | HTTP response, content and product functionality not verified |
| 42 | \\|M\\|o\\|o\\|d\\|l\\|e\\| | https://moodle.org/ | 403 | https://moodle.org/ | Access refused to test client |
| 43 | \\|P\\|e\\|r\\|p\\|l\\|e\\|x\\|i\\|t\\|y\\| | https://www.perplexity.ai/ | 403 | https://www.perplexity.ai/ | Access refused to test client |
| 44 | \\|C\\|h\\|a\\|t\\|G\\|P\\|T\\| | https://chatgpt.com/ | 200 | https://chatgpt.com/ | HTTP response, content and product functionality not verified |
| 45 | \\|C\\|a\\|l\\|m\\| | https://www.calm.com/ | 200 | https://www.calm.com/ | HTTP response, content and product functionality not verified |
| 46 | \\|S\\|t\\|o\\|i\\|c\\| | https://www.getstoic.com/ | 200 | https://www.getstoic.com/ | HTTP response, content and product functionality not verified |
| 47 | \\|A\\|r\\|c\\| | https://arc.net/ | 200 | https://arc.net/ | HTTP response, content and product functionality not verified |
| 48 | \\|R\\|a\\|y\\|c\\|a\\|s\\|t\\| | https://www.raycast.com/ | 200 | https://www.raycast.com/ | HTTP response, content and product functionality not verified |
| 49 | \\|M\\|i\\|m\\|o\\| | https://mimo.org/ | 200 | https://mimo.org/ | HTTP response, content and product functionality not verified |
| 50 | \\|F\\|i\\|g\\|m\\|a\\| | https://www.figma.com/ | 200 | https://www.figma.com/ | HTTP response, content and product functionality not verified |
| 51 | \\|L\\|o\\|t\\|t\\|i\\|e\\|F\\|i\\|l\\|e\\|s\\| | https://lottiefiles.com/ | 200 | https://lottiefiles.com/ | HTTP response, content and product functionality not verified |
| 52 | \\|H\\|a\\|b\\|i\\|t\\|i\\|c\\|a\\| | https://habitica.com/ | 200 | https://habitica.com/ | HTTP response, content and product functionality not verified |
| 53 | \\|F\\|o\\|c\\|u\\|s\\| \\|T\\|o\\|-\\|D\\|o\\| | https://www.focustodo.cn/ | 200 | https://www.focustodo.cn/ | HTTP response, content and product functionality not verified |
| 54 | \\|T\\|o\\|d\\|o\\|i\\|s\\|t\\| | https://todoist.com/ | 200 | https://www.todoist.com/ | HTTP response, content and product functionality not verified |
| 55 | \\|h\\|t\\|t\\|p\\|s\\|:\\|/\\|/\\|m\\|o\\|b\\|b\\|i\\|n\\|.\\|c\\|o\\|m\\|/\\| | https://mobbin.com/ | 200 | https://mobbin.com/ | HTTP response, content and product functionality not verified |
| 56 | \\|h\\|t\\|t\\|p\\|s\\|:\\|/\\|/\\|w\\|w\\|w\\|.\\|a\\|w\\|w\\|w\\|a\\|r\\|d\\|s\\|.\\|c\\|o\\|m\\|/\\| | https://www.awwwards.com/ | 200 | https://www.awwwards.com/ | HTTP response, content and product functionality not verified |
| 57 | \\|h\\|t\\|t\\|p\\|s\\|:\\|/\\|/\\|r\\|e\\|f\\|e\\|r\\|o\\|.\\|d\\|e\\|s\\|i\\|g\\|n\\|/\\| | https://refero.design/ | 200 | https://refero.design/ | HTTP response, content and product functionality not verified |
| 58 | \\|h\\|t\\|t\\|p\\|s\\|:\\|/\\|/\\|g\\|o\\|d\\|l\\|y\\|.\\|w\\|e\\|b\\|s\\|i\\|t\\|e\\|/\\| | https://godly.website/ | 200 | https://recent.design/?ref=godly | HTTP response, content and product functionality not verified |
| 59 | \\|h\\|t\\|t\\|p\\|s\\|:\\|/\\|/\\|l\\|a\\|n\\|d\\|-\\|b\\|o\\|o\\|k\\|.\\|c\\|o\\|m\\|/\\| | https://land-book.com/ | 200 | https://land-book.com/ | HTTP response, content and product functionality not verified |
| 60 | \\|h\\|t\\|t\\|p\\|s\\|:\\|/\\|/\\|d\\|r\\|i\\|b\\|b\\|b\\|l\\|e\\|.\\|c\\|o\\|m\\|/\\| | https://dribbble.com/ | 202 | https://dribbble.com/ | Accepted; actual content not verified |
| 61 | \\|h\\|t\\|t\\|p\\|s\\|:\\|/\\|/\\|w\\|w\\|w\\|.\\|b\\|e\\|h\\|a\\|n\\|c\\|e\\|.\\|n\\|e\\|t\\|/\\| | https://www.behance.net/ | 403 | https://www.behance.net/ | Access refused to test client |
| 62 | \\|h\\|t\\|t\\|p\\|s\\|:\\|/\\|/\\|u\\|i\\|.\\|a\\|c\\|e\\|t\\|e\\|r\\|n\\|i\\|t\\|y\\|.\\|c\\|o\\|m\\|/\\| | https://ui.aceternity.com/ | 200 | https://ui.aceternity.com/ | HTTP response, content and product functionality not verified |
| 63 | \\|h\\|t\\|t\\|p\\|s\\|:\\|/\\|/\\|m\\|a\\|g\\|i\\|c\\|u\\|i\\|.\\|d\\|e\\|s\\|i\\|g\\|n\\|/\\| | https://magicui.design/ | 200 | https://magicui.design/ | HTTP response, content and product functionality not verified |
| 64 | \\|h\\|t\\|t\\|p\\|s\\|:\\|/\\|/\\|2\\|1\\|s\\|t\\|.\\|d\\|e\\|v\\|/\\| | https://21st.dev/ | 200 | https://21st.dev/ | HTTP response, content and product functionality not verified |

## Additional rights evidence

### Structured

- Official source: https://strct.app/tos.
- Evidence method: official homepage footer + direct HTTP GET.
- Finding: Official structured.app homepage links Terms of Service to strct.app/tos; direct GET returns 200 and redirects to the Structured Notion terms page, but its legal text was not available in the non-interactive response. Exact IP reuse rights remain unverified.
- Status: partial_official_evidence.

### LifeAt

- Official source: https://lifeat.io/terms.
- Evidence method: direct HTTP GET, text unavailable.
- Finding: The production terms URL returned HTTP 200 but did not expose substantive terms text to the non-interactive HTTP client. Older v1 page likewise insufficient. IP reuse permissions remain unresolved.
- Status: unresolved.

### Quizlet

- Official source: https://quizlet.com/tos.
- Evidence method: direct HTTP GET terms.
- Finding: Production terms retrieved HTTP 200. Premium content access is limited to personal educational use; redistribution and sharing of that content are restricted, and user submissions must respect third-party rights.
- Status: official_terms_or_rights_evidence_reviewed.

### Calm

- Official source: https://www.calm.com/terms.
- Evidence method: direct HTTP GET production terms.
- Finding: Production Calm terms retrieved with HTTP 200. Calm and licensors retain rights in service and media; license is limited to personal non-commercial use absent written permission. Other jurisdiction-specific terms may apply.
- Status: official_terms_or_rights_evidence_reviewed.

### https://godly.website/

- Official source: https://recent.design/info.
- Evidence method: direct HTTP GET redirect and official Recent information page.
- Finding: Direct GET of godly.website redirects to recent.design/?ref=godly with HTTP 200; Recent's official info says it takes the place of Godly. Original catalog reference preserved; new canonical URL recorded. Reuse terms still unresolved.
- Status: unresolved.

### https://land-book.com/

- Official source: https://land-book.com/terms-of-service.
- Evidence method: direct HTTP GET terms.
- Finding: Production terms retrieved HTTP 200. Original creators retain submitted rights; Landbook claims its own brand and database rights and requires written consent for specified machine learning, AI training and commercial reuse.
- Status: official_terms_or_rights_evidence_reviewed.


## Further direct rights checks

### Apple Fitness+

- Source: https://www.apple.com/legal/internet-services/itunes/us/terms.html (direct GET HTTP 200).
- Finding: US Apple Media Services terms reserve Apple/licensor content and technology rights and limit service materials to personal, noncommercial use except as allowed by the agreement. Fitness+ may have additional regional and product-specific terms.

### Brilliant

- Source: https://brilliant.org/terms-of-use/ (direct GET HTTP 200).
- Finding: Terms reserve site materials and design elements; copying and distribution require written authorization except as otherwise permitted, and downloaded software is limited to personal noncommercial use under stated terms.

### Labster

- Source: https://www.labster.com/terms-of-service-and-use (direct GET HTTP 200).
- Finding: Terms reserve rights in simulations and other service materials except express licenses; user/instructor content and third-party software can have different rights.

### Forest

- Source: https://forestapp.cc/terms/ (direct GET HTTP 200).
- Finding: Terms address user-content infringement and copyright complaints. No permission to reuse app graphics or branding identified.

### Goodnotes

- Source: https://www.goodnotes.com/terms-and-conditions (direct GET HTTP 200).
- Finding: Terms address user-content ownership and an Apple-platform application license subject to App Store rules; templates and third-party material require separate review.

### Kahoot

- Source: https://trust.kahoot.com/terms-and-conditions/ (direct GET HTTP 200).
- Finding: Terms distinguish user content and creator marketplace content, retaining rights with users while licensing certain uses to Kahoot. Those provisions do not grant ASCEND a blanket right to copy.

### ChatGPT

- Source: https://openai.com/policies/terms-of-use/ (direct GET HTTP 200).
- Finding: OpenAI terms reserve ownership of the services to OpenAI and affiliates; separate output and branding terms do not automatically license the interface.

### https://dribbble.com/

- Source: https://dribbble.com/terms (direct GET HTTP 200).
- Finding: Terms distinguish user content, designer pre-existing IP and deliverables under specific project agreements. General browsing is not a blanket license for displayed work.

### https://www.behance.net/

- Source: https://help.behance.net/hc/en-us/articles/204485044-Guide-Copyright-And-Posting-Content-On-Behance (direct GET HTTP 200).
- Finding: Official copyright guidance covers rights in work posted by creators. Assess the individual creator's explicit license or obtain permission.

## Legal-link corrections and limits

- Finch: the prior guessed legal path https://finchcare.com/terms returned HTTP 404. The official homepage points to https://befinch.notion.site/Finch-Care-PBC-Terms-of-Service-710ffd2b56ce4bc8ac8063461a3bb96e; its terms text was subsequently reviewed in the live browser; see Live browser terms review.
- RemNote: https://www.remnote.com/terms and the homepage-linked https://www.remnote.com/terms_of_service returned HTTP 404 to this client. [Official content guidance](https://help.remnote.com/en/articles/8766549-can-i-sell-content-i-ve-created-in-remnote) was available but is not equivalent to the full service terms. Do not infer asset permissions.
- Arc: https://arc.net/terms returned HTTP 404 to this client; the prior terms endpoint redirected to Arc's homepage in earlier retrieval. Arc remains a historical reference.
- Structured: its official homepage points to https://strct.app/tos, which returned HTTP 200 after redirecting to a Notion page. The legal text was subsequently reviewed in the live browser; see Live browser terms review.
- LifeAt: its homepage confirms https://lifeat.io/terms as its terms link, but the GET returned no substantive terms text. Do not confuse a 200 response with a rights review.

## Additional official terms review

### Duolingo

- Official source: https://ios-api-cf.duolingo.com/terms
- Evidence method: official indexed terms excerpt; full direct rendering unavailable.
- Finding: Indexed terms identify designs, graphics, images, software and audio as Duolingo/licensor property and do not grant general rights to reproduce trademarks or logos. Verify current terms and exact asset before use.
- Classification: official_terms_or_rights_evidence_reviewed.

### NotebookLM

- Official source: https://support.google.com/gemininotebook/answer/17004255?hl=en
- Evidence method: official product-specific terms and copyright help, retrieved.
- Finding: Google's Gemini Notebook help identifies applicable terms by account and says copyrighted material must not be shared without required rights. Product-generated output ownership and third-party source rights must be assessed separately; this is not a UI asset license.
- Classification: official_terms_or_rights_evidence_reviewed.

### Khanmigo

- Official source: https://de.khanacademy.org/about/docs/khan-academy-terms-of-service?continue=%2Fv%2Fusing-the-quadratic-formula
- Evidence method: official indexed Khan Academy terms; rendering limited.
- Finding: Indexed Khan Academy terms restrict downloading or distributing licensed educational content unless alternate terms apply and prohibit commercial exploitation absent prior written agreement. Individual content and Khanmigo-specific terms must be checked.
- Classification: official_terms_or_rights_evidence_reviewed.

### visionOS

- Official source: https://developer.apple.com/support/downloads/terms/apple-design-resources/Apple-Design-Resources-License-20230621-English.pdf
- Evidence method: official Apple Design Resources license PDF dated 2023, directly retrieved.
- Finding: This specific license limits covered Apple Design Resources to creating UI mockups for software running only on named Apple operating systems including visionOS. It is not permission to use those assets in ASCEND's web product. Verify current applicable license and exact resource.
- Classification: scoped_license_identified.

### Notion

- Official source: https://www.notion.com/help/template-gallery-guidelines-and-terms
- Evidence method: official Notion Marketplace guidelines and terms, retrieved.
- Finding: Creators retain rights in their template user content; Notion retains service functionality rights. Marketplace/template terms do not grant blanket rights to copy Notion's interface or any individual template.
- Classification: official_terms_or_rights_evidence_reviewed.

### Craft

- Official source: https://www.craft.do/terms
- Evidence method: official indexed terms excerpt; direct response requires JavaScript.
- Finding: Indexed Craft terms reserve service and non-user content rights to Craft. The full live terms could not be rendered by the retrieval tool, so confirm current wording and any specific resource license before reuse.
- Classification: official_terms_or_rights_evidence_reviewed.

### Perplexity

- Official source: https://www.perplexity.ai/en-GB/hub/legal/terms-of-service
- Evidence method: official terms retrieved by web service; direct automated GET received 403.
- Finding: Terms grant limited access/display rights and restrict copying and use of service marks or images, subject to stated exceptions, law and written permission. Do not assume rights to reproduce the interface or output from third parties.
- Classification: official_terms_or_rights_evidence_reviewed.

### Mimo

- Official source: https://mimo.org/terms
- Evidence method: official terms directly retrieved, section 3.
- Finding: Terms reserve service learning material, designs, graphics and software to Mimo or licensors; copying and distributing material beyond the stated service-use license requires prior written consent. Marks are separately reserved.
- Classification: official_terms_or_rights_evidence_reviewed.


## Live browser terms review

### Finch

- Official source: https://befinch.notion.site/Finch-Care-PBC-Terms-of-Service-710ffd2b56ce4bc8ac8063461a3bb96e
- Evidence: live browser render of official terms, last updated 2025-10-29.
- Finding: Terms provide a limited personal-use mobile-app license, reserve rights in software and service content, and require express authorization to copy service content or use company trademarks. User content is addressed separately.

### Structured

- Official source: https://structured-app.notion.site/Terms-and-Conditions-of-the-Structured-App-9febd49e64e747ecbc158758e80b9803?pvs=4
- Evidence: live browser render of terms linked from official structured.app, effective 2024-05-14.
- Finding: Section 2.4 grants a personal, limited, non-exclusive, non-transferable license to install and use the app as permitted, reserves further usage rights and does not transfer ownership. English page identifies itself as a translation; consult original German and current terms for authoritative interpretation.

LifeAt's terms navigation returned HTTP 429 in the cloud browser; its terms remain unresolved. No access control or challenge was bypassed.

## Rights review status

- official_terms_or_rights_evidence_reviewed: 50
- partial_official_evidence: 3
- scoped_license_identified: 9
- unresolved: 2

Partial and unresolved categories identify evidence gaps; see the registry for each reference. The categories do not grant permission to copy an interface, trademark, screenshot, media, code or user content. Source terms can change; verify the exact rights and version of any asset before reuse. Original ASCEND design only. No implicit authorization to ingest material into an AI pipeline.

Remaining: resolve each partial entry's specific asset rights and the two unresolved rights assessments (LifeAt and Godly/Recent); verify whether later Structured terms apply and consult the original German text as needed. Review 403 and 202 results in a normal browser where appropriate, without bypassing restrictions; verify behavior beyond the HTTP response. This audit does not certify legal compliance or paid/free plan availability.

The earlier [retrieval audit](SOURCE_AUDIT_2026-12-26.md) and [follow-up](SOURCE_AUDIT_FOLLOWUP_2026-12-26.md) are preserved as historical snapshots; this report supersedes their incomplete HTTP testing status.
