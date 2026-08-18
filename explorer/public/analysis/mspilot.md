# MSPilot -- VC Investment Memo

**Batch:** YC F25 | **Founded:** 2026 | **Team:** 3 | **Location:** San Francisco, CA
**Tagline:** Turn AI adoption into a recurring revenue line.

---

## 1. Industry Reality and Underlying Pain

The managed service provider (MSP) industry is experiencing structural margin compression. For two decades, MSPs built defensible recurring revenue on helpdesk, endpoint management, network monitoring, and cybersecurity -- services that are increasingly commoditized by cheaper offshore competitors, automation-native RMM platforms, and consolidating software vendors. Gross margins on traditional managed services have declined industry-wide, with mid-market MSPs routinely operating at 30-45% gross margin on their core service lines, down from historical highs. The industry structure is fragmented: tens of thousands of MSPs, most serving 20-300 SMB clients across verticals like law, dental, accounting, healthcare, and field services.

Despite this compression, MSPs hold a uniquely privileged position that no other vendor can replicate: they own the trust relationship and the access credentials to every client's systems. They are the IT department for the SMB market. This trust and integration access makes them the natural distribution channel for any new technology that SMBs need but cannot implement themselves.

AI agents are that technology. SMBs cannot hire AI engineers. They do not know how to prompt, govern, or maintain autonomous agents. They rely on their MSP to evaluate and deploy new technology. The demand signal is already present -- MSPilot cites 7x growth in client AI requests over six months, from roughly 1% of clients asking about AI to 7%, with projections approaching 20% within a year. The problem is that MSPs currently lack the infrastructure to serve this demand systematically. When a client asks for an AI agent, the MSP's only option is a one-off bespoke build that cannot be economically replicated across the rest of the book.

The pain is twofold: MSPs are losing the AI relationship to SaaS vendors who sell AI directly to SMBs, and MSPs cannot convert genuine client demand into a scalable recurring revenue line because no tool exists to build once and deploy across hundreds of tenants.

---

## 2. Why This Problem Deserves a Company Now

Several forces have converged to create a narrow time window where a purpose-built MSP AI platform can establish a defensible position.

**LLM cost-capability crossover.** Model APIs have crossed a cost-per-token threshold where simple agent workflows are economically justifiable even for SMB use cases. A document automation agent for a 5-attorney law firm now generates measurable ROI at commercially viable token costs.

**Client demand inflection.** The 7x demand growth cited by MSPilot tracks with broader market data showing AI awareness reaching mainstream SMB audiences. The clients asking about AI today are the early majority -- the inflection point where demand becomes a systematic channel pressure rather than an edge case.

**Tooling gap at the MSP layer.** The major PSA and RMM vendors (ConnectWise, HaloPSA, NinjaOne) have added AI features within their platforms, but none have built a cross-tenant agent deployment and monetization layer. The gap is structural: these vendors optimize for MSP operations, not for enabling MSPs to resell AI services to their own clients.

**Distribution arbitrage.** MSPs are a superior GTM channel for reaching SMBs -- far more efficient than direct-to-SMB selling. A platform that captures MSPs as distribution partners reaches the SMB market without the CAC of selling to each SMB individually.

**Margin urgency.** The compression narrative gives MSP owners personal motivation to adopt a platform that adds a new premium revenue line, reducing the sales cycle from educational to urgency-driven.

---

## 3. What Customers Did Before

Before MSPilot, MSPs facing client AI demand had three inadequate options.

**Decline or defer.** Tell the client AI is not ready for them, recommend waiting, or suggest they look at Microsoft Copilot independently. This cedes the AI relationship to vendors who sell directly, eroding the MSP's role as the client's technology advisor.

**Build bespoke per tenant.** Hire a developer or engage a consultant to configure an agent for one client -- spending weeks on discovery, integration, and testing -- then bill a one-time project fee. There is no leverage: the next client requires starting over. At $150-200/hour for competent automation developers, even simple agents cost $5,000-$15,000 per client to build and cannot be profitably maintained for SMB budgets.

**Refer to a third party.** Point clients toward Zapier, Make, or a boutique AI vendor -- giving up the service relationship, the billing relationship, and the margin, while training clients to source technology outside the MSP.

None of these approaches converts AI demand into a recurring managed service. The MSP remains reactive, project-based, and outside the AI revenue stream.

---

## 4. Product Mechanics

MSPilot operates as a multi-tenant AI control plane organized around four sequential stages: Surface, Build, Scale, and Monetize.

**Surface.** Vertical-specific opportunity mapping identifies the highest-value, most feasible agent candidates across the MSP's client base. Pre-built templates for legal, dental, accounting, and field services remove the guesswork from client discovery. A co-developed Client Worksheet (with partner Empath) gives MSP account managers a structured framework for leading AI conversations that connect to business outcomes -- efficiency, risk reduction, growth -- rather than opening with technical features.

