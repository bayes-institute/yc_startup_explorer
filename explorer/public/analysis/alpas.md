# Alpas — VC Analyst Investment Memo

**YC Batch:** W21 | **Location:** Berlin, Germany | **Category:** Supply Chain / Procurement
**Team:** 5 | **Founded:** 2020 | **Website:** https://alpas.ai/
**Data Confidence:** Medium — Website crawled with substantive marketing content; no pricing page or customer case studies available publicly.

---

## Industry Reality and Underlying Pain

Procurement in mid and large-cap manufacturing companies is one of the most structurally broken back-office functions in global industry. The core problem is supplier discovery: when a procurement team needs to source a specialized mechanical part or engineering service, finding qualified suppliers is astonishingly manual. Workflows involve trawling through trade directories like ThomasNet, Kompass, or Wer liefert was (WLW), reaching out to contacts in a rolodex, and relying heavily on colleagues' institutional memory. The average sourcing cycle for a new supplier category runs weeks to months — not because the market lacks suppliers, but because procurement professionals lack tools to efficiently identify, screen, and benchmark them.

The pain compounds in three ways. First, supplier risk has become existential. The COVID-19 pandemic exposed single-source dependencies in spectacular fashion, and Russia's invasion of Ukraine added geopolitical fragility to European supply chains that companies had not modeled. Alpas explicitly names both crises on its homepage as environmental context that makes its solution urgent. Second, procurement is chronically understaffed relative to the number of supplier relationships it manages. The team managing current supply shortages has no slack to proactively scout alternative suppliers for the next crisis. Third, traditional supplier databases are static: they capture who a supplier is, not how they perform against benchmarks today, what their risk profile looks like dynamically, or where comparable alternatives exist globally.

The geographic dimension matters significantly here. German manufacturing is deeply export-dependent and has supply chains stretching into Eastern Europe, China, and increasingly Southeast Asia. Geopolitical risk across these corridors is a daily operational concern for procurement directors at Mittelstand companies. Yet these companies rarely have the analytics infrastructure that a top-tier global OEM has — they are large enough to have complex supply chains but not large enough to have purpose-built supply chain intelligence teams.

## Why This Problem Deserves a Company Now

Three enabling conditions converged around 2020-2022. First, ML-based entity resolution and web scraping have matured to the point where a small team can aggregate and normalize supplier data at global scale without expensive human analysts. Second, the supply chain disruptions of 2020-2022 created unprecedented willingness-to-pay among procurement departments that previously resisted buying software tools. Buyers who would have said "we'll evaluate this next budget cycle" became buyers saying "we need this now." Third, the German Supply Chain Due Diligence Act (enacted 2021) created legal compliance mandates for large companies to audit their supply chains, converting a nice-to-have into a must-have for companies above certain revenue thresholds.

## What Customers Did Before

Before Alpas, procurement teams relied on a patchwork of inadequate alternatives. Trade directories like Kompass and WLW provided static supplier listings with minimal verification and no benchmarking capability. Consulting firms such as McKinsey, Kloepfel, and inverto were hired for one-time assessments at significant cost — a typical sourcing project runs six figures in consulting fees, prohibitive for recurring use. Internal procurement teams maintained Excel-based supplier databases that were perpetually stale. RFQ processes were broadcast to known suppliers rather than scoped to discover new ones. Dun and Bradstreet credit reports offered supplier risk signals but lacked supply chain topology mapping and geopolitical risk integration that modern sourcing requires.

## Product Mechanics

Based on crawled website content, Alpas delivers a 360-degree supplier view through an AI-driven platform operating in three modes. First, supplier discovery: customers specify sourcing requirements (mechanical, electrical, or chemical parts; engineering services) with technical and commercial parameters, and Alpas returns a ranked list of candidate suppliers from its global database. The claim of finding suppliers 10x faster implies discovery compressed from weeks to a single platform session. Second, supplier benchmarking: the platform compares shortlisted suppliers against one another and against global benchmarks across pricing, capability, geography, certification, and quality metrics. Third, supplier monitoring: ongoing tracking of the supplier base, flagging financial distress signals, certification lapses, or geopolitical events affecting supplier geographies. The ML methodology likely involves models trained on procurement transaction data and supplier capability signals scraped from public sources. Specific model architecture details are not available in public data.

## Key Wedge and Differentiation

