# Pasito -- VC Investment Memo

**Batch:** S22 | **Status:** Active | **Team:** 20 | **Location:** New York City, NY
**Website:** pasito.ai | **Stage:** Series A candidate, scaling commercial
**Investors:** Y Combinator, Core Innovation Capital

---

## 1. Industry Reality and Underlying Pain

Employee benefits are one of the largest cost centers in corporate America -- accounting for 30-40% of total compensation for most employers -- yet they are delivered and managed through processes that have barely changed in 30 years. Employers spend enormous sums designing competitive benefits packages, only to have employees fail to understand, utilize, or value what they have been given.

The structural dysfunction runs in all directions. For carriers and benefits vendors, the sales and renewal process is document-intensive and manual: RFPs require extracting data from dense proposal documents, plan comparisons involve building spreadsheets by hand, and client setup requires manual data entry that consumes operations teams. For brokers, managing a book of hundreds of employer clients simultaneously is operationally overwhelming. For employees, benefits enrollment is an opaque and anxiety-producing annual event where complex trade-offs are made with inadequate information, leading to suboptimal elections that cost both employees and employers money.

The cost of this dysfunction is quantifiable: employees enrolled in the wrong plan pay hundreds or thousands of dollars in excess premiums and out-of-pocket costs annually; employers subsidize HSA and FSA contributions that go unused; and carriers lose revenue to adverse selection that better-educated enrollment would prevent.

---

## 2. Why This Problem Deserves a Company Now

The benefits industry has been waiting for two capabilities that have only recently matured. First, AI can now read, understand, and reason across complex plan documents, Summary Plan Descriptions, and census data with sufficient accuracy to power personalized enrollment guidance -- something that previously required a licensed financial advisor or HR generalist to do for each employee. Second, agentic AI can orchestrate multi-step workflows (document ingestion, data extraction, report generation, communication drafting) that previously required dedicated ops staff, enabling brokers and carriers to serve more clients without proportional headcount growth.

The timing is also shaped by regulatory and market pressure: employers are under increasing scrutiny around benefits equity (non-discrimination testing), employee financial wellness, and total compensation transparency. Pasito's platform addresses all three simultaneously. The case study data -- 7.5x ROI for a 200-person client, 110% increase in FSA contributions, 100% employee satisfaction -- demonstrates that the value hypothesis is not theoretical.

---

## 3. What Customers Did Before

**Brokers and benefits advisors:**
- Built plan comparison spreadsheets manually from carrier proposals (hours per RFP)
- Answered employee benefits questions individually by email and phone
- Created benefits guides and enrollment materials through static PowerPoint templates updated annually
- Managed client data across disconnected tools (email, Excel, carrier portals)

**Carriers and benefits vendors:**
- Staffed large operations teams to handle client setup, data entry, and document processing
- Sent generic mass communications during open enrollment that employees largely ignored
- Had no systematic mechanism to personalize guidance at the employee level at scale

**Employees:**
- Made enrollment decisions with minimal support, often defaulting to the prior year's plan or the cheapest option regardless of fit
- Called HR with individual questions that consumed HR team capacity disproportionately
- Left pre-tax savings accounts (HSA, FSA) substantially underfunded due to lack of personalized guidance

---

## 4. Product Mechanics

Pasito operates as a two-layer AI platform. The Core AI layer ingests and understands plan documents and employee census data, building a structured benefit intelligence database -- a normalized, queryable representation of the employer's plan designs, carrier terms, and workforce characteristics.

The Engagement AI Agents layer orchestrates specific workflows:
- **Decision support and AI benefits assistant**: conversational AI for employees that answers benefits questions, compares plans for their specific situation, and delivers personalized enrollment guidance -- available year-round, not just during open enrollment.
- **Agentic proposal intake**: automated extraction from carrier proposals, enabling side-by-side comparisons without manual data entry.
- **Benefits guides and microsites**: automatically generated enrollment materials customized to each employer's plan designs.
- **Communications**: AI-drafted benefit communications segmented by employee cohort.
- **RFP management, document audits, translations, claims reminders**: operational workflows for broker back-office automation.

The system is designed for carriers, brokers, and benefits vendors as the primary buyers, with employees as the end-user beneficiaries of the AI assistant layer. This B2B2E model -- business to business to employee -- allows Pasito to sell to a concentrated buyer base (thousands of brokers, hundreds of carriers) while delivering value to millions of employees.

---

## 5. Key Wedge and Differentiation

Pasito's wedge is the combination of structured benefits intelligence plus agentic workflow automation in a single platform purpose-built for the benefits vertical. The Core AI that ingests and normalizes plan documents is foundational: without accurate plan understanding, no downstream workflow (employee guidance, proposal comparison, compliance reporting) can be reliable. This proprietary ingestion and normalization layer -- trained specifically on benefits documents -- is the durable moat.

The differentiation from generic document AI tools is domain depth: benefits documents have specific legal structures (SPD formats, carrier proposal conventions, census file schemas) that require specialized understanding. The differentiation from incumbent HR tech platforms (Benefitfocus, bswift) is the AI-native architecture: incumbents are retrofitting AI onto systems designed for manual workflows, while Pasito built for AI-native operation from the start.

Customer evidence (7.5x ROI, 110% FSA contribution increase, 100% employee satisfaction) anchors the value proposition in measurable outcomes, which is critical in a conservative, compliance-focused buyer market.

---

## 6. Customer Profile

