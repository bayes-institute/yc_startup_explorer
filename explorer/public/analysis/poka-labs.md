# Investment Memo: Poka Labs

**Batch:** S24 | **Founded:** 2023 | **Team:** 5 | **Location:** San Francisco, CA
**Tagline:** Helping industrial manufacturers win deals fast, at the right price.

---

## 1. Industry Reality and Underlying Pain

Chemical manufacturing is a relationship-intensive, complexity-dense industry where commercial operations have changed little in decades. Sales reps at specialty chemical companies operate in an environment where pricing and quoting are not systematic activities but tribal ones. Prices live in spreadsheets, in employees' heads, in decades-old ERP configurations, and in email chains between account managers and customers. A single Request for Quotation (RFQ) might involve cross-referencing a customer's purchase history, a product's current raw material cost, a negotiated rate set two years ago, and an unwritten rule about how far that particular customer can be pushed on margin before they walk.

The pain is acute on three fronts. First, speed: customers send RFQs and expect responses within hours, but reps managing hundreds of SKUs across dozens of accounts simply cannot synthesize all the relevant data fast enough. Slow quotes lose deals. Second, margin leakage: without consistent pricing rules, reps under pressure discount to close, and the company bleeds margin at scale with no visibility into where or why. Third, institutional knowledge concentration: when an experienced rep leaves, they take years of pricing intuitions, customer negotiation patterns, and product substitution knowledge with them.

Industrial B2B is particularly complex because customers do not submit clean, structured purchase orders. They email PDFs with hand-scrawled product codes, reference old part numbers, use informal product names, and attach images of labels. Parsing these inputs and matching them to the right products and price tiers is time-consuming, error-prone, and cannot be automated without deep domain-specific capability.

---

## 2. Why This Problem Deserves a Company Now

Three forces have converged to make this moment ripe. First, large language models have reached a capability threshold where they can reliably parse unstructured industrial documents -- CAS numbers, chemical grades, vague product descriptions -- and map them to SKU catalogs with expert-level accuracy. This was not commercially feasible before 2023. Second, the integration layer for messy enterprise data has matured: modern ERP connectors, CRM APIs, and document ingestion pipelines can be assembled without multi-year IT projects. Third, manufacturers are facing margin pressure from commodity cost volatility that makes pricing discipline existentially important, not merely operationally nice.

The specialty chemicals vertical has massive scale. The US chemical industry alone generates over $600B in annual output, and companies in the $10M-$500M revenue range are large enough to have real commercial complexity but too small to have invested in proper CPQ (Configure-Price-Quote) infrastructure.

---

## 3. What Customers Did Before

Before Poka Labs, commercial operations at chemical manufacturers ran on a patchwork of:

- **Excel/Google Sheets pricing matrices** updated manually, often monthly, that reps consulted individually with no enforcement mechanism
- **ERP pricing modules** (SAP, Oracle, Epicor) configured for structured inputs that do not reflect the actual negotiated complexity of the customer relationship
- **Individual rep judgment** applied inconsistently, with senior reps carrying institutional knowledge that creates key-person risk
- **Email-based RFQ workflows** that required reps to manually parse each request, look up pricing, check margin rules with managers, and draft quotes by hand -- a process taking hours or days
- **CRM systems** used to log activity but not to actually generate commercial intelligence

The status quo is tolerable for small companies with one or two experienced people who know the book cold. It becomes a serious liability as companies scale, add product lines, onboard new reps, or face high rep turnover.

---

## 4. Product Mechanics

Poka Labs operates as an AI-native commercial operations layer that connects to a manufacturer's existing data stack without displacement. The product architecture works in four stages:

**Connect:** Poka ingests data from ERP systems, CRM platforms, email inboxes, and pricing spreadsheets. Critically, it does not require data cleanup or migration -- the system is designed to handle messy, inconsistent, partially structured enterprise data.

**Learn:** The platform builds a working model of the business -- product catalog (including grades, substitutions, and equivalencies), customer-specific pricing rules, negotiation patterns, margin thresholds, and the approval hierarchy for exceptions.

