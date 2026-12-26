# ASCEND Inspiration Library — direct HTTP and rights audit

Review date: 2026-12-26. Scope: 54 products + 10 design sources. An unauthenticated Python urllib HTTP GET was issued for each of the 64 original URLs, with an 18-second per-request timeout, a proxy, 8 concurrent workers, and a generic ASCEND audit user agent. Redirects were followed and the final URL and status recorded. Only response headers were required for the 64 landing-page checks. A 200 does not prove the page or its full content is usable, licensed, or accessible in every geography/session. A 403 may be an automated-client restriction. A 202 requires further interpretation. No attempt to bypass access controls was made.

Results: 60 HTTP 200, one HTTP 202 (Dribbble), three HTTP 403 (Moodle, Perplexity and Behance). All 64 requests produced an HTTP response. Reference names, original URLs and prior evidence remain in the registry. The historical Godly URL redirects to Recent; Recent's [official information page](https://recent.design/info) identifies it as succeeding Godly, so the catalog now points to https://recent.design/ while retaining the original URL.

| # | Reference | Original requested URL | GET status | Final URL | Interpretation |
|---|---|---|---:|---|---|
| 1 | Headspace | https://www.headspace.com/ | 200 | https://www.headspace.com/ | HTTP response; page functionality not verified |
| 2 | Endel | https://endel.io/ | 200 | https://endel.io/ | HTTP response; page functionality not verified |
| 3 | Apple Fitness+ | https://www.apple.com/apple-fitness-plus/ | 200 | https://www.apple.com/apple-fitness-plus/ | HTTP response; page functionality not verified |
| 4 | Things 3 | https://culturedcode.com/things/ | 200 | https://culturedcode.com/things/ | HTTP response; page functionality not verified |
| 5 | Linear | https://linear.app/ | 200 | https://linear.app/ | HTTP response; page functionality not verified |
| 6 | Finch | https://finchcare.com/ | 200 | https://finchcare.com/ | HTTP response; page functionality not verified |
| 7 | Brilliant | https://brilliant.org/ | 200 | https://brilliant.org/ | HTTP response; page functionality not verified |
| 8 | Labster | https://www.labster.com/ | 200 | https://www.labster.com/ | HTTP response; page functionality not verified |
| 9 | PhET | https://phet.colorado.edu/ | 200 | https://phet.colorado.edu/ | HTTP response; page functionality not verified |
| 10 | Cisco Packet Tracer | https://www.netacad.com/ | 200 | https://www.netacad.com/ | HTTP response; page functionality not verified |
| 11 | Duolingo | https://www.duolingo.com/ | 200 | https://www.duolingo.com/ | HTTP response; page functionality not verified |
| 12 | Complete Anatomy | https://3d4medical.com/ | 200 | https://3d4medical.com/ | HTTP response; page functionality not verified |
| 13 | NotebookLM | https://notebooklm.google.com/ | 200 | https://notebook.google.com/ | HTTP response; page functionality not verified |
| 14 | StudyFetch | https://www.studyfetch.com/ | 200 | https://www.studyfetch.com/ | HTTP response; page functionality not verified |
| 15 | RemNote | https://www.remnote.com/ | 200 | https://www.remnote.com/ | HTTP response; page functionality not verified |
| 16 | Gizmo | https://gizmo.ai/ | 200 | https://gizmo.ai/ | HTTP response; page functionality not verified |
| 17 | Knowt | https://knowt.com/ | 200 | https://knowt.com/ | HTTP response; page functionality not verified |
| 18 | Khanmigo | https://www.khanacademy.org/khan-labs | 200 | https://www.khanacademy.org/khan-labs | HTTP response; page functionality not verified |
| 19 | Obsidian | https://obsidian.md/ | 200 | https://obsidian.md/ | HTTP response; page functionality not verified |
| 20 | Heptabase | https://heptabase.com/ | 200 | https://heptabase.com/ | HTTP response; page functionality not verified |
| 21 | Muse | https://museapp.com/ | 200 | https://allume.com/ | HTTP response; page functionality not verified |
| 22 | Milanote | https://milanote.com/ | 200 | https://milanote.com/ | HTTP response; page functionality not verified |
| 23 | Anki | https://apps.ankiweb.net/ | 200 | https://apps.ankiweb.net/ | HTTP response; page functionality not verified |
| 24 | Structured | https://structured.app/ | 200 | https://structured.app/ | HTTP response; page functionality not verified |
| 25 | Sunsama | https://www.sunsama.com/ | 200 | https://www.sunsama.com/ | HTTP response; page functionality not verified |
| 26 | Forest | https://www.forestapp.cc/ | 200 | https://www.forestapp.cc/ | HTTP response; page functionality not verified |
| 27 | Motion (planner) | https://www.usemotion.com/ | 200 | https://www.usemotion.com/ | HTTP response; page functionality not verified |
| 28 | LifeAt | https://lifeat.io/ | 200 | https://lifeat.io/ | HTTP response; page functionality not verified |
| 29 | visionOS | https://developer.apple.com/visionos/ | 200 | https://developer.apple.com/visionos/ | HTTP response; page functionality not verified |
| 30 | Spline | https://spline.design/ | 200 | https://spline.design/ | HTTP response; page functionality not verified |
| 31 | Rive | https://rive.app/ | 200 | https://rive.app/ | HTTP response; page functionality not verified |
| 32 | Monument Valley | https://www.monumentvalleygame.com/ | 200 | https://www.monumentvalleygame.com/ | HTTP response; page functionality not verified |
| 33 | Townscaper | https://www.townscapergame.com/ | 200 | https://www.townscapergame.com/ | HTTP response; page functionality not verified |
| 34 | Rooms | https://rooms.xyz/ | 200 | https://rooms.xyz/ | HTTP response; page functionality not verified |
| 35 | Notion | https://notion.so/ | 200 | https://www.notion.com/ | HTTP response; page functionality not verified |
| 36 | Craft | https://www.craft.do/ | 200 | https://www.craft.do/ | HTTP response; page functionality not verified |
| 37 | Readwise Reader | https://readwise.io/read | 200 | https://readwise.io/read | HTTP response; page functionality not verified |
| 38 | Goodnotes | https://www.goodnotes.com/ | 200 | https://www.goodnotes.com/ | HTTP response; page functionality not verified |
| 39 | Quizlet | https://quizlet.com/ | 200 | https://quizlet.com/ | HTTP response; page functionality not verified |
| 40 | Kahoot | https://kahoot.com/ | 200 | https://kahoot.com/ | HTTP response; page functionality not verified |
| 41 | Wayground | https://wayground.com/ | 200 | https://wayground.com/ | HTTP response; page functionality not verified |
| 42 | Moodle | https://moodle.org/ | 403 | https://moodle.org/ | Access refused to test client |
| 43 | Perplexity | https://www.perplexity.ai/ | 403 | https://www.perplexity.ai/ | Access refused to test client |
| 44 | ChatGPT | https://chatgpt.com/ | 200 | https://chatgpt.com/ | HTTP response; page functionality not verified |
| 45 | Calm | https://www.calm.com/ | 200 | https://www.calm.com/ | HTTP response; page functionality not verified |
| 46 | Stoic | https://www.getstoic.com/ | 200 | https://www.getstoic.com/ | HTTP response; page functionality not verified |
| 47 | Arc | https://arc.net/ | 200 | https://arc.net/ | HTTP response; page functionality not verified |
| 48 | Raycast | https://www.raycast.com/ | 200 | https://www.raycast.com/ | HTTP response; page functionality not verified |
| 49 | Mimo | https://mimo.org/ | 200 | https://mimo.org/ | HTTP response; page functionality not verified |
| 50 | Figma | https://www.figma.com/ | 200 | https://www.figma.com/ | HTTP response; page functionality not verified |
| 51 | LottieFiles | https://lottiefiles.com/ | 200 | https://lottiefiles.com/ | HTTP response; page functionality not verified |
| 52 | Habitica | https://habitica.com/ | 200 | https://habitica.com/ | HTTP response; page functionality not verified |
| 53 | Focus To-Do | https://www.focustodo.cn/ | 200 | https://www.focustodo.cn/ | HTTP response; page functionality not verified |
| 54 | Todoist | https://todoist.com/ | 200 | https://www.todoist.com/ | HTTP response; page functionality not verified |
| 55 | https://mobbin.com/ | https://mobbin.com/ | 200 | https://mobbin.com/ | HTTP response; page functionality not verified |
| 56 | https://www.awwwards.com/ | https://www.awwwards.com/ | 200 | https://www.awwwards.com/ | HTTP response; page functionality not verified |
| 57 | https://refero.design/ | https://refero.design/ | 200 | https://refero.design/ | HTTP response; page functionality not verified |
| 58 | https://godly.website/ | https://godly.website/ | 200 | https://recent.design/?ref=godly | HTTP response; page functionality not verified |
| 59 | https://land-book.com/ | https://land-book.com/ | 200 | https://land-book.com/ | HTTP response; page functionality not verified |
| 60 | https://dribbble.com/ | https://dribbble.com/ | 202 | https://dribbble.com/ | Accepted; actual content not verified |
| 61 | https://www.behance.net/ | https://www.behance.net/ | 403 | https://www.behance.net/ | Access refused to test client |
| 62 | https://ui.aceternity.com/ | https://ui.aceternity.com/ | 200 | https://ui.aceternity.com/ | HTTP response; page functionality not verified |
| 63 | https://magicui.design/ | https://magicui.design/ | 200 | https://magicui.design/ | HTTP response; page functionality not verified |
| 64 | https://21st.dev/ | https://21st.dev/ | 200 | https://21st.dev/ | HTTP response; page functionality not verified |

