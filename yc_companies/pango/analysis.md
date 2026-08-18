# Pango — Investment Memo

**Batch:** S26 | **Stage:** Pre-seed/Seed | **Location:** Stockholm, Sweden | **Team Size:** 5
**Tagline:** Agentic OS for e-commerce operations

---

## 1. Executive Summary

Pango is building an AI-native operating system for e-commerce back-office operations — specifically targeting the logistics trifecta of shipping, tracking, and returns. The platform unifies 100+ carriers into a single orchestration layer, deploys AI agents to automate routine operations (routing, exception handling, return processing), and gives e-commerce teams a unified data foundation for their entire logistics operation. Founded in 2025, accepted to YC S26, Pango is an early-stage company addressing a clear and demonstrably painful problem: e-commerce logistics is fragmented, expensive to manage, and increasingly the primary source of customer experience failures. The founders bring complementary profiles — an e-commerce operator (Steve Rahimi, entrepreneur since age 17) and a deep technical builder (Lukasz Reszczynski, proven at $1.5B+ quote volume at Partfiniti).

---

## 2. Problem & Market Opportunity

### The Problem

E-commerce companies face a logistics operational nightmare that compounds with scale:

- **Carrier fragmentation:** Most mid-market and enterprise e-commerce companies use 5–20+ carriers (FedEx, UPS, DHL, local last-mile providers). Each has separate APIs, tracking formats, rate structures, and exception handling workflows
- **Returns complexity:** Return rates of 15–40% in categories like apparel and electronics require dedicated operational infrastructure; most companies handle returns manually or with duct-taped systems
- **Customer experience failures:** Late deliveries, lost packages, and poor return experiences are the #1 driver of e-commerce churn; 85% of online shoppers cite delivery experience as a key repeat purchase driver
- **Manual operations:** Routing decisions, exception handling, customer communications, and return authorization are largely manual — requiring large operations teams that do not scale

The result: growing e-commerce companies find that logistics operations become a disproportionate drain on headcount, margin, and customer satisfaction as they scale past $10M–$50M GMV.

### Market Size

- **Global e-commerce logistics market:** $770B in 2023, projected to reach $1.6T by 2030
- **Logistics software (TMS/OMS):** $5B+ market, growing 15% annually
- **Addressable segment (mid-market e-commerce, $5M–$500M GMV):** Tens of thousands of companies in this range, globally, who are too large for simple carrier integrations but too small to build custom logistics technology
- **Returns processing:** A $890B annual problem in the US alone (NRF estimate); returns software is a fast-growing adjacent category

---

## 3. Product & Technology

Pango positions as a unified platform across three core categories:

**Shipping & Carrier Orchestration:**
- Single integration point for 100+ carriers
- AI-powered routing: rate shopping, carrier selection based on delivery time/cost/reliability optimization
- Automated label generation and bulk processing
- Warehouse and fulfillment coordination across multiple locations

**Tracking & Customer Experience:**
- Branded tracking pages with real-time carrier status updates
- Proactive notifications to customers on delays or exceptions
- Cross-sell opportunities embedded in tracking touchpoints
- Full operational observability from a single dashboard

**Returns Management:**
- Automated return authorization and label generation
- Return-to-revenue conversion: exchanges, store credit, and re-sale workflows
- Return analytics to identify SKU-level and supplier-level return patterns

**AI Agents:**
- Agentic automation of routine tasks: routing shipments, processing returns, resolving carrier exceptions
- Triage engine: AI handles routine cases, escalates edge cases to human operators
- A/B testing of checkout delivery options (estimated delivery dates, carrier choices)
- Natural language analysis and forecasting across the logistics data set

The product architecture — unifying carrier data, warehouse data, and shop system data into a single source of truth — is the key enabling layer for the AI agents to operate reliably. Without a clean, unified data foundation, agentic automation is brittle.

---

## 4. Business Model

Pango likely monetizes through:

- **SaaS platform fee:** Monthly subscription per merchant, likely tiered by shipment volume or GMV
- **Transaction/shipment fees:** Per-shipment fee or percentage of carrier spend processed through the platform
- **Carrier partnerships:** Negotiated bulk rates with carriers; Pango passes some savings to merchants while retaining a spread
- **Premium features:** Advanced analytics, A/B testing, and AI agent features as higher-tier subscription add-ons

