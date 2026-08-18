#!/usr/bin/env python3
import os

BASE = r"C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies"

analyses = {}

analyses["ai-tech-packs"] = """# AI Tech Packs — VC Analyst Investment Memo

**YC Batch:** S21 | **Location:** Los Angeles, CA | **Category:** SaaS / Manufacturing / Apparel
**Team:** 2 (Benjamin Ha, Founder/CEO) | **Founded:** 2020 | **Website:** https://aitechpacks.com
**Data Confidence:** Low — Website is a single sparse landing page; analysis relies primarily on YC profile data and industry context.

---

## Industry Reality and Underlying Pain

The apparel and fashion industry runs on a document called the tech pack (technical package) — the master specification document that translates a designer's creative vision into factory-executable instructions. A tech pack contains construction details, measurements for every size, material specifications, trim callouts, Bill of Materials (BOM), stitching requirements, label placement, and quality checkpoints. Without a complete and accurate tech pack, a factory cannot cut, sew, or finish a garment correctly, resulting in costly sampling errors, extended development timelines, and shipment delays that can cascade into missed retail windows.

The pain is both acute and frequent. According to the company's own YC description, a single tech pack currently takes an apparel design team three to four hours to produce. For brands, licensing companies, and manufacturers producing 200 or more tech packs per month — a realistic volume for any mid-to-large brand with seasonal collections — that represents 600 to 800 hours of designer time consumed monthly on a largely clerical task. A senior technical designer in Los Angeles earns between $70,000 and $110,000 annually, meaning a brand spending 800 hours on tech packs per month is allocating roughly $30,000 to $50,000 of monthly salary purely to document creation, before accounting for factory revision cycles.

The problem is made worse by the tools traditionally used. Tech packs are assembled across at least two separate professional applications — Adobe Illustrator for technical flat drawings and Excel for specification tables, BOM lists, and measurement grids — then manually merged into a PDF emailed to the factory. Designers context-switch between creative and data-entry tools continuously, and any update requires changes in both documents, creating version drift and error risk. The geography of global apparel manufacturing compounds the problem: factories are typically 10 to 15 time zones away, specification errors only surface after a sample is physically made and shipped back, and revision cycles can consume weeks of a compressed 90-day development calendar.

## Why This Problem Deserves a Company Now

The enabling condition that did not exist before 2020 is multimodal AI capable of reading garment images and extracting construction and measurement data with sufficient accuracy to bootstrap a specification document. Large language models and image recognition, combined with template generation, create the possibility of collapsing the four-hour manual process into ten minutes. The apparel supply chain digitization wave also matters: factories increasingly accept digital communication and ERP integration, creating a receiving infrastructure for tech packs generated at scale. The post-COVID reshoring and nearshoring trend has pushed brands to work with more diverse supplier networks simultaneously, increasing the volume of tech packs required as brands test multiple factory relationships in parallel. AI Tech Packs arrived at a moment when the enabling technology matured and the market need intensified simultaneously.

## What Customers Did Before

Before AI Tech Packs, the workflow was manual and fragmented. A technical designer would start from an existing tech pack template in Excel, open the corresponding Illustrator file with flat technical sketches, and spend hours manually entering measurements, writing construction notes, and cross-referencing with material libraries. For brands producing many SKUs, this required either a large technical design team or heavy use of freelancers. Some companies attempted to use PLM (Product Lifecycle Management) software from vendors like Centric Software, Browzwear, or PTC FlexPLM, but these are enterprise systems costing hundreds of thousands to millions of dollars annually, designed primarily for Fortune 500 brands and entirely inaccessible to emerging brands or licensing companies. The gap between expensive enterprise PLM and manual Illustrator/Excel chaos was massive and underserved.

## Product Mechanics

Based on the website, AI Tech Packs takes a garment image as input — a design sketch, a photo of a reference garment, or a mood board image — and uses AI to generate a complete, factory-ready tech pack including specs, measurements, and BOM in an editable format. The landing page positions it as a replacement for Excel plus Illustrator workflows, suggesting the output is a unified document rather than a multi-file bundle. The claimed turnaround is ten minutes from image to completed tech pack. The BOM inclusion is significant: the system is not merely extracting construction information but also generating parts lists with quantities and material specifications, which would traditionally require separate sourcing lookups. What is not visible from public data is how the AI handles the measurement grid — whether it infers size-run measurements from a single image using size standard databases, requires user input for at least the base size, or generates a template that the designer then populates.

## Key Wedge and Differentiation

The wedge is image-to-specification generation combined with speed. Existing tools require designers to start from blank templates and fill in all fields manually; AI Tech Packs flips the workflow to start from a visual input and auto-populate. This is a fundamentally different interface paradigm for a workflow that has been document-first for 40 years. The differentiation versus enterprise PLM is price and accessibility — those systems require IT integration, lengthy implementation, and enterprise contracts. The differentiation versus template tools like Techpacker is the AI-driven acceleration from image input rather than form-filling. The company's claim of 3x designer productivity without new hires is a compelling ROI argument for budget-constrained brand operators in an industry experiencing retail margin compression.

## Customer Profile

The company's YC description explicitly names three customer segments: brands, licensing companies, and manufacturers. The buyer in a brand context is typically the Director of Technical Design or VP of Product Development, while daily users are technical designers and product managers. In licensing companies, the buyer is often the operations or production head. Manufacturers buying the tool would use it to accelerate sampling and pre-production workflows. The use case is operational — reducing time-on-task for a high-frequency, low-strategic-value activity that nonetheless gatekeeps the entire production process. Companies producing 200+ tech packs per month represent the sweet spot: large enough to feel the pain acutely, small enough not to have already deployed enterprise PLM.

## Business Model and Pricing

No pricing is publicly disclosed on the website, and no pricing page was found during crawl. Given the YC description targeting customers producing 200+ tech packs per month, a per-tech-pack or seat-based SaaS subscription model is most logical (inference). Enterprise PLM costs $50,000 to $500,000 annually; a well-positioned mid-market product could plausibly charge $5,000 to $30,000 annually per seat or team (inferred). The ability to sell on a productivity ROI of saving hundreds of designer-hours per month supports value-based pricing above a pure per-document model.

## Competitive Landscape

The competitive set is segmented. At the high end, Centric Software, PTC FlexPLM, and Browzwear offer PLM capabilities including tech pack modules at enterprise price points with complex implementation cycles. In the mid-market, Techpacker offers a structured tech pack builder with templates and collaboration features but is template-driven rather than AI-from-image. Backbone PLM targets DTC brands at a more accessible price point. Adobe's own ecosystem (Illustrator plus Excel) remains the incumbent despite being entirely manual. The key gap AI Tech Packs targets is the absence of any AI-native image-to-spec solution — all existing tools are blank-form-first rather than image-first. This gap is narrowing as Techpacker and Centric have added AI features since 2023.

## Expansion Path

The logical expansion from tech pack generation is upstream into design iteration and downstream into factory communication and quality control. The same image recognition capability that generates specs could be applied to design review, flagging construction complexity or suggesting material substitutions. Downstream, tech packs are the first document in a chain that includes purchase orders, quality control checklists, and shipment inspection reports, all of which carry similar data entry burden. A platform that owns the tech pack could logically expand to own the entire pre-production data workflow. Geographic expansion into South Asian manufacturing corridors where factories receive thousands of tech packs monthly represents another natural vector. A factory-side product that auto-reads incoming tech packs and flags ambiguities would extend the network effect.

## What Is Missing from Public Data

The website is extremely sparse — one landing page with a product description and no pricing, customer testimonials, case studies, or product screenshots. Critically, the founder's LinkedIn bio references a completely different company called Muse focused on reimagining websites as games, suggesting a potential founder transition away from AI Tech Packs. The product's current development status, customer count, revenue, and technical architecture are all unknown from public data. The accuracy of AI-generated specs in real-world factory settings is not demonstrated. Whether the company has achieved any meaningful revenue milestones since S21 is entirely opaque, and the active status of the company must be verified directly with the founder before any further diligence.

## Founder Interview Questions

1. The founder's LinkedIn bio references a company called Muse, a completely different product. Is Benjamin Ha still actively building AI Tech Packs, or has the company been deprioritized or effectively wound down?

2. What is the actual error rate on AI-generated tech packs when sent to factories? How often does the factory request a revision based on an AI-generated spec versus one built manually?

3. How does the measurement grid get populated? Does the AI infer size-run measurements from an image using grading standards, or does the designer input a base size that the system then grades?

4. What percentage of current paying customers are brands versus licensing companies versus manufacturers, and which segment has the highest retention and expansion revenue?

5. Given the 3x productivity gain claim, are customers actually reducing headcount or redeploying technical designers to higher-value work — and what outcome do customers prefer?

6. What is current MRR and monthly customer count, and how has growth trended since the S21 batch?

7. What is the most common failure mode? Where does AI-generated spec content most often require human correction before being factory-ready?

8. How do you handle proprietary brand design standards — specific construction callout language, preferred material names, and quality level specifications that vary significantly between customers?

9. What is your primary customer acquisition channel? Are you selling direct, going through trade shows like Magic or Premiere Vision, or relying on referrals from factories?

10. Both Centric Software and Techpacker have added AI features since 2023. How has this competitive response affected your positioning and sales cycle?
"""

