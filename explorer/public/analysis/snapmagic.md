# SnapMagic — VC Investment Memo

**Batch:** S15 | **Stage:** Mature Early-Stage | **HQ:** San Francisco, CA | **Team:** 23

---

## 1. Industry Reality and Underlying Pain

Electronics design is one of the most painstaking, detail-intensive professions in engineering. The process of designing a printed circuit board (PCB) requires selecting electronic components from millions of options, obtaining accurate CAD models (schematic symbols and PCB footprints) for each selected part, placing and routing those components on a board, and validating the design against electrical, thermal, and manufacturing constraints. The component CAD model step — creating or finding an accurate schematic symbol and PCB footprint for a specific part — is a notorious time sink that can take hours per component when done from scratch.

The problem is structural: there are millions of distinct electronic components from thousands of manufacturers, each with slightly different pin configurations, package sizes, and tolerances. Component manufacturers historically did not provide standardized digital CAD models; instead, engineers had to read datasheets (PDFs with tables and diagrams) and manually translate them into their CAD tool's proprietary format. There are over 20 major PCB design tools on the market (Altium, KiCad, Eagle, OrCAD, EasyEDA, Fusion 360, etc.), each with incompatible file formats. Engineers at Apple, McLaren, and SpaceX are solving the same tedious translation problem as a hobbyist working on an Arduino project.

---

## 2. Why This Problem Deserves a Company Now

**AI has unlocked automatic CAD model generation.** SnapMagic's AI-assisted design tool uses computer vision and OCR to interpret component datasheets and automatically generate schematic symbols and PCB footprints — a process that previously took hours per component can now take minutes.

**The component library network effect is now defensible at scale.** SnapMagic (formerly SnapEDA) has accumulated CAD models for millions of components, used by 1.5-2 million engineers globally, with 4 million+ CAD model downloads per year. This is a data moat that took a decade to build.

**LLM-based circuit design assistance is now technically feasible.** The company's Design 2 product — described as auto-completing circuit board designs with helpful recommendations and allowing engineers to interact with their design in natural language — represents the application of LLM capabilities to circuit design. This is analogous to GitHub Copilot for code, but for hardware.

**Semiconductor shortage created acute demand for component alternatives.** VentureBeat covered SnapEDA specifically helping manufacturers find alternate chips during the 2020-2023 shortage — demonstrating that the platform's value extends beyond initial design into supply chain resilience.

---

## 3. What Customers Did Before

**Manual datasheet interpretation:** Engineers read PDF datasheets, extracted pin numbers, tolerances, and package dimensions, and manually entered this data into their PCB design tool. Hours of work per new component; error-prone.

**OEM component portals:** Some manufacturers (Texas Instruments, Analog Devices) provide CAD models for their own components directly — but only for their own parts, in limited tool formats, with variable quality.

**Ultra Librarian, SamacSys:** Direct competitors — component library aggregators that provide CAD models. These services exist but have historically had coverage gaps and quality issues. SamacSys has been integrated into Mouser and DigiKey as an embedded library service.

**Internal component libraries:** Large companies (Apple, Lockheed, Boeing) have dedicated teams building and maintaining internal component libraries — extremely expensive, redundant with industry-wide effort.

**Waiting:** Engineers waiting for a critical component CAD model to be created, blocking the design from proceeding.

---

## 4. Product Mechanics

SnapMagic operates across three distinct product lines:

**SnapEDA (Part Selection and Library):** The original and flagship product. A search engine for electronic component CAD models — engineers search by part number, component type, or manufacturer, find the pre-made schematic symbol and PCB footprint, and download it directly into their PCB design tool. Covers millions of components, compatible with 20+ PCB tools.

**AI CAD Model Generation:** Using computer vision and OCR, SnapMagic reads a component datasheet and automatically generates the schematic symbol and PCB footprint. Described as saving hours compared to manual creation. A 24-hour custom model turnaround service also exists.

**Design 2 (AI Circuit Design Assistant):** Auto-completes circuit board designs with recommendations; allows engineers to interact with their design in natural language. Currently on a waiting list — not yet generally available.

