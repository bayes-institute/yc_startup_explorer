# Mireye -- VC Investment Memo

**Batch:** S26 | **Founded:** 2026 | **Location:** San Francisco, CA | **Team:** 2 | **Status:** Active

---

## 1. Industry Reality and Underlying Pain

AI agents are increasingly being deployed to make decisions that touch the physical world -- siting data centers, underwriting insurance policies, screening real estate collateral, evaluating renewable energy projects. These decisions require accurate, sourced, up-to-date geospatial and environmental data. The problem is that this data is catastrophically fragmented. Land ownership lives in GIS systems maintained by thousands of individual counties. Flood risk data lives in FEMA's portal. Power grid information is in utility portals. Demographic and economic data is in Census tables. Environmental and ecological data is in EPA and USFWS databases. Natural hazard information spans NOAA, NREL, USGS, and state agencies.

Every one of these sources was designed for a human analyst to manually query, download, and synthesize -- not for an AI agent to call programmatically. When an agent today tries to answer a question like screen this parcel for data center siting, it either hallucinates an answer based on training data, fails gracefully but unhelpfully, or requires a human to manually pull from six separate government portals and paste the results in. None of these outcomes is acceptable for production AI workflows.

---

## 2. Why This Problem Deserves a Company Now

The AI agent ecosystem has matured to the point where autonomous agents are making consequential real-world decisions at scale in industries like insurance, real estate, energy, and infrastructure. The demand for real-time, cited, machine-readable physical world data is not a future problem -- it is an active bottleneck for organizations deploying agents today.

Model Context Protocol (MCP), launched by Anthropic and rapidly adopted across the AI ecosystem, has created a standard interface for agents to call external data sources. Mireye's MCP integration means that any Claude, ChatGPT, Gemini, Cursor, Grok, or custom agent can call Mireye natively without custom integration work. The timing aligns with the MCP standard achieving broad adoption in 2025 and 2026.

The analogy to the early web search era is apt: just as the web needed to be indexed and made queryable to become useful, the physical world needs to be indexed and made queryable for AI agents to operate in it reliably. No incumbent has done this at the API level with citations and agent-optimized output formats.

---

## 3. What Customers Did Before

Before Mireye, organizations building physical-world AI workflows had three unsatisfying options. They manually integrated each government data source independently -- building scrapers, parsers, and update pipelines for USGS, FEMA, NOAA, and others, a process requiring significant engineering investment and ongoing maintenance as government data formats change. They used traditional GIS software like Esri ArcGIS or QGIS, which is designed for human analysts, not API-callable agents. Or they licensed data from commercial providers like CoreLogic, CoStar, or Verisk -- expensive, slow to update, and not designed for the programmatic per-call economics that agent workflows require.

None of these approaches produce cited, typed, confidence-scored data responses optimized for agent consumption. They all require human interpretation as a final step.

---

## 4. Product Mechanics

Mireye provides a single REST API and MCP server that gives AI agents access to a catalog of physical-world data fields sourced from 85+ authoritative sources. The core product has four primary capabilities.

Geocoding converts a US street address to a canonical coordinate with confidence scoring, refusing low-quality matches rather than guessing. Lookup resolves an address or coordinate to its full administrative stack -- county, census tract, congressional district, metro, timezone, elevation, flood status -- in a single call. Fields returns cited values for any named data field (or preset collection of fields) at any US location, with source name, source URL, fetched timestamp, and confidence level attached to every response. Proximity measures drive-time distances to curated infrastructure sets (airports, substations, power plants, rail, ports) across the US and Canada.

A field request system allows customers to order new data fields -- if the field exists in the catalog, it is returned with a cited sample; if it is a gap, it is queued for research, built, and made available to all future callers. This creates a compounding catalog that improves with usage.

Pricing is credit-based: Free tier (5,000 credits/month, no card required), Build ($19/month, 25,000 credits), Growth ($99/month, 120,000 credits), Enterprise (custom). Credits are $1.00 per 1,000 on all plans, and each endpoint has a published credit cost.

---

## 5. Key Wedge and Differentiation

Mireye's primary differentiation is citation architecture. Every field in every response carries a source name, source URL, fetched_at timestamp, and confidence level. This is not a nice-to-have -- it is a requirement for agent workflows in regulated industries where the answer must be auditable. An insurance underwriter or mortgage lender using an AI agent to assess property risk cannot accept an answer without knowing where it came from and when it was fetched. Competitors that provide geospatial data as bulk exports or static APIs do not solve this problem.

The second differentiator is MCP integration. By being MCP-native at launch, Mireye embeds itself into the agent infrastructure layer rather than requiring customers to build a custom integration. Any agent platform that supports MCP can call Mireye out of the box.

The third differentiator is the aggregation of 85+ sources into a single API with a unified credit-based pricing model. The alternative -- licensing each source separately and building integration infrastructure -- is an engineering project of significant scale for any individual buyer.

---

## 6. Customer Profile

There are two distinct customer segments. The first is builders of physical-world AI agents: startups, enterprise AI teams, and infrastructure software companies building applications requiring real-world location data. The second is the vertical end-market deploying these agents: real estate and proptech companies, renewable energy developers, insurance carriers and MGAs, commercial lenders, data center developers, and government contractors.