The carrier rate negotiation model is particularly interesting: at sufficient volume, Pango can negotiate rates below what individual merchants can access, becoming a value-add rather than just a cost center.

---

## 5. Traction & Metrics

Pango is a very early-stage company (founded 2025, YC S26 — the current batch). Public traction data is limited:

- Company website is live with full product descriptions and customer testimonials ("The platform puts our deliveries, tracking and returns on autopilot")
- At least one customer testimonial visible, suggesting live customer usage
- YC S26 acceptance validates the thesis and team quality

Key questions for diligence: Number of live merchant customers, GMV processed, shipment volume, revenue run rate, and churn.

---

## 6. Competitive Landscape

**Direct competitors (logistics platforms/TMS):**
- **ShipBob** — fulfillment-focused; does not cover carrier orchestration broadly
- **EasyPost** — carrier API aggregator; technical tool, not a full operational platform
- **ShipStation** — shipping management for e-commerce; large installed base but limited AI/automation
- **Shippo** — similar to ShipStation; SMB-focused
- **Loop Returns** — returns-focused platform (Shopify ecosystem)
- **AfterShip** — tracking and returns; strong in tracking, growing in returns
- **Netsuite WMS / Manhattan Associates** — enterprise-grade; expensive and complex

**European-specific context:**
- **Sendcloud** (Netherlands) — strong European SMB shipping platform; direct competitor in European markets
- **Outvio** — Southern European logistics platform
- **Ingrid** (Sweden) — checkout delivery experience platform; partial competitor

**Pango differentiation:**
1. AI-agent layer for automation is genuinely differentiated from legacy TMS vendors
2. Full-stack coverage (shipping + tracking + returns) vs. point solutions
3. European market focus (Stockholm headquarters) provides regulatory and carrier-relationship advantage in EU
4. Agentic automation framing resonates with modern e-commerce operators who are AI-native

The risk is that AfterShip, ShipStation, or a well-funded European competitor adds AI/agent features to their existing installed base.

---

## 7. Team Assessment

**Steve Rahimi (Co-founder)**
E-commerce entrepreneur since age 17; 7 years of building and scaling in e-commerce and tech. This is directly relevant — he has lived the operational pain of logistics fragmentation as an operator, which is the best origin story for a logistics software company. Founder-market fit is strong.

**Lukasz Reszczynski (Co-founder)**
Lead Developer at Partfiniti where he created a patented configurator that powered $1.5B+ in product quotes for Accu-Tech ($300M revenue company). Acting CTO for several companies. Led delivery infrastructure development for a UK restaurant chain. MSc in Astrophysics from Liverpool John Moores, started a PhD in Molecular Biology at University of Vienna before dropping out to start Pango.

Lukasz is an unusual technical profile — elite academic background (MSc Astrophysics), proven commercial impact ($1.5B+ quote volume), and experience in delivery infrastructure specifically. The breadth and cross-domain capability is a strong signal for someone who will need to build complex systems integrations across hundreds of carrier APIs.

**Assessment:** Strong founder-market fit for Steve (operator perspective); strong technical capability for Lukasz. YC partner Gustaf Alstromer (consumer/growth expert, former Airbnb) is the group partner — unusual for a logistics company but may reflect the consumer-facing tracking/CX angle of the product. Team of 5 is appropriate for early-stage; the key next hires are likely in enterprise sales and carrier partnerships.

---

## 8. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Competition from entrenched players (ShipStation, AfterShip) adding AI features | High | AI-native architecture vs. bolted-on AI; full-stack vs. point solution positioning |
| Carrier API integration complexity — 100+ carriers with different APIs, rate structures, and exception handling | High | Lukasz has delivery infrastructure experience; this is a real technical moat once built |
| Sales cycle and customer acquisition — mid-market e-commerce requires direct sales | Medium | Steve has operator network; YC network provides warm intros |
| European market fragmentation — each country has different carrier preferences and regulations | Medium | Stockholm base provides EU credibility; start with key markets (UK, Germany, Nordics) |
| Unit economics on carrier rate negotiation — carriers may resist bulk rate agreements with a small player | Medium | Volume commitments and co-marketing partnerships as leverage |
| Very early stage — limited evidence of product-market fit | Medium | YC acceptance and at least one live customer is a positive signal |

---

## 9. Go-to-Market Strategy