**SnapMagic Store:** Pricing and availability data for electronic components across hundreds of distributors.

**SnapInsights (B2B Analytics for Component Suppliers):** A separate product line selling analytics to component manufacturers — showing how engineers are discovering their parts, which products are getting design-ins, and competitive benchmarking. Trusted by Vishay, TE Connectivity, Murata, TDK, Quectel, and others.

**Syndication:** Distributing component CAD models to distributors (DigiKey, Mouser), PCB design tools, and media sites.

---

## 5. Key Wedge and Differentiation

**Scale of the existing component library.** Having CAD models for millions of components, built over 10+ years, is a substantial data moat. New entrants face a cold-start problem.

**Network effects on both sides of a two-sided marketplace.** Engineers use SnapMagic because it has the parts they need; component suppliers pay for SnapInsights and syndication because SnapMagic has the engineers. This is a classic marketplace flywheel.

**Multi-tool compatibility.** Supporting 20+ PCB design tools means SnapMagic is the neutral infrastructure layer that no single tool vendor can replicate for competitive reasons.

**Design-in as the metric that matters.** Over 80% of engineers purchase the component they download from SnapMagic. Component manufacturers pay for this because a design-in is worth thousands of dollars in future revenue over the product's lifetime.

**Early mover in AI-assisted electronics design.** The pivot from SnapEDA to SnapMagic and the October 2023 TechCrunch article positions the company as the first significant AI player in electronics design. The brand recognition and distribution among 1.5M+ engineers means the AI product launches into a warm audience.

---

## 6. Customer Profile

**Free/Freemium — Engineers:** 1.5-2M engineers globally who use the component library to find and download CAD models. This includes professionals at Apple, McLaren Applied, and large aerospace/defense companies, as well as hobbyists and students.

**B2B — Component Suppliers (SnapInsights + Syndication):** Vishay, TE Connectivity, Murata, TDK, Quectel, Omron, Abracon — the world's major passive and active component manufacturers. Decision-maker: VP Marketing or Head of Product at component manufacturer.

**B2B — PCB Design Tool Vendors and Distributors:** Embedding SnapMagic's component library directly into PCB design tools or distributor sites (DigiKey, Mouser) as an integrated search experience.

**Emerging — Enterprise Design Teams:** Large companies with sophisticated PCB design teams who need AI-assisted design recommendations at scale.

---

## 7. Business Model and Pricing

SnapMagic operates a multi-sided monetization model:

**Freemium consumer (engineer side):** Free component library access with premium subscription for advanced features, priority model creation, and unlimited downloads.

**B2B supplier analytics (SnapInsights):** Annual subscription from component manufacturers for analytics on design-in activity. Given the named customers (Vishay, TE, Murata), these are likely $50K-$500K+ annual contracts.

**B2B syndication:** Fees for distributing component CAD models to distributors, PCB tools, and media sites.

**Custom model creation:** Per-model fees for custom schematic symbol and PCB footprint creation.

**Emerging — AI Design Tool:** The Design 2 product (currently waitlisted) will likely be a subscription product for professional engineers.

The business model is intelligently layered: the free library creates scale and data; the supplier-side B2B products monetize the data and distribution network; the AI design tool is the next high-value layer.

---

## 8. Competitive Landscape

| Competitor | Approach | Limitation |
|---|---|---|
| SamacSys | Component library aggregator; embedded in DigiKey/Mouser | Strong distributor integration; no AI design tool |
| Ultra Librarian | Component library with CAD downloads | Older platform; less consumer-facing; no AI |
| Altium 365 / Octopart | Altium-owned component search and management | Tied to Altium ecosystem; not tool-agnostic |
| PartQuest (Zuken) | Component search for Zuken tools | Niche; limited to Zuken ecosystem |

The most interesting competitive dynamic is whether a general-purpose AI coding tool (Cursor, Copilot) could expand into hardware design. Schematic and PCB design files are increasingly text-based (KiCad uses human-readable formats) — making LLM-based design assistance more tractable than it was when proprietary binary formats dominated.

