# Aspect (F25) — VC Analyst Investment Memo

**YC Batch:** F25 | **Location:** New York City, NY | **Category:** Creative Tools, Media Storage, AI
**Team:** 3 | **Founded:** 2025 | **Website:** https://aspect.inc
**Data Confidence:** High — detailed website with feature pages, use case documentation, competitive comparisons, and enterprise positioning clearly articulated.

---

## Industry Reality and Underlying Pain

Creative media teams — whether at agencies, post-production houses, corporate communications departments, sports broadcasters, or real estate firms — share a common operational dysfunction that has persisted for years despite the availability of numerous specialized tools. The problem is tool sprawl: a typical media workflow requires file ingest from cameras, local-speed streaming to editing workstations, review and approval collaboration, external sharing and delivery, long-term archiving, and project management. Each of these functions has spawned its own category of software: WeTransfer for ad-hoc sharing, LucidLink or dedicated NAS systems for local-speed cloud streaming, Frame.io for review and approval, Dropbox or Google Drive for general storage, Glacier for archiving. Creative teams end up with 5-7 different subscriptions, multiple login credentials, duplicate file storage, and constant friction as files move between systems. A piece of footage might be transferred four times between ingest and final delivery, each transfer representing time, cost, and potential quality degradation.

The dysfunction is compounded by the file sizes involved. A single day of professional video production can generate hundreds of gigabytes of raw footage. Traditional cloud storage approaches require full file downloads before editing can begin — a 50GB media file takes hours to download, making cloud-only workflows unusable for professional video editors who work on local editing software like Adobe Premiere or DaVinci Resolve. This has forced teams to maintain expensive on-premises NAS infrastructure in parallel with cloud storage, doubling both costs and management burden.

## Why This Problem Deserves a Company Now

The founding team's background is directly relevant to timing: all three founders previously worked at the same unnamed post-production company, where Edison Chiu scaled infrastructure and AI to ingest and index 50TB+ per day, and Bright Xu built and managed the desktop and web clients. They experienced the tool fragmentation problem at production scale and built internal solutions to address it. The spin-out timing in 2025 reflects several converging trends: storage costs have continued declining, making cloud-first workflows economically viable at professional media volumes; LucidLink's success demonstrated appetite for local-speed cloud streaming in media workflows; Frame.io's acquisition by Adobe demonstrated the strategic value of media collaboration software; and AI capabilities for video indexing and search have crossed a usability threshold that enables genuinely useful "asset intelligence."

The F25 batch also suggests this company is in the first 12-18 months of operation and is still establishing initial customers, but the YC backing and clear market validation from adjacent companies provides strong foundation.

## What Customers Did Before

The specific tools named in Aspect's own competitive positioning reveal the exact alternatives: WeTransfer (file sharing), LucidLink (local-speed cloud streaming), and Frame.io (review and approval). Teams used these three tools plus additional storage (Dropbox, Box, or S3-based solutions) plus archiving services, paying 3-5 separate subscriptions and managing the complexity of moving files between them. The operational cost of this fragmentation is real but often hidden: time spent on file transfers, storage deduplication errors, version control confusion ("which cut is the final final?"), and onboarding external collaborators to multiple platforms.

Before LucidLink-style streaming became available, many professional media teams maintained physical NAS devices in offices that required IT management, were vulnerable to hardware failure, and made remote work nearly impossible. The COVID-19 pandemic forcing remote production workflows created a forcing function for cloud adoption among teams that had previously relied on shared NAS.

## Product Mechanics

Aspect positions itself as "the power of Dropbox, LucidLink, and Frame.io, all in one place." The product works as follows: it installs on a user's computer as a virtual drive (similar to LucidLink's approach), mounting a project or folder that appears as a local network drive to editing software. Instead of downloading full files from cloud storage, Aspect streams only the bytes needed on demand — "just like YouTube" — using intelligent prefetching and caching based on what the editor is working on. This is technically non-trivial: it requires predicting which frames a video editor will access next and pre-fetching them to maintain playback smoothness without downloading the full file.

On the collaboration layer, Aspect supports permissions management (upload, comment, download, password, expiry controls), review and approval workflows with versioned exports of rough and finished cuts, and built-in versioning with rollback. The AI layer — branded "Asset Intelligence" — understands the full library including file metadata, comments, and revision history, and allows users to ask the agent to perform tasks in the background: searching for files, setting up folder structures, labeling footage, and organizing assets. The enterprise tier adds BYOS3 (bring your own S3 bucket for data sovereignty), cold storage for long-term archiving with preserved previews and AI access, and on-site shared cache nodes for teams that want to minimize cloud egress by having one local copy that the whole team streams from.

The website explicitly targets nine vertical use cases: creative agencies, post-production, consumer marketing, sports media, corporate communications, news and journalism, real estate and construction, live events and entertainment, and houses of worship — demonstrating intentional breadth rather than deep vertical focus at this early stage.

## Key Wedge and Differentiation

