# Investment Memo: Prox

**Batch:** F25 | **Stage:** Early | **Location:** San Francisco, CA | **Team:** 7 | **Founded:** 2025

---

## 1. Industry Reality and Underlying Pain

Manufacturers of complex physical products -- HVAC systems, industrial heaters, CNC machines, EV charging stations, agricultural equipment, powersports vehicles, firearms, construction equipment -- sit on enormous accumulated technical knowledge that is almost entirely inaccessible to the people who need it most. The knowledge exists: it lives in 48-page installation manuals, wiring schematics, compatibility matrices, fitment tables, spec sheets, and in the heads of senior technicians who have serviced these products for 20 years.

The access problem is real and costly. A field technician holding a faulty part calls back to the office and waits on hold while someone hunts through a PDF binder. A dealer at a counter loses a sale because they cannot quickly configure the right product variant for a customer application. A customer abandons a product page because no one can answer whether the unit they are considering is compatible with their electrical panel. A new hire takes 18 months to reach competence because training depends on shadowing the one expert who knows the legacy product line.

These are not edge cases. They are the operational reality for tens of thousands of manufacturers whose products require domain expertise to sell, install, service, and troubleshoot. The cost is measured in lost deals, slower service resolution, expensive human support headcount, and irreplaceable knowledge walking out the door as the senior generation retires.

---

## 2. Why This Problem Deserves a Company Now

The LLM capability gap is closing on technical knowledge. The first generation of LLMs hallucinated on product-specific technical details, could not reason from wiring diagrams, and lacked the spatial reasoning needed to guide an installation. Multimodal models capable of processing images, PDFs, schematics, and CAD representations -- combined with retrieval-augmented generation grounded in the actual manual -- change this calculus fundamentally.

No adequate previous solution exists. Unlike customer support for simple products (where Zendesk and Intercom work well), no horizontally successful product serves the complex physical product support segment. This is a greenfield market.

The knowledge retirement crisis is forcing action. The aging of the Baby Boomer generation creates an acute urgency: manufacturers are watching irreplaceable technical expertise exit through retirement with no system to capture it.

Investor backing signals market conviction. Backed by YC, Bloomberg Beta, and investors from OpenAI and Microsoft.

---

## 3. What Customers Did Before

Manufacturers and dealer networks have addressed the technical knowledge access problem through: static documentation (printed or PDF manuals that require customers and technicians to search manually through poorly formatted documents), human support hotlines (manufacturer technical support teams staffed by domain experts earning $60,000-$100,000+, creating queue bottlenecks and representing knowledge that leaves with each departing employee), dealer training programs (in-person or online training that cannot cover every product variant or edge case), field service dispatch at $150-$300 per hour plus travel, and tribal knowledge networks (informal Slack channels and WhatsApp groups that are unsearchable and undocumented).

General-purpose AI tools (ChatGPT, Claude) have been attempted by early adopters but fail because base models lack product-specific knowledge and cannot cite to the relevant manual section.

---

## 4. Product Mechanics

Prox builds a multimodal AI product specialist -- deployed as a company-branded agent -- that ingests a manufacturer technical documentation corpus and surfaces answers across every channel where customers, dealers, and internal teams operate.

Knowledge ingestion: Customers upload PDFs, spec sheets, install guides, fitment tables via a self-serve platform, or provide a URL list for automated crawling. Prox processes these into a structured knowledge graph that understands product hierarchies, compatibility relationships, and procedural dependencies.

Multimodal presentation layer: For each product type, Prox pre-generates structured answer formats: troubleshooter (symptom to cited fix), product selector (spec requirements to right SKU), sizing calculator (flow and temperature inputs to model recommendation), step-by-step guide with diagrams, kit builder (parts configuration to quote), and product card (specs at a glance). This is a key differentiator -- the agent does not return a wall of text.

Deployment surfaces: The same knowledge agent deploys to the manufacturer product page, dealer portal, internal Slack or Teams, and via MCP integration into ChatGPT and Claude. Citations always link back to the specific manual page.

Security posture: SOC 2 Type II certified, tenant-isolated database, TLS 1.3 upload, role-based access with per-product and per-doc-type permissions, and a written data exit clause.

---

## 5. Key Wedge and Differentiation

Pre-generated visual answer types: General-purpose RAG over PDFs returns text excerpts. Prox pre-generates troubleshooters, sizing calculators, kit builders, and step-by-step guides tailored to each product type. This is a significant UX differentiation that general-purpose vector search cannot replicate without product-specific engineering.

Multimodal knowledge graph building: The hardest technical problem in this market is not finding the answer in a PDF -- it is reasoning about a wiring schematic, understanding which terminal connects to which, and explaining it in a way that maps to the specific configuration the technician is looking at. Prox stated focus on SOTA knowledge engines for spatial and product-specific reasoning is the correct long-term technical differentiator.

Citation integrity: Every answer is cited to the specific manual page. This is non-negotiable in a market where incorrect technical guidance can cause property damage, personal injury, or regulatory non-compliance.

Founder operator credibility: Gregory Makodzeba grew up in a family distribution business -- the exact go-to-market environment where complex physical product support is most acute. Dima Yanovsky MIT engineering background provides the technical counterpart.

---

## 6. Customer Profile

Primary beachhead: Mid-size manufacturers ($20M-$500M revenue) in powersports, HVAC, agricultural equipment, firearms, and construction equipment with dealer or distribution networks that require technical support and product knowledge enablement. These companies have the documentation depth to make the AI useful and the channel complexity to make human-only support expensive.

