# Investment Memo: Poly

**Batch:** S22 | **Founded:** 2022 | **Team:** 3 | **Location:** San Francisco, CA
**Tagline:** Intelligent Personal Cloud Storage

---

## 1. Industry Reality and Underlying Pain

Personal file storage and retrieval is a problem that looks solved but is not. The major cloud storage incumbents -- Dropbox, Google Drive, iCloud, OneDrive -- have achieved near-universal adoption for their core function of making files accessible across devices. But the fundamental experience of finding and interacting with those files has not materially improved since the folder-and-filename paradigm was established in the 1980s. You navigate directories, you remember approximately where you saved something, you search by filename, and you scroll through lists or grids of thumbnails hoping to recognize what you need.

This works adequately when file volumes are small and recent. It breaks down when files number in the tens of thousands, when they are old enough that filenames are not memorable, when they are images or videos without descriptive metadata, or when what you are looking for is something conceptual ("the contract from last year that had the liability cap language") rather than something nameable ("contract_v3_final_FINAL.docx").

The average knowledge worker now generates and accumulates files across multiple devices, multiple cloud services, and multiple applications -- Google Drive for work documents, iCloud Photos for phone camera rolls, Dropbox for shared project folders, local Downloads folders for everything else. This fragmentation creates retrieval failures daily: people cannot find things they know they have, and cannot search across the full corpus of their files with any semantic intelligence.

For creative professionals, researchers, writers, students, and anyone who works with large media libraries, the problem is acute. A photographer with 50,000 images cannot search "photos of the dog at the beach in summer" and get meaningful results in Lightroom or Google Photos for files that have not been manually tagged. A researcher with 2,000 PDFs has no good way to ask "which papers did I save that discuss the effect of interest rates on emerging market capital flows."

---

## 2. Why This Problem Deserves a Company Now

Multimodal AI has made semantic search across heterogeneous file types commercially viable for the first time. Images, videos, PDFs, audio files, documents, and code can all be embedded into a shared vector space where natural language queries retrieve semantically relevant results -- not just filename matches or exact text search.

The consumer AI moment of 2022-2024 has also shifted user expectations. People who use ChatGPT conversationally have updated their mental model of what software can understand. The idea of talking to your files -- "find me the invoice from the contractor who did the bathroom renovation" -- no longer seems like science fiction. The expectation gap between what current file systems deliver and what users now understand to be technically possible creates a window for a new product.

Poly is positioned at exactly this intersection: a cloud file system rebuilt from the ground up with AI search as the primary interface, not an afterthought bolted onto a legacy directory structure. TechCrunch coverage (November 2025) confirms the company has evolved from an earlier product form to this current positioning.

---

## 3. What Customers Did Before

Before Poly, users with large personal file collections managed search and retrieval through:

- **Native OS search (macOS Spotlight, Windows Search)**: Fast for exact filename matches and recent files, useless for semantic or conceptual queries. No cross-cloud capability.
- **Google Drive / Dropbox search**: Text-based search of document content and filenames. Google has begun adding AI features but primarily within Google's own ecosystem.
- **Apple Photos / Google Photos**: Strong AI search within photo libraries specifically, but siloed from documents, downloads, and other file types.
- **Manual folder organization**: The dominant strategy -- people invest significant time in building and maintaining folder hierarchies that collapse under scale and across multiple devices.
- **Browser history / recent documents**: Proxy retrieval -- finding a file by retracing the steps that led to it rather than searching for the content itself.
- **Dedicated document search tools (DEVONthink, Notion, Obsidian)**: Powerful for specific use cases but require significant setup and manual import; not a native file system replacement.

None of these solutions address the core problem: a single, fast, intelligent interface for a person's entire file universe that understands what they are looking for in natural language.

---

## 4. Product Mechanics

Poly is a cloud file storage platform with an AI-native search and interaction layer. Based on public descriptions, the product operates across four dimensions:

**Intelligent Search**: Multi-modal natural language search across all file types. A user can query "the presentation I made for the client pitch in Q3 last year" or "photos of my apartment before we repainted" and receive relevant results regardless of how the files are named or where they are stored.