The primary wedge is local-speed streaming plus collaboration in one platform, eliminating the need for both LucidLink (or NAS) and Frame.io simultaneously. The cost consolidation argument is straightforward: teams paying $50-100/user/month for LucidLink plus $15-50/user/month for Frame.io plus storage costs can potentially reduce total spend by switching to a single platform. The AI asset intelligence layer is the differentiation against legacy tools: asking "find all the shots of the product in natural lighting from the March shoot" is qualitatively different from keyword search or manual folder browsing.

The founders' post-production background at a company ingesting 50TB/day provides credibility on the technical performance claims and an existing network of potential enterprise customers.

## Customer Profile

The buyer is typically a head of production, creative director, or IT lead at a media company or creative agency. In smaller agencies, the buyer is often the owner or studio manager. The user is the video editor, motion designer, or producer who works with the files daily. The evaluation process involves testing streaming performance on large files, comparing interface to existing tools, and calculating total cost of ownership. Enterprise deals likely involve security review (SOC 2 compliance is mentioned, as is a Trust Center) and potentially involve migrating existing file libraries with metadata and version history preserved — Aspect offers complimentary migration support.

## Business Model and Pricing

A free tier is mentioned ("Start for free") but specific pricing tiers are not publicly documented. (Inference) Based on competitive products, pricing likely follows a per-user-per-month model with storage tiers. Frame.io charges $15-40/user/month; LucidLink charges $30-60/user/month plus storage. Aspect would need to price competitively against the combined cost of these alternatives while reflecting the value of consolidation. Enterprise pricing is likely custom with volume discounts and features like SSO/SAML, audit logging, BYOS3, and multi-region replication. The migration service as a complimentary offering suggests enterprise deals are the primary revenue focus rather than self-serve small accounts.

## Competitive Landscape

The named direct competitors are WeTransfer, LucidLink, Frame.io (now owned by Adobe), and Media Shuttle. Indirect competitors include Dropbox Business, Box, Vimeo Review, and cloud-native DAM (digital asset management) systems like Bynder, Canto, and Brandfolder. The Adobe Creative Cloud ecosystem is a long-term competitive threat — Adobe's acquisition of Frame.io signals intent to integrate review and approval natively into Premiere Pro. If Adobe succeeds in building streaming-capable storage into Creative Cloud, Aspect's consolidation pitch becomes harder for Adobe shops. However, multi-NLE environments (shops using both Adobe and DaVinci Resolve) and non-Adobe-centric workflows remain a significant market where Aspect can win.

## Expansion Path

From the current media storage and collaboration position, the logical expansion is: (1) establish depth in two or three verticals (post-production and creative agencies are highest ACV), (2) build a robust enterprise sales motion given the 3-person team's current constraint, (3) expand AI capabilities beyond asset organization to production workflow intelligence (suggesting B-roll based on a script, detecting color consistency issues), and (4) potentially develop an integration ecosystem or marketplace of plugins for popular production management tools like Airtable, Notion, or Shotgrid. The "Bring Your Own S3" feature also positions Aspect as a control plane over existing cloud storage investments rather than requiring data migration, which could accelerate enterprise adoption.

## What Is Missing from Public Data

Pricing is not publicly available. There is no information on current ARR, number of customers, or specific customer names (though Suite Studios and Live Today are referenced as logo images). The technical performance details (maximum file sizes streamed, latency benchmarks, upload throughput) are not documented. The on-site cache node feature is mentioned but not explained in detail — the setup process and hardware requirements matter significantly for enterprise buyers. The competitive comparisons page is referenced but not fully crawled. There is no public information about fundraising beyond the YC batch.

## Founder Interview Questions

1. You mention "the power of Dropbox, LucidLink, and Frame.io, all in one place" — what is the most common combination of tools you are actually replacing in your current customer base, and how much are they saving on combined subscriptions?
2. What is the streaming latency customers experience when an editor opens a 10GB ProRes file for the first time on Aspect versus downloading it fully — how close to native NAS performance are you?
3. Your founders all came from the same post-production company — have you converted that company as a customer, and how many other companies from that network are active users?
4. The AI asset intelligence agent is a significant differentiator — what are the three most common tasks users are asking it to complete, and what percentage of those tasks complete successfully?
5. You list nine distinct vertical use cases — which one shows the highest conversion rate from trial to paid, and which has the highest ACV?
6. How do you handle the migration from existing storage solutions — what is the typical time and effort to migrate a 10TB library with metadata, and have you encountered any blockers?
7. Frame.io is now owned by Adobe and is integrated into Creative Cloud — how does your sales pitch change when talking to shops that are already paying for Adobe All Apps?
8. What does the enterprise security review process look like — do you have SOC 2 Type II certification, and have you been through any healthcare or financial services security audits?
9. With a 3-person team, what is your current GTM motion — are you doing direct sales outreach, inbound from content, or primarily referrals from the post-production network?
10. What is the on-site cache node — is it software that runs on a customer's existing hardware, a dedicated appliance, or something else, and how does it handle cache invalidation when source files change?
