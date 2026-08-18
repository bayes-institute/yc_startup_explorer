# Kestroll - Investment Memo

**Batch:** S25 (Summer 2025)  **Stage:** Early-stage / Pre-product (no public website)  **Team:** 2 founders - Benjamin Skinner, Tom Yang  **Location:** San Francisco, CA  **YC Partner:** Brad Flora  **Category:** AI, Media Asset Management

---

## 1. Industry Reality and Underlying Pain

Media asset management (MAM) is a decades-old problem that has never been fully solved. Any organization producing video, audio, images, or design files at scale - studios, production companies, media agencies, sports franchises, e-commerce teams, and social content creators - drowns in unstructured digital assets. The core dysfunction is simple: finding the right file at the right moment is agonizingly slow. Assets are scattered across shared drives, Dropbox folders, editing workstations, cloud buckets, and vendor FTPs. Metadata is hand-entered or missing. Version control is informal. Search is keyword-dependent, requiring someone to have tagged the file correctly in the first place.

Traditional MAM systems (Frame.io, Iconik, Bynder, Canto) addressed the storage and sharing problem but left the discovery and intelligence problem unsolved. They are essentially organized filing cabinets: you can put things in and retrieve them if you remember what to call them. AI now makes it possible to automatically understand the content of a video or image - identifying people, objects, scenes, speech, sentiment, brand elements - and surface assets based on semantic meaning rather than manual tagging. That is a fundamentally different capability, not an incremental feature.

The media production pipeline has also grown radically more complex. A single brand campaign may generate thousands of raw clips, selects, exports, and variations. Localization workflows multiply file counts by language. Social media demands cut-downs in a dozen aspect ratios. The volume of assets that even mid-market teams manage has grown faster than any human-tagging workflow can keep up with.

## 2. Why This Problem Deserves a Company Now

Three forces converge in 2025 to make AI-powered MAM viable where earlier attempts failed. First, multimodal foundation models (video understanding, speech-to-text, image recognition) have crossed a quality threshold where automated metadata extraction is accurate enough to trust in production workflows. Second, the cost of inference has dropped far enough that processing a library of thousands of hours of video is economically feasible at the per-asset level. Third, the content explosion driven by streaming, short-form video, and global localization means the addressable pain is larger than ever - and growing.

Earlier AI-MAM attempts failed because the underlying models were too narrow and too expensive. The current generation of models is general enough to understand context, not just classify objects. A model can now understand that a clip shows a product in outdoor morning light with a presenter addressing camera directly - language that a creative director might actually use when searching.

## 3. What Customers Did Before

Before a tool like Kestroll, teams relied on one of several inadequate workarounds. Large studios employed dedicated media librarians whose full-time job was ingesting, tagging, and organizing assets - an expensive, slow, and error-prone human solution. Most mid-market teams used informal naming conventions on shared drives or cloud storage, which worked until team size grew or staff turned over. Others used legacy DAM/MAM systems (Bynder, Canto, Extensis Portfolio) that required extensive manual metadata entry to function. When the metadata was not entered - which was most of the time - search failed and teams resorted to manually scrolling through thumbnail grids or asking colleagues where files lived.

The cost of poor asset management compounds invisibly: duplicate work (re-editing footage that already exists), missed deadlines (spending two hours finding a clip), licensing violations (using assets past their clearance date because expiry data was not tracked), and lost creative capital (shelving high-quality footage because nobody can find it two campaigns later).

## 4. Product Mechanics

Public information is limited given the company is pre-launch with no public website. Based on the YC launch title (AI-powered media asset management) and the founders trajectory, the core mechanics likely include: automated ingestion from existing storage sources (Dropbox, S3, Frame.io, local drives); AI-driven metadata extraction using multimodal models (visual scene analysis, speech transcription, face/object detection, mood/tone analysis); semantic search that allows natural-language queries; and workflow integrations with editing and delivery tools the production team already uses. The key technical bets are around the quality and speed of the AI metadata pipeline, the ability to handle proprietary and brand-specific content (custom training or fine-tuning), and the UX for non-technical creative staff.

## 5. Key Wedge and Differentiation

The wedge is the instant value unlock on day one: connect existing storage, let AI process the library, and immediately gain the ability to search by content rather than filename. This is a fundamentally different first-session experience than legacy MAM tools, which require weeks of metadata-entry onboarding before they become useful. The potential differentiation over time is intelligence depth - moving from tagging to understanding. A basic AI-MAM can tell you there is a person in a shot. A defensible AI-MAM understands that the shot features a specific presenter, in a hero product context, cleared for digital use in North America through Q4. Accumulating that layer of structured understanding across an organization full asset history creates a proprietary corpus that is hard to replicate and highly sticky.