**Chat Interface**: Beyond search, users can "chat about" their files with an AI layer -- asking questions of documents, requesting summaries of research papers, or exploring image content conversationally.

**Local Sync**: The platform syncs with the user's local file system (the description references a desktop application), meaning files remain accessible locally and changes sync to the cloud. This is a direct play on the Finder/File Explorer replacement positioning.

**Fast, Native-feeling Interface**: The product emphasizes a "lightning fast interface that feels just like native" -- a deliberate positioning against the sluggishness of web-based file managers. Performance is flagged as a first-class product value.

**Privacy-first**: The system is described as "privacy-first and secure," significant for users hesitant to upload sensitive personal or professional files to a cloud service where they might be used for model training.

The availability on both web and desktop suggests a hybrid architecture -- cloud hosting with local sync and a native desktop client rather than a purely web-based experience.

---

## 5. Key Wedge and Differentiation

The wedge is the quality of the search experience. If Poly's natural language search is materially better than Spotlight, Google Drive search, or OS-level AI features, it earns its way onto users' desktops by solving a real daily frustration. Every successful search for a file the user could not find elsewhere becomes a retention event.

Key differentiators:

1. **Multi-modal, cross-format search**: Searching across images, PDFs, videos, documents, and code in a unified interface is technically hard and creates a moat relative to single-format search tools.

2. **Full-corpus coverage**: Unlike Google Photos (photos only) or document intelligence tools (structured documents only), Poly's positioning is all files -- the complete personal data corpus.

3. **Privacy-first positioning**: As AI cloud tools proliferate, the concern about personal files being used to train models is non-trivial for consumers. A credible privacy commitment differentiates from Google Drive and iCloud, which have ambiguous data use policies for AI training.

4. **Finder/File Explorer replacement ambition**: The explicit positioning as a desktop OS-level replacement rather than another cloud sync service is a bold product vision. If achieved, it has the potential to become deeply embedded in the user's daily workflow.

5. **Founder research background**: Abhay Agarwal's background as an AI researcher (Microsoft Research, Stanford lecturer, Berkeley/Stanford training) means the core technical capability -- multimodal embedding, retrieval, search -- is being built by someone at the research frontier, not assembled from third-party APIs.

---

## 6. Customer Profile

**Early adopter profile:** Knowledge workers, researchers, writers, creators, and students who generate and accumulate large personal file libraries and have experienced repeated frustration with finding things they know they have saved.

**Power user profile:** Photographers, videographers, and designers with large media libraries; researchers and academics with extensive PDF and document collections; consultants and professionals who accumulate client work files over years.

**Buying trigger:** A specific painful retrieval failure -- "I spent two hours looking for that file and could not find it" -- is the most common conversion trigger for organizational and search tools.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. The likely model is:

**Freemium SaaS** with a free tier covering limited storage or search queries, and paid plans for additional storage capacity, advanced features (chat, deeper integrations), and higher query limits.

Comparable pricing in personal cloud storage: Dropbox Plus at $9.99/month for 2TB, iCloud+ at $2.99-$9.99/month. Poly would likely need to be positioned at a premium to these for early adopters willing to pay for the intelligence layer -- perhaps $10-20/month for a prosumer plan.

Storage costs are a meaningful COGS factor, and the AI inference layer for semantic search adds additional compute cost. Gross margins will be structurally lower than pure-software SaaS until scale drives storage unit economics down.

---

## 8. Competitive Landscape

**Google Drive + Gemini**: Google is actively integrating Gemini AI into Google Drive search and document interaction. As the incumbent with the largest installed base and first-party access to file content, this is the most serious long-term competitive threat.

**Apple Intelligence + iCloud**: Apple has integrated AI search and summarization features into iOS/macOS file and photo management. Privacy-focused positioning with deep OS integration.

**Microsoft 365 Copilot**: For enterprise users, Copilot integrates AI search and interaction across OneDrive, SharePoint, and email. Very strong for the enterprise segment but not targeted at personal/consumer use.