Pango's target customer is mid-market e-commerce brands ($5M–$200M GMV) who have outgrown simple shipping solutions but cannot afford or justify enterprise TMS systems. These companies have:
- 5–20+ carrier relationships to manage
- 1,000–50,000 shipments per month
- Growing returns volume (10–30% of orders)
- Small operations teams struggling with manual exception handling

**Acquisition channels:**
- Direct outreach to e-commerce operators via founder network (Steve's background)
- Shopify/WooCommerce app ecosystem (significant distribution leverage)
- E-commerce trade shows and communities (NRF, Shop Talk, Seamless)
- Agency partnerships (e-commerce agencies recommending the platform to their clients)

**Geographic focus:**
- Sweden/Nordics as home market (founder advantage, carrier relationships)
- UK and Germany as primary expansion markets (largest e-commerce markets in Europe)
- US expansion as a longer-term target (much more competitive market)

---

## 10. Financial Projections / Unit Economics

*Note: Pango is very early stage. Projections are illustrative.*

**Target customer profile:**
- Mid-market e-commerce brand: 5,000 shipments/month at $15 average shipping cost = $75K/month carrier spend
- Platform fee: $300–$1,500/month depending on volume tier
- Carrier spread: 2–5% on carrier spend negotiated through Pango = $1,500–$3,750/month per customer

**Unit economics:**
- Revenue per customer: $1,800–$5,250/month ($21K–$63K ARR per customer)
- CAC: Estimated $5,000–$15,000 with direct sales
- Payback period: 3–6 months
- NRR potential: High — logistics software is sticky once integrated with ERP/WMS/shop system

**Scale scenario:**
- 100 mid-market customers = $2.1M–$6.3M ARR
- 500 mid-market customers = $10.5M–$31.5M ARR

---

## 11. Investment Thesis

Pango is a well-timed bet on the AI-native re-platforming of e-commerce logistics operations. The problem is real, validated by a decade of pain for every e-commerce company that has tried to manage multiple carriers and rising return rates. The founding team brings complementary operator and technical profiles with direct relevant experience. The AI-agent positioning is differentiated from legacy TMS vendors, who are adding AI features onto architectures not designed for it — while Pango is building AI-native from the ground up.

The key conviction drivers are: (1) founder-market fit is strong (Steve lived the pain as an operator), (2) the technical moat of carrier integrations is real and defensible once built, (3) the full-stack approach (shipping + tracking + returns) is the correct long-term positioning even though it requires broader GTM, and (4) European market entry is appropriate given the team and the relative lack of AI-native competition vs. the US market.

**Key diligence items:** Live customer count and NPS, current shipment volume on platform, carrier partnership status, roadmap for Shopify/WooCommerce app store presence, and GTM plan for UK/Germany expansion.

---

## 10 Questions for the Founders

1. How many live merchant customers are on the platform today, how much shipment volume are you processing, and what is your monthly revenue run rate?

2. Steve, you have been an e-commerce entrepreneur since 17. Walk us through the specific operational pain that led you to start Pango — what problem did you experience firsthand that you knew needed to be solved?

3. The carrier integration layer — 100+ carriers — is technically complex and time-consuming to build. Where are you today on carrier coverage, and what is your prioritization framework for expanding coverage?

4. AfterShip has tracking and returns, ShipStation has shipping management, and both are well-funded with large installed bases. What is your honest assessment of their AI roadmaps, and why will e-commerce operators choose Pango over adding their features?

5. How do you think about geographic expansion — do you go deep in the Nordics first, or do you prioritize UK and Germany as larger markets? What is the sequencing logic?

6. The AI agent story is central to your pitch. Can you show us a specific example of an agent taking an autonomous action — routing a shipment or processing a return — that would have required a human operator before? What is the actual automation rate today?

7. Returns are a massive opportunity but also a complex operational problem (fraud, condition assessment, restocking). How far does your returns product go — do you handle the physical logistics of returns, or only the digital workflow?

8. What does your carrier rate negotiation look like today — have you signed any preferred carrier agreements, and what volume threshold do you need to reach to negotiate meaningfully better rates than individual merchants can access?

9. Gustaf Alstromer is your YC group partner. He is known for consumer/growth expertise (Airbnb). How has that been valuable for a logistics infrastructure company, and what specific guidance has he given you on GTM?

10. You are 5 people in Stockholm. What are the first 3 hires you make with your next funding round, and why those roles specifically?