## 6. Customer Profile

The initial ideal customer is a mid-market content team - a marketing department at a DTC brand, a mid-size production company, a regional sports organization, or a digital agency - that produces substantial video and image content but cannot afford dedicated media librarians or enterprise MAM systems. These teams typically have 10-100 people working with media assets, chaotic shared drives, and a recurring complaint that nobody can find anything. A secondary beachhead is the creator economy - individual creators or small studios managing large personal libraries who want a tool that behaves like Google Photos but for professional media assets. Enterprise media companies (broadcasters, studios, major agencies) are a long-term addressable market but require deep procurement cycles and complex integrations that make them poor early targets.

## 7. Business Model and Pricing

No pricing has been disclosed. The natural model for a MAM product is SaaS with a seat-based or storage-and-processing-based structure. Per-seat pricing in the range of $50-200/seat/month with an asset processing fee per hour of video processed is a common pattern in this category. Enterprise deals would likely include custom pricing with volume commitments and integrations. A usage-based model (pay per asset processed or per search query) is also viable and reduces adoption friction, but creates less predictable revenue. Given the target of mid-market and creative teams, a predictable flat-rate tier structure is likely more appropriate than pure consumption pricing.

## 8. Competitive Landscape

The MAM and DAM space is crowded with legacy players and AI-enabled challengers. Legacy systems include Bynder, Canto, Extensis, and Widen - enterprise DAM tools with large existing install bases but minimal AI intelligence. Frame.io (acquired by Adobe) is dominant in video review and approval but not asset discovery. Iconik is a cloud-native MAM with AI features but targets broadcast/media enterprises. The most important competitive dynamic: Adobe ownership of Frame.io and Premiere means they have both the distribution and integration surface to add AI-MAM features to Creative Cloud. The winner in this space will need to be either the deepest AI intelligence layer or the most open integration platform.

## 9. Expansion Path

The natural expansion from a library-intelligence beachhead is into active workflow intelligence: surfacing the right asset at the right moment in production tools (suggesting B-roll while editing in Premiere, recommending existing photography when a brief is uploaded, flagging expired licenses before a campaign goes live). Over time, a well-positioned AI-MAM platform could become the system of record for a company creative history - feeding insights into campaign planning, creative performance analytics, and brand consistency enforcement. Geographic expansion and vertical specialization (sports, advertising, publishing, entertainment) are straightforward growth levers once the core product is proven.

## 10. What Is Missing from Public Data

Almost everything about Kestroll is unknown. There is no public website, no product screenshots, no customer references, no pricing, and no technical detail. The founders public bios provide minimal information about domain expertise or prior relevant experience in media technology or creative workflows. It is unclear whether the company has any paying customers, whether the product exists beyond a prototype, what the technical approach is, and how the founders arrived at this specific problem. The batch is Summer 2025, meaning the company is very early by any measure.

## 11. Founder Interview Questions

1. Walk me through exactly how a customer assets get ingested and processed - what is the technical pipeline from raw file upload to searchable result, and what are the current accuracy rates on metadata extraction?
2. What are Benjamin and Tom personal backgrounds in media production or media technology, and what direct experience do you have with the pain you are solving?
3. Who are your first paying customers, what did you charge them, and what specific workflow does Kestroll replace or augment in their day-to-day operations?
4. Adobe/Frame.io, Google, and Dropbox all have the capability to add AI asset intelligence to their existing storage and workflow products - what prevents them from solving this problem well enough in the next 18 months?
5. How do you handle brand-specific content understanding - recognizing specific people, products, or visual styles that a generic multimodal model would not know about?
6. What is the current unit economics of processing one hour of video - compute cost versus what you plan to charge?
7. How are you thinking about the security concerns that media companies have around putting proprietary unreleased content through a third-party AI pipeline?
8. What does the onboarding experience look like for a new customer with an existing library of 50,000 assets in Dropbox - how long until they get value, and what is required from them?
9. Who do you consider your primary competitor today, and what is a customer most common reason for choosing you over that alternative?
10. What is your theory for how this becomes a $100M+ ARR business - is it a broad horizontal tool for all content teams, or do you see this becoming a deep vertical platform for a specific industry?