analyses["aivideo-com"] = """# AIVideo.com — VC Analyst Investment Memo

**YC Batch:** S23 | **Location:** San Francisco, CA | **Category:** AI Video Production / Creative Tools
**Team:** 12 (Justin Harvey, Eduardo Faraday, Orestis Lykouropoulos, Co-founders) | **Founded:** 2023 | **Website:** https://aivideo.com
**Data Confidence:** Medium — Website crawled with plan tiers and feature list visible; pricing structure partially confirmed. Actual pricing dollar amounts not captured.

---

## Industry Reality and Underlying Pain

Video production has been the most expensive form of content creation for decades. A professional brand video costs between $10,000 and $150,000 to produce, requires coordinating directors, cinematographers, editors, motion graphic artists, and sound designers, and takes weeks from concept to final cut. Music videos in particular have historically required dedicated production crews, studio time, location permits, talent fees, and post-production budgets that placed them out of reach for independent musicians and small labels. The explosion of digital content consumption on TikTok, YouTube, Instagram Reels, and Spotify's video layer has dramatically increased demand for video content while simultaneously compressing the budgets that platforms are willing to commit to individual pieces of content. The result is a massive supply-demand imbalance: creators need more video content than ever, but the traditional production pipeline is too slow and too expensive to keep pace.

The problem is structural, not situational. A musician needs a music video for every song on an album but may only have the budget for one traditional production. A DTC brand needs product demonstration videos, UGC-style testimonials, and social ads across multiple platforms but cannot afford to produce each one professionally. An e-commerce operator needs to show products in motion from multiple angles but has neither the time nor budget to run a full studio shoot. These creators were previously forced to choose between low-quality DIY video, expensive professional production, or simply not producing video content at all.

## Why This Problem Deserves a Company Now

The convergence of multiple generative AI capabilities in 2022 and 2023 created the enabling conditions for AIVideo.com. Text-to-video models from Runway, Pika, and Sora demonstrated that high-quality video generation was approaching viability. Text-to-image models from Midjourney and Stable Diffusion enabled rapid visual asset creation. AI music and audio generation tools matured enough to support creative workflows. The critical insight is that no single model solves the video production problem — music videos require synchronization of audio and visual content, timing cuts to beats, generating coherent motion sequences, and assembling them into a watchable whole. AIVideo.com's positioning as an "all-in-one AI creation platform" that aggregates multiple models into a coherent production workflow addresses the integration problem that makes individual model access insufficient for professional output.

The music video vertical is a particularly strong wedge because it has extremely high volume (millions of songs released annually across DSPs), extremely high demand for video content (Spotify, Apple Music, and YouTube all prioritize songs with visual content), and historically high production costs that have left the vast majority of independent musicians without professional video content.

## What Customers Did Before

Before AIVideo.com, a musician wanting a music video had three realistic options: commission a professional production (expensive, slow, requires industry relationships), use simple lyric video or visualizer templates from tools like Renderforest or Canva (cheap but visually generic), or film their own content on a smartphone (authentic but limited in production value). An e-commerce brand needing product videos faced similar constraints: hire a videographer for studio shoots, use stock footage assembled in Adobe Premiere or DaVinci Resolve, or try basic animation tools that produce recognizably template-driven output. The gap between "expensive and professional" and "cheap and generic" was where most creators lived, accepting content quality well below what their creative vision required.

## Product Mechanics

The AIVideo.com platform, based on crawled pages, is organized into several distinct workflow categories. The music video vertical includes Pro Music Video, Lyric Video, Looping, Visualizer, Image Slideshow, and Cutout tools — a comprehensive set of formats that covers the main output types musicians need for DSP distribution and social promotion. The e-commerce vertical includes Script To Ad, Giant Product, Exploded View, Before and After, Bullet Time, Billboard Ad, Product Review, UGC Split-Screen, and Poster Ad tools — clearly targeting DTC and retail brands with conversion-focused content types.

The platform also includes general AI tools: Model Playground for direct model access, Script To Video V2 for narrative video generation, an AI Editor for post-production, Image to Video, Audio to Video, Edit Image, Text to Image, Text to Video, and Matchcut, which is a sophisticated effect that cuts between shots matched to musical beats. There is also a Music Generator and Sound Effects tool, making this a genuinely end-to-end production environment rather than a single-purpose tool.

The platform operates on a credit system, with different models consuming different credit quantities. An AI agent called Ava operates within the editor to handle automated tasks. The plans page reveals four subscription tiers — Starter, Creator, Director, and Studio — with usage calibrated in video clips and images per month, ranging from approximately 90 video clips/1,800 images at the Starter tier to approximately 2,100 video clips/42,000 images at the Studio tier. Actual dollar pricing is not visible in the crawled content.

## Key Wedge and Differentiation

The wedge is vertical integration for music video production, which is a specific and underserved creative format. Rather than being a general-purpose AI video tool competing directly with Runway or Pika on raw generation quality, AIVideo.com packages multiple models into workflows that produce music-synchronized video content — a workflow type that requires audio analysis, beat detection, visual generation timed to audio, and clip assembly. This workflow orchestration is the actual product moat, not the underlying models themselves.

The Matchcut feature is a technically sophisticated differentiator: it generates visually and rhythmically synchronized cuts between shots, a technique that previously required expert video editing skill and significant manual labor. The e-commerce vertical adds a second beachhead that diversifies customer concentration away from musicians alone.

The MCP (Model Context Protocol) integration mentioned on the platform — described as "the AIVideo MCP that does it all" — suggests the company is also building programmatic and API access for developers and agencies, which creates potential for a B2B distribution layer on top of the direct consumer product.

## Customer Profile

AIVideo.com serves at least two distinct customer segments. The first is independent musicians and small music labels who need music videos, lyric videos, and visualizers for DSP distribution and social promotion. The buyer and user are typically the same person — the musician or their manager — and the purchase decision is made based on the cost and speed relative to traditional production. The second segment is e-commerce and DTC brands needing product videos, social ads, and UGC-style content. Here the buyer may be a marketing manager and the user a content creator or social media manager. The platform's 12-person team and the breadth of its feature set suggest they are targeting prosumer and SMB users rather than enterprise marketing teams, though the Studio plan at 2,100 clips per month suggests some agency-level usage.

## Business Model and Pricing

The business model is a SaaS subscription on a credit system with four plan tiers. Dollar amounts were not visible in the crawled content. The Starter plan allows approximately 90 video clips and 1,800 images per month, suggesting a relatively affordable entry-level tier (inference: likely $20 to $50 per month based on competitive positioning). The Studio plan at 2,100 video clips and 42,000 images per month appears designed for agencies and high-volume producers (inference: likely $200 to $500 per month or higher). The credit system means usage beyond the plan tier likely requires credit purchases, creating an upsell mechanism. The affiliate program and tutorial content suggest an emphasis on organic and referral-driven growth at the consumer tier, while the MCP integration suggests a potential API/developer pricing tier that has not been fully disclosed publicly.

## Competitive Landscape

The AI video tool space is crowded at the model level but less competitive at the workflow orchestration level. Runway ML is the most direct competitor at the high end of AI video generation quality, offering text-to-video, image-to-video, and editing capabilities with a professional user base but at higher price points. Pika Labs competes on video generation quality with a consumer-friendly interface. Sora (OpenAI) represents the frontier model risk — a sufficiently powerful model that directly competes on generation quality. CapCut AI and Veed.io compete on the social media content editing side with simpler workflow tools. For music videos specifically, Udio and Suno compete on music generation but lack the video assembly capability. The specific gap AIVideo.com occupies is the orchestration layer that takes audio input and produces synchronized visual content — this workflow does not exist cleanly in any single competing product. The e-commerce vertical faces competition from Runway, Sora, and dedicated product video tools like Creatify and HeyGen.

## Expansion Path

The logical expansion path is into professional and enterprise video production workflows. The current product serves prosumers and SMBs; the MCP integration suggests an API layer that could serve agencies and larger brands programmatically. Expansion into live event and performance visualization for music acts, album artwork generation, and social media asset creation would deepen the music industry relationship. On the e-commerce side, expanding into product catalog video generation at scale — automating the creation of a video for every SKU in a product database — would create a high-volume B2B use case. The AI editor (Ava) could become a full AI production assistant capable of managing entire project workflows rather than individual clip generation.

## What Is Missing from Public Data

Actual dollar pricing is not visible in the crawled content. Revenue and ARR are not disclosed. The competitive quality of AIVideo.com's video output versus Runway or Sora-generated content cannot be assessed from crawled pages alone. Customer count, retention rates, and churn are not public. The technical architecture underlying the platform — which foundation models are used and how they are orchestrated — is not disclosed. The team's prior experience in video production (versus AI engineering) affects the assessment of their ability to serve professional creators. Eduardo Faraday's background at Oasis (first AI Video Avatars) is relevant but specific product pedigree there is not detailed.

## Founder Interview Questions

1. Music videos are the flagship vertical — what percentage of your current revenue comes from musicians and labels versus e-commerce and DTC brands?

2. The Matchcut and music-synchronized generation features are technically differentiated — what is the actual technical implementation, and how do you stay ahead as foundation model providers add audio-video synchronization capabilities?

3. What is current MRR and how has it trended since the S23 batch?

4. What are the plan tier price points, and what is the average revenue per subscriber across plans?

5. The AI model landscape changes rapidly — Runway, Pika, and Sora all update frequently. How do you decide which third-party models to integrate versus which capabilities to build in-house?

6. The MCP integration suggests API and developer access — how much of your usage and revenue comes from programmatic/API customers versus direct UI users?

7. What is your paid customer acquisition cost versus lifetime value, and which acquisition channel performs best?

8. Music industry relationships are important for scale — are you working directly with labels, distributors like DistroKid or CD Baby, or DAW platforms like Splice to reach musicians at distribution?

9. Video generation quality is the most critical user-facing metric — how do you measure and benchmark generation quality, and what is your quality gap versus Runway's best-in-class output?

10. Eduardo Faraday's prior company Workep scaled to 300,000 users. What did that experience teach you about consumer product growth that you are applying specifically to AIVideo?
"""