**Dropbox AI**: Dropbox has added AI-powered search and document summarization to its platform.

**Notion AI**: Strong for structured note-taking and knowledge management, but not a general file system replacement.

The competitive reality is that all major incumbents are adding AI to their existing storage products. The counterargument is that incumbents are adding AI features to legacy architectures, while Poly is building an AI-native file system from scratch -- the quality difference may matter enough to retain power users even as basic AI search becomes commoditized.

---

## 9. Expansion Path

**Team/collaborative storage**: Once a user's personal files are on Poly, the natural next step is shared folders and team storage -- particularly for small teams or households where file sharing and collaborative search would be valuable.

**Integrations**: Connecting Poly search across third-party storage (Google Drive, Dropbox, iCloud) without requiring migration would dramatically lower the adoption barrier.

**Developer API**: An API for developers to build apps on top of Poly's multimodal search capability -- similar to how Algolia serves as a search infrastructure layer for web applications -- could be a B2B2C business alongside the direct consumer product.

**Vertical depth**: Specific workflows for photographers (portfolio management, client delivery), researchers (paper management, citation tracking), or journalists could be premium tiers with domain-specific features.

**Enterprise deployment**: A company-level deployment where employee files, emails, and company documents are unified in a single searchable system is a higher-ACV, higher-complexity version of the same product.

---

## 10. What Is Missing from Public Data

- **The relaunch story**: TechCrunch covered a "relaunch" in November 2025. What was Poly before? What changed, and why? Understanding the pivot is critical for assessing whether the team has found product-market fit or is still searching.
- **User metrics**: Number of active users, storage under management, daily active usage patterns, and search query volume are all unknown.
- **Storage unit economics**: The cost of storing user files at scale versus the subscription revenue per user will determine whether this is a viable standalone business.
- **Search quality benchmarks**: How does Poly's retrieval quality compare to native OS search and Google Drive search on real-world queries?
- **Retention and churn**: File storage is sticky (migration cost is high once files are in), but if users are not actively using the AI search features, Poly may become just another cloud storage service without the premium that justifies its pricing.
- **Technical architecture for local sync**: Replacing Finder/File Explorer requires a stable, performant desktop application. The technical challenge of this is non-trivial for a team of 3.
- **AI inference cost at scale**: The compute cost of embedding and querying large personal file collections across millions of users is not trivial.

---

## 11. Founder Interview Questions

1. You relaunched Poly in late 2025 -- what was the original product, what did you learn from it, and what specifically changed in the relaunch? What made you confident the new direction was right?

2. Your tagline promises to "replace Finder / File Explorer on your desktop" -- how close is the current product to that vision, and what would it take technically and in terms of user behavior change to actually displace the OS-native file browser for a mainstream user?

3. With a team of 3, how are you balancing the technical demands of cloud infrastructure (storage, sync, security) with the AI layer (multimodal embedding, search, chat)? What is the division of focus?

4. The incumbents (Google, Apple, Dropbox, Microsoft) are all adding AI search to their existing storage products. Why will a user with files already in Google Drive or iCloud switch to Poly rather than wait for native AI features to improve?

5. Walk me through exactly what happens when a user types a natural language query -- what models are running, what latency is the user experiencing, and what is your cost per query at current scale?

6. "Privacy-first" is in your positioning -- what specifically does this mean in terms of how you handle files for AI processing? Are files used for training, and how do you communicate this to users in a verifiable way?

7. What is the typical user journey from sign-up to becoming an active daily user -- how long does it take, what is the activation event, and what percentage of sign-ups reach that activation milestone?

8. Storage economics are inherently challenging at consumer price points. What is your current gross margin on the storage + compute bundle, and at what scale does the business become economically healthy?

9. The "chat about your files" feature is compelling for documents, but how does it work for images and video -- can a user have a meaningful conversation about a photo library, and what are the limits of that capability today?

10. You have 6 open job postings relative to a current team of 3 -- that is a significant planned expansion. What roles are you prioritizing first, and what milestones need to be hit before you can afford to hire at that rate?