**Run:** Long-running AI agents continuously handle three core functions:
- *Price Setting*: Track raw material cost trends, flag when catalog prices are out of alignment, and recommend repricing across the catalog
- *Quoting Automation*: Parse inbound RFQ emails (including PDFs, inline images, CAS numbers, vague descriptions), route to the appropriate rep, apply pricing rules, and draft the outbound quote
- *Guided Selling*: Surface TCO analysis, cross-sell recommendations, and margin defense talking points at the rep level

**Review:** Humans remain in the loop for high-value decisions. The system flags quotes above margin threshold exceptions and surfaces approval workflows in a one-click interface.

The 24/7 nature of the agents is noteworthy -- international customers in different time zones can receive automated quote responses outside business hours, a meaningful competitive advantage for manufacturer sales teams.

---

## 5. Key Wedge and Differentiation

The core wedge is the combination of domain-specific document parsing and the ability to encode tribal knowledge. Most CPQ vendors require structured data inputs and clean product catalogs -- requirements that fail immediately in specialty chemicals where product descriptions are inconsistent, customer communications are unstructured, and pricing logic lives in people's heads.

Poka Labs' differentiation rests on:

1. **Unstructured document expertise**: Parsing CAS numbers, chemical grades, quantities, and pricing from emails, PDF attachments, and inline images is technically hard and domain-specific. This creates early defensibility against horizontal tools.

2. **Tribal knowledge capture**: The ability to encode negotiation patterns, customer-specific rate histories, and approval logic that no standard ERP or CRM captures is a deep data moat -- and the longer a customer runs on the platform, the richer and more accurate this model becomes.

3. **Non-disruptive integration**: The no rip-and-replace positioning lowers the sales cycle barrier significantly. IT-heavy implementations are a common reason CPQ projects fail; Poka Labs sidesteps this.

4. **Founder domain depth**: CEO Malay Shah has direct operational experience in specialty chemicals -- plants in the US, Germany, and China, work deploying analytics that saved tens of millions. This is not a generalist team guessing at the vertical; they have lived the pain.

---

## 6. Customer Profile

**Primary buyer:** VP of Sales or Chief Commercial Officer at specialty chemical manufacturers. Secondarily, the Head of Sales Operations or Pricing Manager.

**Company size:** $10M to $1B+ in annual revenue, with strong fit in the $20M-$200M segment where commercial complexity is high but IT investment in CPQ infrastructure is minimal.

**Firmographic profile:** US-based specialty chemical manufacturers with sales teams of 5-50 reps, moderate SKU complexity (hundreds to thousands of products), and B2B customer relationships requiring negotiated pricing.

**Adjacent fit:** The platform's positioning as an industrial B2B commercial operations tool suggests natural extension to adjacent specialty verticals -- plastics, coatings, adhesives, industrial gases, lubricants -- that share the same quoting complexity and tribal knowledge problem.

---

## 7. Business Model and Pricing

Public pricing is not disclosed. Based on the product scope and target customer profile, the likely model is:

**SaaS subscription** with pricing tiers based on revenue processed, number of active users (reps), or seats. Given the platform's value proposition is directly tied to margin defense and revenue acceleration, pricing could also include a usage component tied to quote volume or a performance-based element tied to margins protected or deals won.

For a chemical manufacturer doing $50M in revenue, if the platform defends 1% of gross margin (a conservative assumption), that represents $500K in annual value. A $50-$150K ARR price point would represent a 10-30x ROI, a commercially strong value narrative.

Given a team of 5 at S24 stage, the company is likely in early revenue with a handful of design-partner customers and is building toward a repeatable sales motion.

---

## 8. Competitive Landscape

**Horizontal CPQ vendors** (Salesforce CPQ, Conga, PROS, Vendavo): These tools address pricing and quoting at the enterprise level but are built for structured, catalog-driven sales environments. They require months of implementation, clean data, and significant IT involvement -- fundamentally misaligned with how specialty chemical companies operate.