analyses["ajaib"] = """# Ajaib — VC Analyst Investment Memo

**YC Batch:** S18 | **Location:** Jakarta, Indonesia | **Category:** Consumer Fintech / Online Brokerage
**Team:** 300 (Anderson Sumarli & Yada Piyajomkwan, Co-founders) | **Founded:** 2019 | **Website:** https://ajaib.co.id
**Data Confidence:** High — Extensive website content in Indonesian with detailed fee disclosures, feature descriptions, and public news coverage including Bloomberg unicorn article.

---

## Industry Reality and Underlying Pain

Indonesia is a market with a profound structural gap between its population size and its investment participation rate. The country has approximately 280 million people, a rapidly growing middle class, and a median age of around 30 years — one of the youngest demographics among major emerging market economies. Yet as of the mid-2010s when Ajaib was conceived, fewer than 2 million Indonesians participated in capital markets. The reasons were both structural and attitudinal. Traditional brokerage accounts required minimum deposits that were prohibitive for young professionals, paper-based account opening processes that took weeks, physical branch visits to established brokers clustered in Jakarta's central business district, and minimum trade lot sizes that made stock market participation inaccessible to anyone investing modest amounts.

The attitudinal dimension was equally significant. A substantial portion of Indonesia's adult population had been culturally steered away from capital markets entirely, either toward real estate (an illiquid asset requiring substantial capital), gold (a traditional store of value in Muslim-majority culture), or simply keeping savings in low-yield bank deposits. Financial literacy around equity investing was extremely low, and the existing brokerage infrastructure made no serious effort to educate or acquire the mass market — it was built for institutional clients and high-net-worth individuals.

The result was a country where demographic tailwinds — a young, mobile-first, increasingly salaried urban population — pointed directly at investment app adoption, but where the existing infrastructure had neither the user experience nor the pricing structure to capture that opportunity.

## Why This Problem Deserves a Company Now

Ajaib was founded in 2018 and entered YC in 2018 — a moment when several conditions had aligned. Indonesia's smartphone penetration was accelerating rapidly, particularly among the urban 18-35 demographic that Ajaib would target. The OJK (Otoritas Jasa Keuangan), Indonesia's financial regulatory authority, had been actively working to expand capital market participation and was receptive to fintech models that served mass-market investors. Robinhood's model in the United States had demonstrated that zero-commission or low-commission mobile brokerage could unlock an entirely new demographic of retail investors. The infrastructure for digital KYC and remote account opening — critical for a mobile-first brokerage — was maturing in Indonesia.

The timing was also shaped by Indonesia's formal capital market infrastructure. The IDX (Indonesia Stock Exchange), KPEI (clearing house), and KSEI (custodian) provide the regulatory and settlement backbone that makes a licensed brokerage viable; Ajaib could build on this existing infrastructure rather than needing to create it. The question was whether a consumer-focused technology layer on top of the existing market infrastructure could unlock the latent demand that traditional brokerages had failed to access.

## What Customers Did Before

Before Ajaib, Indonesian retail investors who wanted to participate in capital markets had limited options. Established brokerages like Mandiri Sekuritas, BCA Sekuritas, and Mirae Asset offered brokerage accounts but with complex, paper-intensive onboarding, minimum deposit requirements, and no mobile-native experience. Reksa dana (mutual fund) platforms existed but were narrow in product offering. Many of Ajaib's eventual users simply did not invest at all, keeping savings in low-yield time deposits or sending money home to families in smaller cities. The concept of retail stock market investment as something accessible to a 22-year-old fresh graduate earning 5 million rupiah per month was not culturally established.

## Product Mechanics

Ajaib's platform, based on the crawled website, currently offers five distinct asset classes within a single mobile application: Indonesian stocks (saham), mutual funds (reksa dana), bonds (obligasi), cryptocurrency, and US stocks (saham Amerika). This breadth is notable — most Indonesian brokerage competitors offer stocks but not cryptocurrency, or mutual funds but not US equities.

The fee structure is explicitly disclosed: Indonesian stock transactions are charged at 0.1513% for buys and 0.2513% for sells, which includes broker fees, exchange levy from BEI/KPEI/KSEI at 0.0433%, 12% VAT on broker fees per PMK 131/2024 regulations, and 0.1% income tax on sales. This is explicitly competitive pricing that includes all regulatory-mandated charges in a single transparent rate rather than burying them in fine print. Mutual funds are purchased with zero broker commission on buy and sell, which is a particularly strong consumer proposition for systematic investment. Bond transactions are charged at 0.1% for both buy and sell.

Advanced trading features include Xtra Day Trading with up to 7x buying power, Margin Trading with up to 2.85x buying power at competitive interest rates, Stop Loss and Take Profit automation, a Stock Screener with financial ratios and price filters, and Price Alert notifications based on target prices or moving averages. The platform also now serves over 5 million investors, up from the 1 million figure cited in earlier descriptions, and has expanded to include crypto trading under Ajaib Kripto and US equity access.

## Key Wedge and Differentiation

Ajaib's initial wedge was mobile-first account opening with minimal friction — the platform specifically targeted a demographic that was comfortable completing KYC entirely on a smartphone without visiting a physical branch. The educational content (Ajaib Learning, kamus/glossary, riset/research) reflects the company's stated mission of financial education as an onboarding tool, which served to acquire users who were investment-curious but not investment-ready.

The pricing transparency is a meaningful differentiator in a market where traditional brokers often obscured their full fee structure. Zero commission on mutual fund transactions removed a significant barrier for first-time investors who wanted to start with lower-risk instruments before moving to direct stock investment. The expansion into US stocks and cryptocurrency addresses the aspiration of the young Indonesian professional who follows global technology trends and wants exposure to international assets — an aspiration that legacy brokers could not service.

## Customer Profile

Ajaib's target customer is the young Indonesian urban professional — the 22 to 35-year-old with a smartphone, a bank account, and disposable income ranging from 3 to 15 million rupiah per month who is financially curious but investment-naive. The buyer and user are the same person: the investment decision is individual rather than institutional. The company has explicitly targeted first-time investors as a core acquisition strategy, using educational content to convert the investment-curious into active accounts. With 5 million investors now on the platform, the company has clearly expanded beyond early adopters into a mainstream retail investor base. Bloomberg's description of Ajaib as the "fastest-growing unicorn in Southeast Asia" following its October 2021 unicorn milestone confirms successful mainstream penetration.

## Business Model and Pricing

Ajaib's revenue model is transaction-based, consistent with brokerage economics globally. The company earns commission on each buy and sell transaction, with the rates explicitly disclosed on the website. The margin trading and day trading features generate additional interest income. The cryptocurrency platform charges maker and taker fees with regulatory pass-through taxes. The push toward a digital banking product (referenced in news coverage of their $100M push into digital banking) would add net interest margin income from deposit products. The company has been described as "default alive" since August 2022, meaning revenue covers operating costs — a significant milestone for a capital-intensive fintech in a developing market.

## Competitive Landscape

Ajaib operates in an increasingly competitive Indonesian retail investment market. Bibit is the most direct competitor in the mutual fund space, with a similar mobile-first approach and robo-advisory features. Bareksa competes in the mutual fund and bond space with a somewhat more conservative, savings-oriented positioning. Stockbit (now merged with Bibit under the Gotrade parent) competes directly in stock trading with a social investing community feature. Traditional brokers including Mandiri Sekuritas, BCA Sekuritas, and Mirae Asset have been adding mobile capabilities. GoTo's GoInvestasi and Tokopedia's investment features bring distribution from the super-app ecosystem, which Ajaib cannot match on pure reach. In cryptocurrency, Pintu and Tokocrypto are the primary competitors.

Ajaib's defensible position is that it has the broadest asset class offering in a single app (Indonesian stocks, US stocks, mutual funds, bonds, crypto) combined with the most established retail trading community — 5 million investors creates a data and social proof advantage that is difficult for newer entrants to replicate quickly.

## Expansion Path

The most logical expansion path, already signaled by news coverage, is into digital banking. A brokerage platform with 5 million users who regularly deposit and withdraw funds has a natural audience for current account and savings products. Adding direct debit investment features, salary account integration, and lending products against investment portfolios would significantly increase revenue per user and reduce the cost of capital for the business. The Institutional Services product noted on the website (Ajaib Institutional Services) suggests the company is also moving upmarket into corporate treasury and institutional investment management. Geographic expansion into neighboring markets (Vietnam, Thailand, Philippines) with similar demographic profiles and underdeveloped retail investment infrastructure is a plausible longer-term vector.

## What Is Missing from Public Data

Ajaib's current financial metrics — ARR, net revenue, take rate on AUM — are not publicly disclosed. The company's path to profitability given the competitive pressure on commissions is unclear. The digital banking push referenced in 2022 news coverage has an unknown current status — whether it has launched, been delayed, or been deprioritized is not evidenced in the crawled content. The company's cryptocurrency segment performance and its ability to navigate Indonesia's evolving crypto regulatory environment (which shifted the regulatory body for crypto from Bappebti to OJK) is not evidenced. The precise investor composition (retail vs. institutional AUM on the platform) and the average account balance or portfolio size are unknown.

## Founder Interview Questions

1. The 2022 news coverage referenced a $100M push into digital banking — what is the current status of that product, and how much of Ajaib's revenue today comes from banking services versus brokerage transactions?

2. You are described as default alive since August 2022. What are your current unit economics per active trader — ARPU, CAC, and LTV?

3. The Indonesian crypto regulatory environment shifted significantly when OJK took over from Bappebti. How has this affected Ajaib Kripto's operations and growth trajectory?

4. GoTo and Tokopedia have introduced investment products with distribution advantages Ajaib cannot match organically. How are you responding to super-app distribution competition?

5. You now have 5 million investors on the platform, up from 1 million. What percentage of those accounts are monthly active traders, and how has engagement trended over the past 12 months?

6. The US stocks feature is notable for an Indonesian retail platform. What percentage of your users hold US equity positions, and how does that cohort's ARPU compare to Indonesia-only equity traders?

7. You have explicitly targeted first-time investors with educational content. What percentage of users who open accounts with educational content as their entry point go on to make their first transaction within 30 days?

8. Traditional brokers like Mandiri Sekuritas and BCA Sekuritas have been adding mobile capabilities. Have you seen any meaningful customer acquisition slowdown from institutional competitors investing in UX?

9. What is your current market share of new brokerage account openings in Indonesia, and how has that share trended over the past two years?

10. The fastest-growing unicorn label was from 2021. What is your current growth rate, and what is the primary growth driver — new user acquisition, increased trading frequency from existing users, or expansion into new asset classes?
"""