**Build.** Production-ready agent templates connect to the MSP's own stack and to clients' vertical SMB tools. MSP integrations include the dominant PSA platforms (ConnectWise Manage, HaloPSA, Autotask, Syncro), RMM platforms (NinjaOne, Datto RMM, N-able), documentation tools (IT Glue, Hudu), and Microsoft 365/Azure AD/Teams/SharePoint. Agents are governed, scoped, and auditable by default, with per-tenant roles, approvals, and human-in-the-loop controls where needed.

**Scale.** One agent build deploys across 50-250 tenants in a single click. Per-tenant configuration allows customization -- different guardrails, different data sources, different approval workflows -- without rebuilding from scratch. Centralized monitoring gives the MSP a fleet-level view of all agents across all clients. Updates propagate across all tenants simultaneously, eliminating the maintenance overhead that makes bespoke per-client builds economically untenable.

**Monetize.** Per-tenant, per-agent metering with MSP-controlled markup on tokens and infrastructure. The MSP sets its own margin, and usage data exports cleanly to existing billing tools, creating a new line item on invoices the MSP already controls.

---

## 5. Key Wedge and Differentiation

The primary wedge is MSP-native multi-tenancy -- a structural requirement of the MSP business model that no existing agent builder addresses. Consumer and enterprise agent tools are designed for single-tenant deployments. The entire economic model of MSP service delivery depends on build-once, deploy-many leverage. A platform purpose-built for this requirement creates an architectural moat: any competitor entering the space would need to rebuild multi-tenant deployment, governance, and billing from scratch while also building the MSP-stack integrations that MSPilot already has.

Secondary differentiators include:

- **MSP-native billing mechanics.** Token metering with markup maps directly to how MSPs invoice managed services -- a line item on the existing invoice, not a separate vendor relationship the client manages independently.
- **Existing MSP ecosystem integrations.** Depth across ConnectWise, HaloPSA, NinjaOne, IT Glue, and M365 is table stakes for MSP tooling acceptance. New entrants face a compounding lag in building these integrations.
- **Vertical template library.** Pre-built agents for law, dental, and accounting reduce time-to-first-deployment from weeks to days. The template library quality and breadth compound over time as real-world deployments generate feedback.
- **Managed infrastructure.** MSPilot runs hosting, compute, tokens, and patching -- backed by automation engineers who build and maintain agents alongside MSP teams. The MSP does not need to hire ML or AI engineering talent to offer AI services.

---

## 6. Customer Profile

**Primary buyer.** MSP owners and vCIOs at firms serving 20-300 SMB clients, with concentration in professional services verticals. Annual MSP revenue in the $1M-$20M range. Already operating ConnectWise, HaloPSA, or equivalent PSA. Experiencing margin pressure on traditional managed services and actively seeking new revenue lines.

**Champion.** The MSP owner or a senior technical account manager already fielding AI questions from clients and lacking a systematic response. Motivated by urgency -- losing the AI conversation to SaaS vendors selling directly to their clients.

**Ideal early client.** An MSP with strong vertical concentration (e.g., 60% law firm clients) who can immediately leverage the legal agent template library without needing custom builds. Concentration in a single vertical maximizes the build-once, deploy-many economics.

**End beneficiary.** SMB clients who receive AI automation delivered, governed, and maintained by their existing IT partner -- without hiring anyone new or managing a new vendor relationship.

---

## 7. Business Model and Pricing

MSPilot charges a per-active-tenant monthly fee structured so the MSP earns significantly more than they pay. Pricing is not publicly disclosed (requires a demo), which is standard for MSP tooling. The positioning -- "you earn far more than you pay us" and "our fee is always a fraction of what you bill" -- suggests a per-tenant fee likely in the range of $20-$100/month per active tenant, with MSPs billing clients 2-5x that amount for the AI service line.

The model creates two revenue streams: a predictable per-tenant subscription fee and a usage-driven component that scales with client AI adoption. Month-to-month with no cancellation fees reduces initial adoption friction. The MSP markup structure aligns incentives well: the more value MSPilot creates for end clients, the more the MSP can charge, and the more MSPilot earns. Neither party extracts value from the other.

---

## 8. Competitive Landscape

**Microsoft Copilot for M365.** The most visible AI offering in the SMB/MSP channel. Copilot is single-tenant, priced per user, not designed for cross-tenant MSP management, and not extensible into vertical-specific automation workflows. MSPs can resell Copilot licenses through the CSP program but cannot build a differentiated service around it. Microsoft's channel relationship creates a meaningful risk: if Microsoft adds MSP-native agent governance to CSP tooling, it would be a significant competitive threat given distribution scale.