## Additional rights evidence

### Structured — initial non-interactive finding

- Official source: https://strct.app/tos.
- Evidence method: official homepage footer + direct HTTP GET.
- Finding: Official structured.app homepage links Terms of Service to strct.app/tos; direct GET returns 200 and redirects to the Structured Notion terms page, but its legal text was not available in the non-interactive response. Exact IP reuse rights remain unverified.
- Status at that step: partial_official_evidence; superseded by the live browser review below.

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

## Final outstanding-reference review

### Arc — historical official evidence

- Source: https://start.arc.net/terms-of-use — official indexed terms effective 2023-03-16; the live URL redirects to Arc's farewell page.
- Finding: Indexed terms require users to respect copyright notices and obtain the owner's permission for use of content owned by others, subject to their stated terms. The old terms' current applicability is not verified. Arc remains a historical inspiration reference, not a dependency.

### RemNote — partial

- Official source: https://help.remnote.com/en/articles/8766549-can-i-sell-content-i-ve-created-in-remnote
- Finding: Official help discusses publicly shared user-generated content and copyright complaints. Earlier service terms paths returned HTTP 404. Full service terms and permissions to reuse platform assets remain unverified. The RemNote forum terms apply to the forum only and are not a substitute.

### Focus To-Do — partial

- Official sources: https://apps.apple.com/eg/app/focus-to-do-focus-timer-tasks/id966057213 and https://www.focustodo.cn/privacy
- Finding: App Store listing identifies the developer and notes the Pomodoro trademark owner. The privacy policy is not a content reuse license. Developer service and asset terms remain unverified.

