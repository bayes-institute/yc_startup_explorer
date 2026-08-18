# Burnt -- VC Analyst Investment Memo

**YC Batch:** S25 | **Location:** San Francisco, CA | **Category:** Supply Chain / Food Tech / AI
**Team:** 3 | **Founded:** 2023 | **Website:** https://getburnt.ai
**Data Confidence:** Medium -- TechCrunch coverage (September 2025), backed by Steph Curry's VC firm (SC30 Inc), detailed product pages and founder backgrounds publicly available; revenue and customer metrics not disclosed

---

## Industry Reality and Underlying Pain

Food distribution is one of the largest and least digitized segments of the global economy. A mid-size food distributor -- supplying restaurants, hotels, or institutional buyers -- might process hundreds of incoming orders per day across email, phone, voicemail, WhatsApp, fax, and text message. Each order requires manual review, SKU matching against a complex product catalog (where customers use their own shorthand, regional terminology, and variable specifications), inventory verification, entry into the ERP, and often a follow-up call to clarify ambiguous items or flag substitutions. This order management process is performed almost entirely by hand, by a customer service team that is also responsible for managing customer relationships, handling complaints, and upselling -- tasks that require human judgment.

The scale of the operational burden is significant. A distributor with 200 daily orders, averaging 10-15 line items per order, might have a customer service team spending 50-70% of their time on mechanical order entry rather than customer-facing activity. This headcount is expensive, error-prone (wrong SKUs, missed notes, incorrect quantities), and does not scale linearly with volume growth. The legacy ERPs (SAP, Microsoft Dynamics, industry-specific systems) that run these businesses were not designed to ingest unstructured multi-channel communication -- they require structured input, which means a human must always stand between the customer and the system.

Beyond order management, the same inefficiency propagates to procurement (manually managing supplier relationships, purchase orders, and inventory reorders) and credit control (manually chasing overdue payments from restaurant customers who are chronically cash-strapped). Burnt has designed agents for all three workflows, but leads with order management as the highest-frequency, highest-pain entry point.

## Why This Problem Deserves a Company Now

The specific timing catalyst is the maturation of large language models capable of understanding natural language orders with sufficient accuracy for production deployment. Earlier NLP approaches (keyword extraction, rule-based parsing) could not handle the domain-specific complexity of food ordering: "need 2 boxes 16-20 gulf whites, 1 case P&D shrimp, swap the tilapia for whatever snapper you got" requires semantic understanding of product categories, size conventions, preparation states, and substitution logic that only LLMs can handle at the needed accuracy level.

Burnt claims 99.99% order accuracy -- a remarkably high bar for a problem that previous automation attempts could not solve reliably. If that accuracy holds in production across diverse customer communication styles, it is the critical proof point that makes the product deployable in a context where errors have real consequences (wrong ingredients delivered, angry restaurant operators, relationship damage). The founder background -- Joseph Jacob as a fourth-generation food operator who has personally managed these workflows -- is also a timing factor: domain-specific AI products built by genuine operators typically have faster product-market fit cycles than those built by outsiders.

The TechCrunch coverage from September 2025 noting backing from Steph Curry's SC30 Inc -- a consumer-facing investor that rarely leads operational software rounds -- suggests the company has a compelling narrative and sufficient early traction to attract non-traditional capital alongside its venture investors.

## What Customers Did Before

Before Burnt, food distributors manage order intake through a combination of manual labor and primitive semi-automation. The most common approach: a customer service team monitors a shared email inbox, manually reads each order, looks up each SKU in the ERP or product catalog, checks inventory, enters the order line by line, and calls the customer back if anything is unclear. Phone and voicemail orders are transcribed manually. WhatsApp messages are handled by whoever happens to see them first. Fax -- still in active use across the food distribution sector -- is physically received, scanned, and manually entered. The process is slow (orders placed in the evening may not be entered until the next morning), error-prone, and capacity-constrained by headcount. Distributors that have attempted to push customers toward structured online ordering portals have encountered significant resistance from operators who have decades of habits around phone and email ordering.

## Product Mechanics

Burnt's core product is Ozai, an AI agent for food distribution order management. Ozai monitors all incoming communication channels simultaneously (email, phone/voicemail transcription, WhatsApp, fax, text), determines whether an incoming message is an order or a non-order query, applies customer-specific intelligence (each customer's ordering patterns, shorthand, preferred products, substitution preferences), matches items to the correct SKUs (handling fuzzy terminology, regional names, and size conventions), checks live inventory, and enters the order directly into the existing ERP. When Ozai is uncertain, it initiates a clarification dialogue with the customer and continues once resolved. The human team is notified only of exceptions requiring judgment.

The product architecture is deliberately ERP-agnostic -- Burnt works with the distributor's existing system rather than replacing it, eliminating the rip-and-replace risk that kills most enterprise software adoption in this segment. The claimed accuracy is 99.99%, achieved through the combination of LLM understanding, customer-specific learned models, and exception-routing for edge cases. The expansion modules cover procurement (automating purchasing decisions and supplier communications) and credit control (automated payment collection and negotiation), enabling a full departmental automation stack once the order management wedge is established.

## Key Wedge and Differentiation