**Zapier / Make / n8n.** General-purpose automation tools capable of building agent-like workflows. Require per-tenant setup, engineering expertise, and have no MSP-native billing or governance layer. Not a direct competitor in the MSP channel today, but represent the DIY alternative MSPs with technical staff might attempt.

**ConnectWise / Datto native automation.** Automation features built into existing MSP platforms. Limited to their own ecosystem and not designed as a client-facing monetization layer.

**Vertical AI point solutions.** Clio, Harvey AI, and Dentrix AI sell directly to the SMB, bypassing the MSP -- the exact dynamic MSPilot is designed to prevent.

**White-label AI platforms.** Emerging competitors could attempt a similar model. Defensibility depends on depth of MSP-stack integrations, template library quality, and first-mover customer relationships.

---

## 9. Expansion Path

**Horizontal -- more verticals.** Starting with law, dental, and accounting, the template library expands to healthcare, field services, non-profits, manufacturing, and education. Each new vertical opens incremental TAM without changing the core platform. Deployed agent data in each vertical improves future template quality through a data flywheel.

**Vertical -- deeper platform per MSP.** As MSPs deploy more agents and generate usage data, MSPilot can surface increasingly intelligent recommendations: which agents have the highest ROI, which client segments are under-automated, what new templates would drive adoption. This positions MSPilot as a strategic advisor, not just infrastructure.

**Platform extension.** Over time, MSPilot could expand from AI agents into broader MSP service automation -- quoting, onboarding, compliance monitoring -- using AI agent revenue as the wedge to become a broader operating layer for MSP businesses.

**Agent marketplace.** At scale, a marketplace where third-party builders publish vertical templates would extend MSPilot's moat significantly -- mirroring the Salesforce AppExchange model for the MSP channel.

**International.** The MSP model is global. UK, Australia, Canada, and Western Europe have substantial MSP markets with similar vertical concentrations and margin pressures.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count.** No disclosed ARR, no disclosed MSP customer count, no client testimonials or logos. Given the company was founded in 2026 and is in F25 batch, it may be pre-revenue or very early revenue.
- **Pricing specifics.** Per-tenant fee not disclosed. Unit economics for both MSPilot and the MSP are opaque, making it impossible to model the revenue opportunity.
- **Agent quality and reliability.** No performance benchmarks, error rate data, or reliability metrics are publicly disclosed. Quality across diverse tenants is the core product claim.
- **Infrastructure cost structure.** MSPilot manages hosting, tokens, and compute. Gross margins depend on LLM API costs and hosting efficiency, which are not disclosed.
- **Empath partnership.** The Client Worksheet is co-developed with Empath. The nature of this relationship -- referral, revenue share, integration, equity -- is unclear.
- **Integration depth.** The integrations list is broad, but it is unclear which are live and production-grade vs. on the roadmap. Claimed coverage and actual coverage can diverge significantly at an early stage.
- **Multi-tenancy at scale validation.** The build-once, deploy-many architectural claim has not been publicly validated against real deployments with meaningfully different client configurations.

---

## 11. Founder Interview Questions

1. How many MSPs are currently paying customers, and what is the average number of active tenants they have deployed on the platform? What do early retention metrics look like at both the MSP level and the end-client level?

2. Multi-tenant deployment is the core architectural claim -- how do you ensure an agent that works correctly for one law firm also performs reliably across 50 different law firms with different document workflows, different software versions, and different staff behaviors?

3. What is your actual gross margin after LLM API costs, hosting, and the fractional automation engineer support model? At what MSP count does the human support model break, and what is your plan to automate that layer?

4. Paul shipped coding extensions to 1.5 million developers -- how is that experience with developer distribution and product-led growth informing how you think about MSP onboarding, template quality, and the self-serve vs. sales-assist motion?

5. Microsoft's CSP program gives them direct distribution into every MSP. If Microsoft adds native AI agent management and billing to their MSP tooling, what is your defensible position against that threat?

6. Which integrations on your list are actually live and production-grade today, and which are on the roadmap? For the live ones, which PSA or RMM integration has the most depth, and what specific agent workflows does it enable?

7. Your how-to-sell-ai content and Client Worksheet suggest MSPs struggle to initiate AI conversations with clients. How much of your go-to-market effort is educational vs. direct product selling, and does that educational overhead extend the sales cycle in a way that affects your CAC?

8. The MSP channel is relationship-driven and conference-centric -- IT Nation, DattoCon, ASCII Summit. What is your current channel strategy, and do you have distribution partnerships with any distributor, vendor partner, or MSP peer group?

9. Regulated verticals (law, healthcare, dental) require HIPAA BAA coverage, SOC 2, and in some cases state bar data privacy compliance. What compliance certifications does MSPilot currently hold, and what is the timeline for those you do not yet have?

10. Given the extremely early stage, what does the founding team consider the single biggest unvalidated assumption in the business model -- the one thing that, if wrong, would require the most significant pivot?
