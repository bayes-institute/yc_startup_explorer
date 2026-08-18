# Arzana — VC Analyst Investment Memo

**YC Batch:** P26 | **Location:** New York City, NY | **Category:** AI, Manufacturing, ERP, Automation
**Team:** 6 | **Founded:** 2025 | **Website:** https://www.arzana.com
**Data Confidence:** Medium — clear YC profile and detailed website with specific product modules; no public funding data beyond YC; limited third-party press coverage

---

## Industry Reality and Underlying Pain

American manufacturing is a $2.3 trillion sector that runs, at the front-office level, on processes that have not materially changed since the 1980s. A job shop receiving an RFQ from a customer typically has someone manually reading an email, opening their legacy ERP or spreadsheet, searching a parts catalog, calculating a price based on historical job costs and intuition, and sending back a quote — often taking 24–72 hours. This process is error-prone, slow relative to the competition, and entirely dependent on the knowledge and availability of a small number of experienced estimators. Order entry, invoicing, purchasing, and CRM follow the same pattern: data typed manually from emails and PDFs into ERP fields, with constant risk of transcription error, missed line items, and pricing inconsistencies.

The ERP systems that underpin these workflows — legacy platforms with names like Epicor, JobBOSS, Infor, and Macola, or homegrown Access database monstrosities — are notorious for their difficult interfaces, poor automation capabilities, and resistance to integration with modern tooling. These systems were designed in an era when the assumption was that a human would always be at the keyboard making every decision. They store valuable historical data — job costs, customer pricing, material specifications, delivery timelines — but expose none of it in ways that enable intelligent automation. The result is that a manufacturing company's institutional knowledge is locked in the heads of its senior estimators and inside ERP databases that no modern AI tool can natively query.

The pain is not abstract. Manufacturing offices are perpetually understaffed. Estimators are scarce and expensive; losing one means months of disruption and quality degradation on quoting. Order entry errors create expensive rework, customer disputes, and margin erosion. A company that can quote in two hours instead of two days wins business; one that can onboard a new customer order type without hiring another estimator can grow without proportional cost expansion. For small and mid-sized manufacturers — the tens of thousands of job shops, specialty fabricators, and industrial distributors that make up the backbone of US manufacturing — these operational constraints are existential competitors alongside foreign low-cost producers.

## Why This Problem Deserves a Company Now

Two converging forces make Arzana's approach viable now when it would not have been five years ago. First, modern LLMs can read unstructured documents — RFQ emails, customer POs, supplier quotes — and extract structured data with sufficient accuracy to drive downstream automation. Second, fine-tuning and training custom models on a manufacturer's specific historical data — their pricing models, their parts catalog, their customer relationships — is now accessible without a team of ML engineers. The combination means that a small software company can ingest a manufacturer's data, train a custom model on their job costs and pricing logic, and deploy agents that quote in their style with their margin targets — something no off-the-shelf rule-based system could ever do because the variation between manufacturers is too large.

The competitive urgency is also real. US manufacturers face persistent labor market tightness, rising wages, and growing pressure to do more with the same headcount. The post-COVID reshoring trend has increased order volume for many domestic manufacturers precisely when finding office staff has become harder. This creates a receptive customer base actively looking for efficiency solutions, which shortens sales cycles compared to periods of labor abundance.

## What Customers Did Before

Before Arzana, manufacturers relied on a combination of tribal knowledge and manual process. Quoting was done by experienced estimators who built pricing intuitions over decades; these individuals were both mission-critical and impossible to scale. Many companies used spreadsheet-based quoting models that required constant manual maintenance and still involved significant data entry from emails. Some deployed older CPQ (Configure, Price, Quote) tools, but these were rigid rule-based systems that required the manufacturer to pre-encode every pricing scenario — impractical for the highly variable job shop or custom-parts environment.

Order entry was handled by inside sales staff who re-keyed customer purchase orders into the ERP system, a process rife with error and delay. The typical workaround for growth was to hire more administrative staff — more order entry clerks, more estimators — which increased cost and complexity without solving the underlying inefficiency. Companies that grew quickly often experienced quality degradation in their back-office operations before hiring could catch up.

## Product Mechanics

Arzana's product works as an integrated set of AI agents that sit on top of a manufacturer's existing email, ERP, and data systems. The quoting agent ingests incoming RFQ emails, reads the specifications (including PDFs and technical documents), matches parts against the customer's catalog, validates pricing against historical job costs and target margin models, and sends a professional quote automatically — without a human estimator touching it for routine requests. For complex or novel items, the agent flags for human review rather than guessing.

The order entry agent reads incoming purchase orders from email and PDF, validates line items against the company's catalog and customer-specific pricing agreements, flags discrepancies, and enters the order into the ERP. The estimating agent goes further: it trains a custom model on the company's historical job costs and produces accurate estimates that maintain target margins, learning from every new job that is completed. Arzana also offers a unified dashboard — branded as Arzana ERP — that presents the output of all agents (quotes, orders, AP/AR, logistics, service, prospecting) in a single view, effectively positioning itself as a modern ERP replacement for companies willing to migrate away from legacy systems. The company claims 10x faster processing and 99%+ accuracy, with a go-live timeline of 120 days (inferred to be the implementation timeline for the full platform).

The custom model training on each customer's historical data is a core differentiator in the mechanics: Arzana is not deploying a generic AI to quote — it is training a specialized model on the specific manufacturer's pricing history, which means the agent quotes the way that specific company would quote, not the way a generic language model thinks a manufacturer should quote.

