# Stockline — Investment Memo

**Batch:** S25 | **Stage:** Seed | **Location:** Paris, France | **Team:** 2
**Tagline:** AI-native ERP for food wholesalers
**Website:** stockline.ai

---

## 1. Industry Reality and Underlying Pain

Food wholesale is one of the most operationally intensive and least digitized verticals in commerce. A mid-size fish, meat, or produce wholesaler may process hundreds of inbound orders daily — by phone, WhatsApp, fax, email, and verbal request — each requiring manual transcription into an order management system, manual stock checks, manual invoicing, and manual delivery scheduling. The margin in food wholesale is thin (often 3-8% gross), the volume is high, and the labor required to run the back office is substantial relative to the revenue it supports.

Existing ERP software (Sage, Dynamics, industry-specific tools) was designed in an era when the expectation was that humans would handle all data entry and process management. These systems are transaction ledgers, not intelligent operators. They record what happened; they do not anticipate, route, or execute. The result is that a typical food wholesaler employs multiple people whose primary job is reading messages and typing them into software — a job that is error-prone, expensive, and deeply unsatisfying.

A customer calls at 6 AM to order 40 cases of salmon, a different cut than usual, for delivery Thursday not Friday. Getting that right, into the system, with the correct pricing, inventory check, and delivery slot, requires a human who is alert, fluent, and fast. Multiply by 300 orders a day and the labor cost alone is material.

---

## 2. Why This Problem Deserves a Company Now

Large language models and voice AI have reached the accuracy threshold necessary to handle the ambiguity inherent in food wholesale order entry: informal language, variable product specifications, frequent exceptions, and relationship-aware pricing. This threshold was not crossed two years ago — the error rate was too high and the liability of mistakes was too significant for food businesses operating on thin margins.

Simultaneously, food wholesale is experiencing labor market pressure. Finding reliable people to staff back-office operations at 5 AM is increasingly difficult and expensive, particularly in European markets with high minimum wages and tight labor pools.

The combination of capable AI and labor scarcity creates the first viable window to sell a genuinely AI-native ERP — not a legacy system with an AI feature bolted on, but a system where AI agents are the primary operators and humans are supervisors.

---

## 3. What Customers Did Before

Before Stockline, food wholesalers managed operations through:

- **Legacy ERP software** (Sage, industry-specific tools) requiring complete manual data entry
- **Phone and WhatsApp orders** transcribed by hand by an order entry clerk, often a full-time FTE
- **Paper-based workflows** in smaller operations — handwritten order sheets, fax confirmations
- **Excel spreadsheets** for inventory tracking, disconnected from the ERP and requiring double-entry
- **Informal verbal systems** where experienced staff carry critical knowledge in their heads, creating key-person dependency

Staff turnover in food wholesale back offices means recurring retraining costs, recurring errors, and recurring operational disruption.

---

## 4. Product Mechanics

Stockline positions as an AI-native ERP where AI agents perform the repetitive operational tasks that previously required human labor. The primary initial use case is order entry automation:

1. **Multi-channel ingest**: Captures orders from voice calls, WhatsApp, email, and other channels.
2. **AI interpretation**: Parses the incoming order, resolves ambiguities (product variants, quantity units, delivery timing), and checks against current inventory and customer-specific pricing.
3. **ERP population**: Enters the interpreted order without human intervention for standard orders. Exceptions and ambiguous cases are flagged for human review.
4. **Downstream coordination**: Triggers downstream processes — picking lists, delivery scheduling, invoicing — that in traditional ERPs also require manual steps.

The roadmap likely extends beyond order entry to accounts receivable follow-up, inventory reorder, supplier communication, and regulatory documentation (EU food traceability requirements are significant and generate substantial paperwork).

---

## 5. Key Wedge and Differentiation

The wedge is domain specificity applied to the hardest first workflow. Order entry in food wholesale is uniquely difficult because:

- Products are described informally (the usual salmon, the big boxes of cod, last week's special price)
- Quantities use variable units (weight, cases, individual units, pallets) that shift by product and customer
- Pricing is often relationship-specific and time-sensitive (daily spot pricing for fish)
- Exceptions are common — substitutions, partial deliveries, urgent additions — requiring contextual judgment

A generic AI assistant fails this use case because it lacks the domain model. The founder's personal background (daughter of a fish wholesaler, spent summers in the operation) is a genuine data collection and product insight advantage.

The competitive moat, if achieved, is customer data: each customer's ordering patterns, pricing structures, and product preferences become training data that makes the AI more accurate for that customer over time. This creates switching costs as the system learns the customer's idiosyncratic vocabulary and habits.

---

## 6. Customer Profile

**Primary target customer:** Independent food wholesalers (fish, meat, produce, specialty foods) in the $5M-$100M annual wholesale volume range, where back-office labor is a material cost but enterprise ERP is overkill. Home market is France; expansion targets Spain, Italy, UK.

**Secondary customer profile:** Regional food distributors and specialty food importers managing complex product catalogs with variable pricing.

**Buyer persona:** Owner-operators and operations managers deeply frustrated with existing software who have tried to hire their way out of the problem. The founder's father is the archetype — experienced operator, not technical, willing to pay for anything that reduces administrative burden.

---

## 7. Business Model and Pricing

Stockline describes itself as SaaS. The logical pricing structures are:

- **Per-transaction or per-order** pricing (most aligned with value delivery)
- **Flat monthly SaaS fee** by business size tier (simplest to understand)
- **Platform fee + consumption** (base subscription plus per-AI-agent-action pricing)

Given that the value proposition is labor displacement, a pricing model tied to orders processed would be most credible. A fish wholesaler processing 200 orders a day at $15/order-entry-labor-hour means $3,000/day in addressable labor cost; capturing even 20% of that savings implies significant contract value. Pricing specifics are not publicly disclosed.

---

## 8. Competitive Landscape

**Legacy ERP vendors:** Sage, Microsoft Dynamics — not designed for AI-native operation. Adding AI features to legacy architecture produces shallow automation rather than genuine agent replacement.

**Industry-specific tools** (built specifically for fish/meat/produce wholesale in Europe): Niche, but may have deep workflow fit. Unlikely to build AI-native capabilities quickly.

**Horizontal AI automation players:** Make.com, Zapier, n8n — require technical sophistication and lack the vertical domain model. General-purpose AI assistants lack ERP integration and persistent operational context.

No well-funded, credible competitor appears to be attacking food wholesale ERP with an AI-native approach at this moment. This is either a genuine opportunity window or a signal that the market is too fragmented — which is the key diligence question.

---

## 9. Expansion Path

**Phase 1 (current):** French food wholesale, beginning with fish distribution. Order entry automation as the anchor use case.

**Phase 2:** Expansion to adjacent food categories within France (meat, produce, specialty foods).

**Phase 3:** Geographic expansion to Southern Europe (Spain, Italy) and UK.

**Phase 4:** Expansion of AI agent scope — accounts receivable, inventory management, supplier ordering, traceability documentation.

**Phase 5:** Platform play — as Stockline accumulates transaction data across the food wholesale network, it becomes a market intelligence layer that is separately valuable to suppliers, distributors, and financial institutions.

---

## 10. What Is Missing from Public Data

- **Customer count and ARR**: No disclosed number of paying customers, revenue, or growth rate.
- **Accuracy metrics**: What is the error rate on AI-processed orders? What percentage require human review?
- **Integration depth**: Does Stockline replace existing ERPs or integrate alongside them?
- **Co-founder background**: Moncef Djafri's bio is sparse. His technical role is critical for execution.
- **Regulatory complexity**: EU food traceability regulations (Farm to Fork, EU Regulation 178/2002) create significant documentation requirements.
- **Voice AI quality**: Whether Stockline has built or integrated sufficiently accurate voice-to-text and intent extraction is not evident from public data.

---

## 11. Founder Interview Questions

1. How many paying customers do you have today, and what is your monthly recurring revenue? What does customer acquisition look like — is it founder-led sales through personal network, or have you cracked a repeatable inbound or outbound motion?

2. Order entry accuracy is the core product promise. What is your current AI accuracy rate on first-pass order interpretation — meaning orders that require no human correction — and how does that vary across order types (phone, WhatsApp, email)?

3. Food wholesale ERPs are notoriously sticky — customers have years of historical data and deeply embedded workflows. Are you replacing their existing ERP entirely, or integrating alongside it? If integration, which ERPs have you built connectors for?

4. Your personal background as a fish wholesaler's daughter is a genuine product advantage. Walk me through one specific insight from your time in your father's business that directly shaped a product decision that a generic SaaS founder would have missed.

5. The EU food traceability requirements (lot tracking, provenance documentation, recall procedures) create substantial back-office burden for food wholesalers. Is Stockline in scope for traceability workflows today, or is that a future expansion?

6. Moncef dropped out of Stanford. What was he building or studying there, and what specifically does he contribute to the technical architecture that you could not hire for externally?

7. French food wholesale is your home market. What does your pipeline outside France look like, and what is the structural barrier to selling into Spain, Italy, or the UK from Paris?

8. AI-native ERP implies that the AI improves over time with customer data. What is your data retention and training strategy — are you using customer order data to fine-tune models, and how do you handle GDPR compliance for this data usage?

9. The obvious acquirer for Stockline at scale is a large food distribution company or a traditional ERP vendor wanting to add AI-native capability in food. Have any strategic players in the European food distribution ecosystem shown interest, and does that shape your fundraising or growth strategy?

10. What happens when a customer's AI-processed order is wrong — a wrong product delivered, wrong quantity, wrong price — and it causes financial harm? What is your liability and refund policy, and has this happened yet?