analyses["akido-labs"] = """# Akido Labs — VC Analyst Investment Memo

**YC Batch:** W15 | **Location:** Los Angeles, CA | **Category:** AI / Healthcare / Clinical Services
**Team:** 1000 (Jared Goodner & Prashant Samant, Co-founders) | **Founded:** 2015 | **Website:** https://akidolabs.com
**Data Confidence:** Medium — Website is relatively sparse on product specifics, but significant press coverage exists including WSJ, Fast Company, and Endpoints News from 2024-2025 providing substantive operational context.

---

## Industry Reality and Underlying Pain

American healthcare operates at a structural disadvantage for underserved populations. The physician shortage in the United States is projected to reach 86,000 by 2036 according to the AAMC, with the shortage most acute in primary care and in rural or lower-income urban communities. The administrative burden on physicians is severe: studies consistently show that physicians spend one to two hours on EHR documentation and administrative tasks for every hour of direct patient care. A primary care physician seeing 20 to 25 patients per day spends an additional two to four hours on documentation, prior authorizations, referral processing, and follow-up coordination — work that could theoretically be performed by AI systems with appropriate clinical oversight. This administrative overhead is simultaneously the primary driver of physician burnout (cited as a cause by over 60% of burned-out physicians in multiple surveys) and a key constraint on how many patients a practice can serve.

The underserved population dimension is particularly acute. Gig economy workers — ride-share drivers, delivery workers, and freelancers — represent over 50 million Americans who lack employer-sponsored health insurance, rarely have a primary care relationship, and defer care until conditions become acute and expensive. Homeless communities in cities like Los Angeles face even greater barriers: no permanent address for insurance enrollment, transportation barriers to clinic access, and complex comorbidity profiles that require more intensive coordination than standard primary care. For these populations, the choice is not between good care and great care; it is between AI-mediated care and no care at all.

## Why This Problem Deserves a Company Now

Akido Labs was founded in 2015 with a long-horizon vision. The founding insight — that AI could anticipate patient needs, respond with precision, and reach populations regardless of financial means or geography — was premature for execution in 2015 but directionally correct. The company's decade-long trajectory reflects the evolution of the enabling technology: the NLP and clinical AI capabilities that existed in 2015 were sufficient to begin building infrastructure, but the large language model capabilities that emerged in 2022 and 2023 created the opportunity for the company to deploy AI at the clinical decision-making layer, not just the administrative layer.

The company's Scope AI product, referenced on the website as "the foundation for our transformed health system," appears to be the core AI clinical reasoning system. The 2025 news coverage of a $60M Series raise specifically for an "AI Assistant for Doctors" confirms that the company's AI capabilities are now mature enough to support physician-facing deployment. The WSJ article from March 2025 on AI healthcare for New York ride-share drivers and the Fast Company article from November 2024 on serving homeless communities in LA demonstrate operational deployment at meaningful scale in the most clinically and socially complex patient populations.

## What Customers Did Before

The populations Akido Labs serves — gig economy workers, homeless individuals, underserved communities — largely did not have consistent access to primary care before Akido's intervention. They used emergency rooms for conditions that should be managed in primary care, received fragmented care from multiple safety-net providers without coordination, or simply went without care until conditions became untreatable. The physician-facing problem is different: physicians before Akido's AI tools spent their own time and cognitive bandwidth on documentation, intake, and diagnostic history review — work that accumulated to the documented burnout crisis in American medicine.

## Product Mechanics

The Akido platform, based on the sparse website content and substantive news coverage, appears to operate as an AI-native healthcare delivery system rather than simply a software tool sold to existing practices. The website references 500,000+ (likely patients served), 245 and 96 (likely metrics for some operational or quality measure), and 620,000 (likely another volume metric). The Scope AI product page describes inputs of patient case data, patient histories, and results, with AI-generated output — suggesting a clinical reasoning layer that synthesizes patient information for physician review.

The Endpoints News article title "How Akido Labs uses AI to run medical visits, from intake to diagnosis" is the most informative public description of the actual product: AI runs the medical visit workflow from intake through diagnostic reasoning. This suggests a system where AI handles patient intake (gathering symptoms, history, current medications), generates diagnostic hypotheses from the clinical data, presents options for physician review, and handles downstream documentation. The $60M raise for an "AI Assistant for Doctors" suggests this physician-facing tool is the primary commercial product being scaled in 2025.

The Fast Company article about homeless community care and the CalMatters article about medical providers building homeless housing suggest Akido has been operating as a care delivery organization (providing actual medical services) as well as a technology company, with the Los Angeles homeless population as a testbed for the most complex clinical scenarios. This dual-entity structure — care delivery and tech licensing — is an important strategic consideration.

## Key Wedge and Differentiation

The wedge is a decade of real-world clinical data and validated AI models trained on complex, underserved patient populations. Most clinical AI companies train on data from academic medical centers or commercially insured populations, which systematically underrepresents the comorbidity patterns, social determinants of health, and medication adherence challenges of underserved populations. Akido's ground-level deployment in homeless care and gig worker health creates training data and clinical validation that competitors working in cleaner patient populations cannot replicate.

The team size of 1,000 people for a 2015-vintage YC company suggests this is an operational healthcare organization with substantial clinical staff, not a pure software company. This operational depth creates trust and regulatory relationships that pure software vendors lack. The combination of clinical credibility, operational infrastructure, and proprietary clinical AI is a uniquely durable competitive position.

## Customer Profile

Akido Labs appears to serve two distinct customer types simultaneously. The first is government and mission-driven healthcare organizations (cities, counties, Medicaid programs, social service organizations) that need technology to extend their reach into underserved populations. The CalAIM program referenced in the CalMatters article represents California's Medicaid reform initiative, which is paying medical providers to deliver housing and social services — exactly the kind of complex, multi-domain coordination that Akido's AI-native approach is designed to enable. The second customer is healthcare providers (physicians, clinics, health systems) who need the AI physician assistant to reduce documentation burden and extend their clinical capacity. The $60M Series for an AI physician assistant suggests the B2B physician tool is the primary commercial scaling vector.

## Business Model and Pricing

The business model is not explicitly disclosed on the website. Given the dual structure of care delivery operations and technology licensing, there are likely multiple revenue streams (inference): government contracts for population health management under Medicaid programs, SaaS licensing fees for the Scope AI physician assistant tool, and potentially shared savings arrangements under value-based care contracts. The $60M raise in May 2025 from investors specifically for the AI physician assistant product suggests the technology licensing business is being scaled separately from the care delivery operations.

## Competitive Landscape

The AI clinical documentation and physician assistant space has become intensely competitive since 2023. Ambient clinical intelligence companies like Nuance (Microsoft), Suki AI, DeepScribe, and Abridge have raised substantial capital for AI-generated clinical notes from audio capture. Cursor Medical and Nabla focus on the European market. Notable Health and Commure focus on administrative automation. The specific Akido differentiation — AI that runs the medical visit from intake to diagnosis rather than simply transcribing audio — positions it in a more ambitious and defensible category than ambient documentation alone. The homeless and gig worker deployment history is genuinely unique and creates a policy and mission credibility that competitors built for commercial insured populations lack.

## Expansion Path

The most natural expansion path is from AI-assisted physician visits to fully autonomous AI-mediated care for lower-acuity conditions, with physician oversight reserved for complex cases. This would dramatically increase the patient-to-physician ratio and could enable care delivery to populations currently entirely unserved. Expansion from Los Angeles's homeless community to similar programs in New York (already evidenced by the WSJ ride-share driver article), Chicago, Houston, and Seattle follows naturally. Federal contracts under CMS value-based care initiatives and potential inclusion in California's CalAIM program at scale represent the most significant revenue expansion opportunity.

## What Is Missing from Public Data

The actual revenue model and pricing for the Scope AI physician assistant product are not publicly disclosed. The structure of the care delivery operations versus the technology company — whether these are separate legal entities, how revenue is allocated, and what margins exist on each — is not evidenced. The specific metrics referenced on the website (500,000+, 245, 96, 620,000) are not labeled, making them uninterpretable. The clinical validation data for Scope AI — accuracy on diagnostic reasoning, safety record, and regulatory status — is not publicly available. The composition of the $60M raise and the post-money valuation are not disclosed.

## Founder Interview Questions

1. The website metrics of 500,000+, 245, 96, and 620,000 are unlabeled. What do these numbers represent, and what is the current patient volume served across all Akido's operations?

2. The company appears to operate as both a care delivery organization and a technology company. What percentage of revenue comes from care delivery contracts versus technology licensing of Scope AI?

3. The WSJ article describes AI-mediated care for New York ride-share drivers. What is the care model — are these virtual visits, in-person at Akido-operated clinics, or at partner locations?

4. Scope AI is described as running medical visits from intake to diagnosis. What is the physician time savings per visit compared to a traditional workflow, and how do you measure clinical quality outcomes?

5. How does Scope AI handle the diagnostic reasoning step — is it a differential diagnosis generator, a clinical decision support tool that flags possibilities, or a protocol-guided recommendation system?

6. The $60M raise was specifically for an AI assistant for doctors. What is the go-to-market strategy for selling to physician practices and health systems, and what does the sales cycle look like?

7. Given your work with the homeless population in LA under CalAIM, what is the payer mix on those patients, and what is the revenue per patient visit in that model?

8. How does your regulatory approach to AI clinical decision support work? Is Scope AI FDA-cleared as a clinical decision support tool, and what are the liability considerations when AI participates in diagnosis?

9. The ambient documentation market (Nuance, Suki, Abridge) is well-funded and growing. How is Scope AI's value proposition differentiated from ambient note generation — why would a physician choose Scope AI over a simpler documentation tool?

10. You have been operating since 2015. What was the company doing in the first seven years before AI capabilities matured enough to support the current product vision, and what did that period of foundational work teach you about healthcare AI deployment?
"""

for slug, content in analyses.items():
    path = os.path.join(BASE, slug, "analysis.md")
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Wrote {slug}")

print("All done with batch 1")