The use cases cataloged on the site -- data center siting (power, flood, terrain, interconnection queue), renewable energy siting (slope, irradiance, interconnect, land cover), insurance underwriting (flood zone, wind speed, coast distance), mortgage and title (elevation, coastal proximity, wetland intersection), residential land diligence, and commercial lending collateral assessment -- are each multi-hundred-billion-dollar segments with clear economic incentive to automate risk screening.

---

## 7. Business Model and Pricing

The credit-based model is well-suited to API infrastructure. It aligns price with value delivered (each call costs a fixed, predictable number of credits), creates expansion revenue as agent workflows scale, and allows customers to start at zero marginal cost with the free tier. The published per-endpoint credit cost creates pricing transparency that enterprise buyers appreciate in contract negotiations.

The field request system is a clever flywheel: customers who need a field that does not exist pay implicitly through their plan subscription to have it built, and the resulting field becomes available to all subsequent callers at the same credit cost. This means the catalog improves with usage and the marginal cost of each new customer decreases as the catalog grows.

Enterprise pricing with custom volumes, rate limits, and SLAs targets the high-value use cases (insurance carriers running millions of policy addresses through the API annually) where usage-based pricing at scale becomes a significant revenue stream.

---

## 8. Competitive Landscape

The competitive set includes traditional geospatial data providers (Esri, CoreLogic, Verisk, First Street Foundation for flood specifically), government data aggregators (various GIS SaaS platforms), and the emerging AI-native geo data layer. No direct competitor has publicly launched with MCP integration and a citation-first architecture designed for AI agent consumption.

The incumbents -- CoreLogic, Verisk, Esri -- have deep data libraries and enterprise relationships but were not built for agent-callable, per-field, credit-based consumption. Migrating them to an agent-native API model would require significant architectural investment. They are more likely to be potential acquirers than agile competitors in the near term.

The more immediate competitive risk is Google or Microsoft adding geospatial data layers to their AI agent platforms, or a well-funded startup replicating the catalog from public sources.

---

## 9. Expansion Path

Geographic expansion beyond the US is the most obvious path. The current catalog is US-only for most data fields, with drive-time analysis covering Canada. European, Asian, and Latin American physical world data (climate risk, land use, infrastructure siting) is equally fragmented and increasingly demanded by global AI agent builders. Each new geography is a catalog-building investment that, once complete, has near-zero marginal cost per additional query.

Vertical depth -- developing premium presets for specific industries (insurance underwriting packages, data center siting packages, mortgage disclosure packages) -- would increase the credit cost per workflow and provide higher-margin enterprise products that bundle data with analysis rather than raw field returns.

A third expansion vector is becoming the data enrichment layer for AI agent platforms -- partnering with Claude, Copilot, or Gemini at the platform level to be the default physical world tool rather than an integration that individual developers discover and add.

---

## 10. What Is Missing from Public Data

Mireye is newly launched (S26 batch, 2026) and has minimal public data on adoption. There are no disclosed customer names, usage statistics, or revenue figures. The catalog of 85+ sources is listed by agency name but the coverage, freshness, and reliability of each source is not independently verified. The small team size raises questions about organizational capacity for catalog maintenance and enterprise customer support. The field request system has no public data on how many requests have been fulfilled or the average turnaround time. It is also unclear how Mireye handles licensing for commercially licensed data sources (e.g., Regrid parcel data, Overture) within its credit pricing.

---

## 11. Founder Interview Questions

1. You list 85 authoritative sources in your catalog -- how many of those are live and queryable today versus planned for future integration, and what is the data freshness and update cadence for your highest-demand fields like FEMA flood maps and USDA cropland?

2. The field request system is a compelling flywheel -- how many field requests have been submitted and fulfilled since launch, and what is your average time from request submission to live catalog field?

3. Mireye includes both fully open federal data and commercially licensed sources like Regrid -- how does the licensing for commercially licensed data interact with your credit pricing, and are there any usage restrictions that affect enterprise customers running millions of queries?

4. You are currently a two-person team indexing the physical world across 85+ sources -- what is the infrastructure and engineering cost of maintaining catalog freshness, and how does that scale as you add new sources and geographies?

5. The MCP integration is a strong distribution channel -- which AI agent platforms and enterprise customers have you seen adopt the MCP integration, and what usage patterns are emerging from agent-driven queries versus direct API calls?

6. Your largest use cases -- insurance underwriting and commercial real estate -- involve regulated decisions with potential liability. How are your enterprise customers thinking about auditing and liability when an AI agent uses Mireye data in a coverage or lending decision?

7. What is your current annualized revenue run rate, and what is the distribution of revenue across your pricing tiers -- are you seeing adoption primarily from individual developers, startups, or enterprises?

8. Google has extensive geospatial infrastructure through Google Maps Platform, and Microsoft has Azure Maps -- how do you think about the risk that one of these platforms creates an MCP-native geospatial data layer that competes directly with Mireye?

9. You explicitly refuse geocoding matches that are low confidence rather than returning an estimated result -- how do customers handle refusals in production workflows, and what is your current refusal rate on incoming geocoding requests?

10. The index every inch of the earth mission implies global coverage -- what is your roadmap and capital requirement for expanding beyond the US, and which geographies are you targeting first?