**ERP pricing modules** (SAP, Oracle): Deeply embedded but serve as systems of record, not intelligence layers. They calculate prices according to configured rules but cannot parse an emailed RFQ or encode tribal knowledge.

**General AI sales tools** (Gong, Outreach, Clay): These operate at the top-of-funnel or conversation-intelligence layer and do not address the commercial operations/pricing/quoting workflow.

**Specialty chemical ERP vendors**: Focused on inventory, compliance, and order management -- not commercial intelligence.

The competitive position is strong in the near term because the intersection of specialty chemicals domain knowledge, unstructured document parsing, and tribal knowledge encoding is genuinely novel. The risk is that horizontal AI agents add industrial modes that approximate this over a 2-3 year horizon.

---

## 9. Expansion Path

**Vertical expansion within chemicals:** Move from one product line or division at a customer to full commercial operations across all lines. Land-and-expand is a natural motion given that the value compounds as more pricing data and customer behavior flows through the system.

**Adjacent specialty industrials:** Plastics, adhesives, coatings, industrial gases, lubricants, and specialty metals share the same RFQ-driven, relationship-intensive commercial model.

**Upstream in the workflow:** Currently the wedge is quoting and pricing. Natural expansion moves toward demand forecasting, contract management, and eventually a full-stack commercial intelligence platform including renewal management and competitive displacement alerts.

**The data moat play:** As Poka Labs processes more transactions across more customers, the platform accumulates market-level pricing intelligence -- a private data set of what chemical products sell for at what margins under what conditions. This is potentially a separate, high-value data product over a 5-10 year horizon.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count**: No publicly disclosed ARR, number of paying customers, or design partners. Critical to assess commercial traction.
- **Churn and retention metrics**: Given the sticky tribal-knowledge-encoding proposition, retention should be high -- but unverified.
- **Integration depth and technical moat**: How deeply does the ERP integration actually go? Is there a proprietary data layer being built, or is this an API aggregation play that larger incumbents could replicate?
- **Sales cycle length and ACV**: What does a typical deal look like? Who champions it internally, who blocks it, and how long does it take to close?
- **Competitive win/loss**: Against what alternatives does Poka Labs win, and why?
- **Pricing model details**: Is there a performance component, and if so, how is attribution handled?
- **Geographic and vertical distribution of customers**: Are early customers concentrated in one sub-vertical or diverse across specialty segments?

---

## 11. Founder Interview Questions

1. Malay, you spent your career in specialty chemicals before HBS -- can you walk us through the most painful pricing or quoting experience you personally witnessed, and how that shaped the exact product you are building?

2. How do you handle the tribal knowledge capture problem in practice -- specifically, when the best pricing intuition lives in a senior rep's head and they are skeptical of AI tools, how do you get that knowledge into the system?

3. What does your current customer engagement look like -- how many paying customers, at what ARR, and what did the sales process look like to land them?

4. The no rip-and-replace positioning is compelling for reducing friction, but does it also cap the depth of data you can access? Are there situations where the lack of deep ERP integration limits what your agents can actually do?

5. Where does the agent hand off to a human, and how do customers react when the agent gets it wrong on a high-value quote? What is your error rate and how do you measure it?

6. How do you think about the competitive threat from Salesforce CPQ or PROS adding an AI layer specifically for specialty chemicals -- what would it take for them to replicate your tribal knowledge encoding capability?

7. Your launch description mentions the modern operating system for chemical manufacturing -- is the vision to stay within commercial operations, or do you intend to expand into production planning, procurement, or compliance over time?

8. The chemical industry has long sales cycles and conservative IT buyers. What has your sales motion looked like so far -- who do you sell to, how long does it take, and what is the typical barrier to closure?

9. Given Andrew's background in optimization software for mobility companies and data infrastructure at Meta, how has the technical architecture been shaped by that experience -- and what is the core technical differentiation you have built that a well-funded competitor could not replicate quickly?

10. What does success look like at the end of the next 18 months -- in terms of customer count, ARR, and product milestones -- and what is the single biggest risk to getting there?