**Primary buyers:** Employee benefits brokers (managing employer clients), insurance carriers offering group benefits, and benefits administration vendors and TPAs.

**Secondary buyers:** HR directors and Total Rewards leaders at mid-to-large employers who bring Pasito in directly.

**Champions:** Benefits broker principals and account managers, VP of Operations at carriers, Head of HR/Total Rewards at employers.

**Customer evidence from case studies:** 200-person IoT company competing with Ring and Google for talent, delivered 7.5x ROI with 110% increase in FSA contributions and 25% increase in HSA contributions year-over-year. 2,000-person company passed non-discrimination testing. E-commerce company took benefits administration in-house without breaking operations.

**Market size**: The US employee benefits broker market is a 250B+ industry. The benefits administration software market is approximately 3B, growing to approximately 5B by 2028.

---

## 7. Business Model and Pricing

Pasito operates on a SaaS model, selling to carriers, brokers, and benefits vendors rather than directly to employers or employees. Specific pricing is not published, but the B2B SaaS model targeting brokers with books of hundreds of employer clients suggests either a per-client (employer) model or a per-employee-life model with volume tiers, consistent with standard benefits tech pricing conventions.

The Pasito workspace model creates natural upsell: brokers start with one or two workflow modules (e.g., proposal intake and benefits guides) and expand to the full suite as trust is established. The Core AI data layer creates switching costs -- once a broker's entire client book is normalized into Pasito's intelligence layer, migration is expensive.

---

## 8. Competitive Landscape

- **Benefitfocus / Businessolver**: established benefits administration platforms with millions of enrolled employees. Strong in enterprise, but architecture is legacy and AI integration is bolt-on.
- **Noyo**: API infrastructure for benefits data connectivity. Complementary, not competitive.
- **Maxwell Health / Zenefits**: SMB-focused benefits admin with limited AI capabilities.
- **Nayya / Picwell**: benefits decision support tools focused on employee enrollment guidance. Closest competitors in the decision-support layer, but narrower scope than Pasito's full workflow platform.
- **Carrier-built portals**: large carriers (Aetna, Cigna, Anthem) have invested in digital enrollment tools, but these are carrier-specific and cannot serve a broker managing clients across multiple carriers.

Pasito's competitive risk is that well-funded HR platforms (Workday, SAP SuccessFactors, ADP) add AI-native benefits modules. The counter is that those platforms sell to large enterprise and are notoriously slow to innovate in domain-specific AI.

---

## 9. Expansion Path

Near-term: deepen the broker channel by expanding workflow coverage (claims reminders, compliance audit automation, annual renewal workflows) and add integrations with major carrier data feeds and HRIS platforms (ADP, Workday, BambooHR).

Medium-term: move upstream to carriers as the primary buyer, selling Pasito's intelligence layer as the AI backbone for carrier digital benefits delivery. Carriers have the largest distribution leverage -- a carrier relationship could put Pasito in front of thousands of employer groups.

Long-term: own the benefits data layer. As Pasito processes millions of employee elections, plan comparisons, and utilization patterns, it builds a proprietary dataset with applications in actuarial modeling, benefits design benchmarking, and population health analytics. This data asset could underpin a new category of benefits intelligence products sold back to carriers and large employers.

---

## 10. What Is Missing from Public Data

- ARR, revenue growth rate, and customer count are not disclosed
- Specific pricing structure and average contract value are not public
- The distribution between carrier, broker, and direct employer customers is unclear
- Retention data (logo churn, net revenue retention) is not available
- The team is 20 people -- burn rate and runway are unknown
- Competitive displacement data is not public
- The regulatory exposure of the AI benefits assistant -- whether personalized benefits guidance constitutes regulated financial advice -- is not addressed in public materials

---

## 11. Founder Interview Questions

1. Pauline, you came from BlackRock as a Portfolio Manager and CFA. Walk me through how your financial background shaped the product -- specifically, how do you think about the risk of an AI assistant giving guidance that functions as regulated financial or insurance advice?

2. Your case study shows a 7.5x ROI for a 200-person IoT company. Is that repeatable across your customer base, or is it an exceptional outcome -- what does the distribution of ROI outcomes look like across all deployed customers?

3. You are selling to brokers, carriers, and vendors. Which channel generates the fastest time-to-close and the highest lifetime value today, and where are you concentrating your next go-to-market investment?

4. The benefits industry operates on an annual cycle anchored to open enrollment. How does that seasonality affect your revenue recognition, sales pipeline, and cash flow -- and how do you smooth it?

5. Nayya and Picwell focus specifically on AI-driven enrollment decision support. Have you gone head-to-head with them in evaluations, and what is your win rate and the key differentiator in those competitive situations?

6. You have 20 people. What is your current ARR, your net revenue retention rate, and how much runway do you have before your next fundraise?

7. The Core AI layer that ingests and normalizes plan documents is foundational to everything downstream. What is your current accuracy rate on plan document extraction, how do you measure it, and what happens when the system misunderstands a plan feature?

8. Large HR platforms like Workday and ADP are building AI features. Have you seen them appear in competitive evaluations, and how do you position against the objection that benefits AI will be included in an existing Workday contract?

9. The employee-facing AI assistant requires employers and HR teams to trust Pasito with employee personal data (census, health plan elections). How does HIPAA compliance and data governance factor into your sales process, and has it ever killed a deal?

10. If you had to bet on the single distribution channel that scales Pasito to 50M ARR, what would it be -- direct broker sales, carrier partnerships, or something else -- and what evidence from the current business supports that conviction?