## Key Wedge and Differentiation

The key wedge is the custom model trained on the customer's own historical data, which creates a proprietary pricing and estimation layer that improves over time. A generic AI quoting tool that has not seen a company's historical job costs will produce quotes that are wrong for that company's cost structure; Arzana's approach sidesteps this by learning from the data the customer already has. This creates a compounding moat: the longer Arzana is deployed, the more accurate the model becomes, and the more switching cost accrues as the model encodes institutional knowledge.

The secondary wedge is the ERP ambition. By bundling an AI-native ERP alongside the agent layer, Arzana positions itself not merely as an automation add-on but as a potential full-stack replacement for legacy ERP — a far more defensible and high-ACV position. For a small manufacturer running on a 20-year-old system they actively dislike, Arzana offers both the automation they need today and a modernized ERP they have always wanted.

## Customer Profile

The buyer is typically the owner or COO of a small to mid-sized US manufacturer or distributor — a company with 10–200 employees in the office handling quoting, order entry, and purchasing. These are not technology-forward buyers; they are operations-focused business owners who evaluate software on a simple ROI calculus: does it save me money or help me grow without hiring? The user is the office team — estimators, order entry clerks, inside sales staff. The company has identified four verticals: tooling and custom parts manufacturers (job shops), industrial components makers, wholesale distributors, and paper converters — all characterized by high transaction volume, catalog complexity, and heavy reliance on email-based workflows.

## Business Model and Pricing

Arzana's pricing model is not publicly disclosed, but the pattern of a custom-trained AI platform for SMB manufacturers points to a SaaS subscription likely priced per seat or per agent module, possibly with an implementation fee for the initial data ingestion and model training period (inferred). The claim of "$1.5M in avoided staff costs" saved for customers suggests that Arzana's pricing is positioned well below the cost of the headcount it replaces, making the value proposition clear on a simple payback calculation. Given the 120-day go-live timeline, there is likely a professional services component to the initial deployment (inferred). ACV is probably in the $50K–$200K range for mid-sized manufacturers given the team size and early stage (inferred).

## Competitive Landscape

The competitive landscape spans three categories. First, legacy CPQ and ERP vendors — Epicor, JobBOSS2, E2 Shop, Infor CloudSuite Industrial — own the installed base but are slow to adopt AI, have poor UX, and have underinvested in automation for small manufacturers. Second, a wave of AI-powered manufacturing software startups has emerged: Paperless Parts focuses specifically on quoting for custom manufacturers; Zylo and Sievert Larsen address similar estimation problems. Paperless Parts is the most direct competitor in the quoting workflow and is further along commercially, though it does not offer the broader ERP-replacement vision or the custom model training approach. Third, horizontal AI automation tools (Zapier AI, Make, general LLM APIs) could be configured by sophisticated manufacturers but require significant technical lift that typical job shop owners cannot provide.

## Expansion Path

The natural expansion from front-office automation is into production scheduling and shop floor coordination — sending instructions to machinery and scheduling production orders based on the customer commitments the agents have already accepted. Arzana's company description explicitly names this as their long-term vision ("shop-floor automation, sending instructions to machinery and robots"). This would transform Arzana from an office automation company into a full autonomous factory operating system — a massive expansion of scope that would require deep robotics and industrial IoT integration. The more near-term expansion is geographic (US manufacturers only today, per positioning) and vertical (adding new industry segments beyond the four identified).

## What Is Missing from Public Data

Specific customer names and ARR are not disclosed. The accuracy and speed claims (99%+ accuracy, 10x faster) have not been independently validated. The team composition beyond two Stanford-educated founders is unknown; specifically, whether there are manufacturing domain experts or ERP engineers on the team matters greatly for credibility with buyers. Funding beyond YC is not public. The methodology for the "$1.5M in avoided staff costs" metric is not detailed. The competitive differentiation from Paperless Parts specifically is not clearly articulated in public materials.

## Founder Interview Questions

1. Paperless Parts has significant market share in AI quoting for custom manufacturers and is further along commercially — what is your specific differentiation from them, and have you encountered them in sales cycles?
2. The custom model training on historical job cost data is your core technical claim — what does that training process actually look like, how much data does a typical customer need, and how long before the model beats a senior estimator on accuracy?
3. You claim 10x faster processing and 99%+ accuracy — what is the sample size, and under what conditions have these been measured? What categories of requests fail or require human escalation?
4. The 120-day go-live timeline is relatively fast for an ERP-replacement product — what are the most common failure modes in implementation, and what does the customer have to do during those 120 days?
5. Your four named verticals (tooling, industrial components, distributors, paper converters) are quite different in their data structures and workflows. Do you have paying customers across all four, or are you concentrated in one?
6. What is your current ARR, customer count, and burn rate, and what are you targeting before raising your next round?
7. The long-term vision is shop-floor automation and robotic control — what is the bridge from front-office AI agents to machine instructions, and when do you expect to have any product there?
8. Most small manufacturers have deep distrust of software vendors who promise transformation and underdeliver. How do you build enough trust to get a business owner to let AI send quotes on their behalf without review?
9. Legacy ERP data is notoriously messy — inconsistent SKUs, pricing exceptions, undocumented special customer deals. How do you handle data quality issues during model training?
10. Manufacturing is a relationship business — customers often buy from people they trust, not from the lowest bidder. How do your quoting agents handle the relationship and negotiation dynamics that experienced estimators manage intuitively?