The wedge is deep founder-market fit combined with a zero-disruption deployment model. Joseph Jacob's fourth-generation food operator background -- he has worked on shrimp factory floors, in food importation, and in restaurant operations -- means the product vocabulary, workflow knowledge, and customer relationships are built into the founding team rather than acquired through market research. The company explicitly operates in customer facilities during development, creating a product that handles the specific edge cases and regional nuances that generic automation would miss.

The zero-disruption model (Burnt connects to the existing ERP rather than replacing it, deployed in weeks rather than months) is a structural differentiator against ERP vendors and large-scale implementation projects. The typical technology conversation in food distribution is poisoned by the decades-long trauma of botched ERP implementations. Burnt avoids that conversation entirely.

The customer-specific memory that Ozai builds over time -- learning individual operators' ordering patterns, shorthand, and preferences -- creates a data moat that becomes more valuable and harder to replicate the longer each customer uses the product. This per-customer learning is not easily replicated by a new entrant starting from scratch.

## Customer Profile

The primary customer is a food distributor: a company that sources food products from suppliers and sells them to restaurants, hotels, institutional buyers (hospitals, schools), or retail. This segment ranges from small regional distributors (a dozen trucks, $5-20M annual revenue) to large national distributors (Sysco, US Foods) with thousands of drivers and complex logistics operations. Burnt's initial wedge is mid-size distributors -- large enough to have a meaningful order management burden (50-500 orders per day) but small enough that the customer service team is clearly overloaded and the founder can be reached directly. The buyer is the owner/operator or COO at these businesses, who understands the operational pain and can make a technology purchasing decision without a long procurement process.

## Business Model and Pricing

Pricing is not publicly disclosed. The most likely model is a monthly SaaS subscription (or per-transaction fee) based on order volume processed -- aligning Burnt's revenue with the core value delivered. Food distributors are margins-sensitive (typically 2-10% gross margin on product), which means Burnt's pricing must be clearly justified by labor cost savings. A distributor eliminating two full-time customer service headcount ($70-100K+ per person fully loaded) can justify $5,000-15,000/month for a product that reliably replaces that function. At 10-15% penetration of mid-size US food distributors, the addressable market for this SaaS revenue is in the hundreds of millions. Steph Curry's SC30 investment and YC backing confirm that external validators see this revenue potential.

## Competitive Landscape

The food distribution automation space has attracted several players. Established food tech companies (Choco, Notch, Silo) have built ordering and inventory platforms but require customer-side behavior change (restaurants ordering through the distributor's app rather than phone/email). Burnt's approach -- meeting customers where they already order -- sidesteps this adoption barrier. General-purpose AI workflow automation tools (Zapier AI, Make, custom GPT wrappers) lack the domain-specific knowledge for food distribution ordering nuance. Large ERP vendors (SAP, Microsoft) are building AI features but within a framework that requires their ERP to be in place and cannot match Burnt's ERP-agnostic approach. The most credible competitive threat is a well-funded vertical SaaS company (Choco or similar) pivoting toward agentic automation with similar domain depth.

## Expansion Path

The three-module structure (order management, procurement, credit control) is itself an expansion map -- most customers will start with order management and progressively adopt procurement and credit control as confidence in the platform grows. Geographic expansion (the food distribution problem is global; similar patterns exist in the UK, Australia, Southeast Asia, and Latin America) is a natural next step once the US market approach is proven. The data Burnt accumulates across customers -- supplier pricing, SKU demand patterns, inventory turnover -- creates the foundation for network-level intelligence (benchmarking, demand forecasting, supplier pricing optimization) that could evolve into a marketplace or data product layer.

## What Is Missing from Public Data

Customer count and ARR are not disclosed. The specific ERPs with which Burnt has built production integrations are not listed. Accuracy claims (99.99%) have not been independently validated. The funding amount from SC30 and other investors is not publicly disclosed. The team of 3 raises the question of whether current deployment capacity can support rapid customer growth, or whether scaling will require significant hiring. Churn and customer retention data are not available given the company's early stage.

## Founder Interview Questions

1. What is the current customer count, average contract value, and MRR -- and what does customer growth look like month-over-month since the YC batch?
2. The 99.99% accuracy claim is remarkable -- how is accuracy measured, over what sample size, and what happens in the 0.01% of cases that go wrong?
3. Which ERP systems are you integrated with today, and how complex is an integration with a new ERP that a prospective customer happens to be running?
4. The funding from SC30 (Steph Curry's firm) is interesting for a B2B supply chain company -- what did they see in Burnt, and does their network provide any GTM or customer introduction value?
5. The three-module stack (order management, procurement, credit control) is the long-term vision, but customers start with order management -- how long before the typical customer adopts a second module, and what triggers that expansion?
6. Food distribution is a razor-thin margin business -- what is the pricing model and how do you make the ROI case to a distributor whose instinct is to question any new recurring cost?
7. The team is currently three people -- what does hiring look like over the next 12 months, particularly for sales and customer success roles needed to close and retain the next 20 customers?
8. How do you handle multi-language orders and regional terminology diversity -- is the model pre-trained on regional food vocabulary or does it learn per-customer?
9. The large food distributors (Sysco, US Foods) are obvious long-term targets but have internal IT teams -- is your strategy to prove at mid-size distributors first, or do you see a path to the enterprise earlier?
10. What is the path to defensibility as you scale -- is the moat primarily per-customer learning, network data, or something else, and how long does it take before a competitor would struggle to displace you with a given customer?