The primary moat question: can SamacSys or a large distributor (DigiKey, Mouser) replicate SnapMagic's AI design capabilities? They have the component data, but SnapMagic has the engineer community, the AI development roadmap, and the neutral multi-tool positioning.

---

## 9. Expansion Path

**Near-term:** General availability of Design 2 (the AI circuit design assistant) is the highest-leverage near-term move. Converting the 1.5M engineer user base from passive library users to active AI design tool users would dramatically increase engagement and monetization.

**Medium-term:** Enterprise agreements with large EMS (electronics manufacturing services) companies and OEMs who are designing thousands of PCBs per year.

**Component alternatives and supply chain intelligence:** A Supply Chain Intelligence product — integrated with distributor pricing and availability data — could command premium pricing.

**Long-term:** Becoming the operating system for electronics design. If SnapMagic can establish Design 2 as the AI design tool that works across all PCB tools, the network effect of being the cross-tool neutral layer is enormous.

**International:** Electronics design is global — Japan, Korea, Taiwan, Germany, and Israel all have dense electronics engineering communities.

---

## 10. What Is Missing from Public Data

- Revenue breakdown between consumer (premium subscriptions), B2B supplier analytics, and custom model creation — the relative scale of each is undisclosed.
- Design 2 (AI circuit assistant) status: The product is on a waiting list; unclear whether any customers are live and what the monetization model will be.
- Competitive intensity from SamacSys: SamacSys is deeply embedded in DigiKey and Mouser. SnapMagic's response to this integration is not publicly discussed.
- Funding history and total capital raised: The YC S15 batch was over a decade ago. Whether the company has raised external capital since then is not disclosed.
- Natasha Baker (founder/CEO) background: Founder bio is not publicly available in scraped data.
- AI design tool accuracy and capability: The Design 2 product is described in aspirational terms; no benchmarks, accuracy claims, or user testimonials are available.

---

## 11. Founder Interview Questions

1. SnapMagic has been operating since S15 (2015) — can you walk through the revenue trajectory over the last 10 years, including when the business became profitable (if it has), what the current ARR is, and how the shift from SnapEDA to SnapMagic has affected revenue mix?

2. SamacSys has deeply embedded its component library into DigiKey and Mouser — the two largest electronics distributors in the world. How do you think about that distribution advantage, and what is your strategy to maintain or grow the engineer user base relative to a competitor embedded in the default download experience?

3. Design 2 (the AI circuit design assistant) is the most exciting new product — what is the current status, how many engineers are on the waiting list, what does the product actually do today in concrete terms, and what is the pricing model you are testing?

4. Over 80% of engineers purchase the component they download from SnapMagic — this is an extraordinary design-in rate. How do you measure this, and how does this insight influence your monetization strategy with component suppliers?

5. The SnapInsights product (analytics for component suppliers) is trusted by Vishay, Murata, TE Connectivity, and others — what is the average contract value, how many paying supplier customers do you have, and what is the net revenue retention as suppliers experience the ROI of design-in analytics?

6. AI coding tools (Cursor, GitHub Copilot) are becoming the standard for software engineering. What is the equivalent for electronics design — and specifically, how does SnapMagic's AI circuit assistant differ from what an engineer could already do by pasting their schematic file into Claude or GPT-4o?

7. The component library took 10+ years to build. How does your AI model generation product change the supply-side economics — can you now generate accurate CAD models for new components in minutes rather than days, and if so, does that erode or strengthen your moat?

8. Your Crunchbase profile and the S15 batch suggest external fundraising history. What is your current funding status, total capital raised, and how much runway do you have?

9. The electronics design ecosystem is global — Japan, Korea, Taiwan, and Germany all have significant engineering communities. What is the geographic breakdown of your 1.5M users, and are there specific markets where SnapMagic has strong organic traction that you have not yet formally pursued?

10. If you look 5 years out, what does SnapMagic look like: is the primary value proposition the component library (expanded by AI generation), the AI design tool (Design 2), the supplier analytics platform (SnapInsights), or something new that you have not publicly announced yet?