Secondary: EV charging station manufacturers and industrial equipment OEMs where the support knowledge is highly specialized, regulatory complexity is high (electrical codes, installation standards), and the human expert bottleneck is acutest.

Dealer networks as concurrent customers: The dealer at the counter is a direct end user of the Prox-deployed agent. If Prox creates direct dealer value (faster answers, fewer lost sales), dealers become an organic demand signal back to the manufacturer.

Internal teams: Engineers, service staff, and new hires who use the internal deployment of the same knowledge agent for onboarding and knowledge retention.

---

## 7. Business Model and Pricing

Not publicly disclosed. Based on deployment model and comparable technical AI platforms, likely structure: SaaS subscription per product catalog, priced per product line or per number of active manuals ingested, with a base platform fee and per-query or per-seat overage. Enterprise SaaS ACV in this category likely ranges from $20K-$150K per year depending on catalog size and deployment surfaces. An implementation fee for initial catalog setup and a per-surface pricing model (manufacturer pays for product page deployment, dealer portal access, internal team deployment as separate tiers) could increase ACV significantly.

With 7 employees and F25 vintage, the company is pre-revenue or in early paid pilot stage.

---

## 8. Competitive Landscape

Direct competitors include Mavenoid (technical product support AI for consumer electronics and industrial equipment; strongest existing competitor in the most adjacent category; well-funded from Creandum and Bessemer with named customers in consumer electronics and power tools), Shelf.io (enterprise AI search and knowledge management, horizontal not manufacturer-specific), Yext (enterprise knowledge graph for multi-location businesses, horizontal with less technical depth), and Inbenta (NLP-based customer support for technical products using older generation technology).

Indirect competitors include ServiceMax and Salesforce Field Service (field service management platforms with knowledge base components), Confluence and Notion with AI (internal knowledge management tools used for documentation, adequate for text search but inadequate for multimodal technical reasoning), and general-purpose AI with RAG implementations (Azure OpenAI, Vertex AI in-house builds that require significant internal engineering and lack the manufacturer-specific visual answer layer).

Key differentiation vs. Mavenoid: Prox explicit focus on complex physical products vs. Mavenoid consumer electronics orientation, multimodal visual answer generation, and pre-sales configurator capability (product selector, sizing calculator, kit builder) positions it more deeply in the pre-sale and installation lifecycle.

---

## 9. Expansion Path

Phase 1: Land manufacturers in 2-3 core verticals (powersports, HVAC, construction equipment) with full-catalog ingestion and multi-surface deployment. Build case studies with measurable outcomes (reduced support calls, increased dealer conversion, faster new hire ramp).

Phase 2: The knowledge graph as an asset. Once Prox has ingested catalogs across dozens of manufacturers in a vertical, the cross-product compatibility reasoning becomes a unique capability -- a dealer-facing multi-brand knowledge layer that no single manufacturer can provide.

Phase 3: Voice support layer. The company description references expressive voice support as a capability goal -- an AI phone agent for technical support calls currently served entirely by expensive human experts.

Phase 4: OEM data licensing. Compatibility matrices, fitment tables, and specification data across large product catalogs become valuable structured datasets that aftermarket parts retailers, insurance companies, and fleet operators would pay for.

---

## 10. What Is Missing from Public Data

Revenue and customer count: No disclosure. With F25 vintage and 7 employees, the company is likely in pilot or early revenue stage.

Technical validation of spatial reasoning claims: The vision of a multimodal agent that can draw wiring schemes and process incoming videos from a technician in the field is aspirational. Current deployment capability vs. roadmap capability is unclear from public materials.

Mavenoid competitive differentiation in practice: How Prox positions against Mavenoid in competitive deals, and whether they have displaced Mavenoid or won in greenfield situations.

Dealer adoption dynamics: Whether deployed dealer portal agents are actually used by counter staff, or whether they sit unused after manufacturer deployment. End-user adoption is the most important leading indicator of product value.

ChamSys lighting equipment reference: The website image references ChamSys MagicQ MQ500M+ (a professional lighting console), suggesting Prox may have a customer or pilot in professional AV and lighting equipment.

---

## 11. Founder Interview Questions

1. What is the current accuracy rate of your AI agent on technical questions that require reasoning from wiring schematics or spatial diagrams -- not just text extraction from manuals -- and how do you measure it?
2. Who is your first paying customer, in which vertical, and what does the commercial arrangement look like?
3. How does Prox handle the case where the customer question requires knowledge that spans multiple products or manufacturers -- for example, a compatibility question about a third-party accessory not made by your customer?
4. You describe building a multimodal agent that can draw wiring schemes -- is this a live capability in your current product or a roadmap item, and what is the technical approach?
5. How do you compete against Mavenoid when they come up in deals -- what is your differentiation argument, and where does Mavenoid win?
6. Dealer counter staff adoption is the critical success factor for the dealer portal deployment -- what does your usage data show about whether counter staff actually query the agent during customer interactions?
7. What is your pricing model, and what is the ACV of your first 3-5 commercial arrangements?
8. The product description mentions processing incoming videos from a technician in the field -- what is the technical architecture for real-time video analysis, and is that in production or on the roadmap?
9. How do you handle knowledge freshness -- when a manufacturer releases a new product or issues a service bulletin, how quickly does the agent knowledge update, and who initiates that process?
10. What is the specific technical challenge in building the knowledge graph for complex physical products that you believe is hardest to replicate, and what is your current solution approach?