### LifeAt and Recent (formerly Godly) — unresolved

- LifeAt's official terms URL https://lifeat.io/terms did not yield substantive terms in the direct GET and the prior cloud-browser navigation returned HTTP 429. No access controls or rate limits were bypassed.
- The official Recent info page https://recent.design/info confirms the successor identity, but no authoritative license for its gallery or displayed assets was located.
- For both, do not copy or ingest gallery images, branding, media or designs unless rights are independently established.

## Outstanding items — concrete resolution paths

Prepared [provider inquiry drafts](RIGHTS_INQUIRY_DRAFTS.md) identify exact remaining questions and verified contact channels where available. Nothing has been sent. Apple's [Standard EULA](https://www.apple.com/legal/internet-services/itunes/dev/stdeula/) applies conditionally when no custom EULA is provided; its applicability to Focus To-Do and any individual asset reuse are not established.

These entries remain reference-only. No permission requests were sent, and no screenshot, asset or proprietary interface reuse is authorized by this record.

| Reference | Evidence found | What is still needed | Next verification source |
|---|---|---|---|
| RemNote | Official help describes rights surrounding content shared publicly; service terms routes returned HTTP 404. | Obtain the current service terms and confirm permissions for the exact UI or material, distinct from permissions for a user's own notes. | [Official help](https://help.remnote.com/en/articles/8766549-can-i-sell-content-i-ve-created-in-remnote), which gives a support contact. |
| Focus To-Do | The [App Store listing](https://apps.apple.com/eg/app/focus-to-do-focus-timer-tasks/id966057213) identifies Shenzhen Tomato Software Technology Co., Ltd. as developer and states copyright © 2015 SuperElement Inc.; it separately identifies the Pomodoro trademark owner. | Obtain developer terms and permission for any exact item; app-store listing and privacy policy do not provide a blanket reuse grant. | [Developer contact](https://www.focustodo.cn/contact-us). |
| LifeAt | Official terms link returned HTTP 200 without substantive text to the non-interactive client; prior cloud-browser navigation returned HTTP 429. | Obtain the actual currently applicable terms through an authorized normal access route or directly from the provider; do not circumvent access restrictions. | https://lifeat.io/terms |
| Recent (formerly Godly) | Official Recent page identifies its role as successor to Godly. | Obtain gallery terms and individual creator rights for any specific resource; the identity/redirect alone does not convey reuse rights. | https://recent.design/info and the original creator's own asset page. |

## Review closure — accepted exceptions

The owner requested proceeding without waiting for provider responses. This review is complete within that scope, with four documented exceptions: RemNote and Focus To-Do remain partial; LifeAt and Recent remain unresolved. These are evidence limitations, not rights clearances. The four references remain reference-only, and their assets must not be copied or incorporated without separately verified rights. Inquiry drafts are preserved as historical unsent material; no outreach is pending as a prerequisite to closing this review. The 202 and 403 results remain recorded as client-specific HTTP outcomes; they do not prove a site is broken or its functionality works.

## Rights review status

- official_terms_or_rights_evidence_reviewed: 51
- partial_official_evidence: 2
- scoped_license_identified: 9
- unresolved: 2

Partial and unresolved categories identify evidence gaps; see the registry for each reference. The categories do not grant permission to copy an interface, trademark, screenshot, media, code or user content. Source terms can change; verify the exact rights and version of any asset before reuse. Original ASCEND design only. No implicit authorization to ingest material into an AI pipeline.

If a specific asset is proposed for reuse later, first verify its current license, rights holder and intended use; no such reuse is approved here. The owner chose not to wait for providers to resolve the four gaps. The 202 and 403 responses and Structured terms version remain limitations, not release clearances. This audit does not certify legal compliance or paid/free plan availability.

The earlier [retrieval audit](SOURCE_AUDIT_2026-12-26.md) and [follow-up](SOURCE_AUDIT_FOLLOWUP_2026-12-26.md) are preserved as historical snapshots; this report supersedes their incomplete HTTP testing status.