Alpas combines three things that traditional tools handle separately: supplier discovery (finding new suppliers), benchmarking (comparing them commercially), and risk monitoring (ongoing geopolitical and supplier-specific scoring). Traditional tools are either pure databases with no intelligence layer, or risk platforms that monitor existing supply chains but do not help discover new ones, or consulting firms that do both but episodically and at high cost. The Germany-Europe angle is a meaningful wedge — US-centric supplier databases have weak coverage of European and Asian supplier ecosystems. Founder Isabel Poppek's background in mechanical engineering and finance suggests domain credibility with engineering-led procurement buyers (inference).

## Customer Profile

The target customer is mid and large-cap manufacturing companies buying mechanical, electrical, and chemical parts and engineering services. The economic buyer is the CPO or VP of Procurement — concerned with cost reduction, risk management, and compliance. The user is the category manager or sourcing specialist running day-to-day workflows. The claimed 57% savings on procurement spend, if validated, represents a compelling ROI story. Annual contract value is likely in the range of EUR 30,000-150,000 per enterprise customer (inference), with the sales cycle involving procurement leadership, IT, and legal.

## Business Model and Pricing

Pricing details are not publicly available. Based on the enterprise SaaS model implied by the product, Alpas almost certainly sells annual subscriptions to procurement teams, priced on a per-seat, per-supplier-monitored, or platform-access basis (inference). The schedule-a-call CTA and focus on large companies indicates no self-serve purchasing. A services component for initial supplier database onboarding is plausible given the customer segment.

## Competitive Landscape

In supplier discovery: ThomasNet (strong in the US, weak in Europe), Kompass (European trade directory without ML layer), Wer liefert was (Germany-specific, traditional). In supply chain risk monitoring: Resilinc and Riskmethods (acquired by Jaggaer) are established vendors focused on monitoring existing supply chains. Jaggaer and Coupa are large procurement suite vendors with some supplier management functionality but historically underinvested in AI-driven discovery. Scoutbee was the most direct comparable — a Hamburg-based AI-powered supplier discovery startup acquired by Jaggaer in 2022. This validates the market while strengthening a well-capitalized incumbent. The key gap Alpas claims versus all of these is the combination of discovery, benchmarking, and ongoing monitoring with superior European supplier data coverage.

## Expansion Path

The natural expansion is geographic deepening (more granular supplier data in Eastern Europe, Southeast Asia, and Latin America as supply chains relocate) and vertical deepening (moving beyond mechanical/electrical/chemical to semiconductors, specialty chemicals, food ingredients). A second dimension is regulatory compliance tooling — with supply chain due diligence laws expanding to EU level via CSRD and CSDDD, there is a growing market for supply chain transparency tools that a supplier discovery database is well-positioned to serve. Partnerships with procurement consulting firms as implementation and referral channels could accelerate enterprise penetration without proportional sales cost.

## What Is Missing from Public Data

Customer references and case studies are not publicly available, making it impossible to validate the 57% procurement spend savings claim. Specific ML methodology and data sourcing strategy are not described. Revenue scale and growth trajectory are not disclosed. The competitive dynamics with Scoutbee/Jaggaer post-acquisition are not addressed publicly. Team composition beyond founders is not detailed — with a team of 5, the capacity to build, sell, and support an enterprise platform simultaneously warrants scrutiny.

## Founder Interview Questions

1. What is the primary data source for your supplier database — are you scraping public sources, acquiring licensed data, or building proprietary data through customer usage? How do you maintain data freshness?
2. You claim 57% savings on procurement spend. Can you walk through a specific customer example including baseline spend, what Alpas found, and how savings were realized?
3. Scoutbee was acquired by Jaggaer in 2022. How do you differentiate from Jaggaer's supplier discovery module today?
4. How do you win against incumbent procurement suite vendors when procurement teams have existing contracts with them?
5. With a team of 5, what is your current capacity for simultaneous enterprise accounts? What is the ceiling without adding headcount?
6. What percentage of current customers are outside Germany, and what does internationalization look like?
7. What is the typical sales cycle length and deal size? Are you seeing expansion within accounts?
8. How do you handle transfer of supplier intelligence between customers — does usage data improve the model for others, and how do you manage data privacy?
9. Are you positioning Alpas as a compliance tool, a cost optimization tool, or both — and which is the more reliable purchasing trigger?
10. What is your current ARR, and what were the primary growth drivers in the last 12 months?
