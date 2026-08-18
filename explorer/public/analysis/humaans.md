# Humaans -- VC Investment Memo

**Batch:** W21 | **Status:** Active | **Founded:** 2020 | **Team:** 48 | **Location:** London, UK
**Tagline:** AI-Powered HRIS for high performing teams
**Website:** https://humaans.io
**Funding:** $20M raised (Lachy Groom, Stewart Butterfield, Tobias Lutke, Dylan Field, Jeff Weiner, Claire Johnson, Moonfire, Frontline Ventures, Exor, Y Combinator)

---

## 1. Industry Reality and Underlying Pain

Human Resources Information Systems (HRIS) are the operational backbone of every company above roughly 50 employees -- managing employee records, onboarding workflows, leave management, org charts, payroll data, performance cycles, and compliance. Yet the category is dominated by systems built in the 1990s and 2000s: Workday, BambooHR, Personio, ADP, and SAP SuccessFactors were architecturally designed for an era of single-geography, office-based workforces with stable headcount and predictable process templates.

The actual operational reality of modern tech-enabled companies is radically different. Teams are globally distributed across dozens of jurisdictions with different employment law, tax treatment, and compliance requirements. Headcount can double or halve within a year. HR processes are not static -- onboarding for a remote engineering hire in Berlin is structurally different from onboarding a contractor in Singapore. The customization required to accommodate this reality breaks legacy HRIS platforms, which force companies into rigid data schemas and manual workaround spreadsheets.

The pain compounds at the process layer. Traditional HRIS systems are systems of record with minimal automation. HR teams spend significant fractions of their week on manual, recurring tasks: chasing hiring managers for onboarding document completion, updating employment records when a compensation change is approved, sending policy acknowledgment reminders, and generating headcount reports from exported spreadsheets. Humaans claims to reduce ongoing administrative work by 65% and onboarding time by 55% -- figures that, if accurate, represent a dramatic productivity unlocking for HR teams that are perpetually undersized relative to headcount.

---

## 2. Why This Problem Deserves a Company Now

The HRIS market has been ripe for disruption for over a decade, but three conditions made 2020-2021 the right window:

**Remote-first became permanent.** The Covid-19 pandemic forced the issue: companies needed HRIS platforms capable of managing globally distributed teams as a default, not an edge case. Incumbents had geographic rigidity baked into their data models.

**LLMs made HR automation tractable.** Prior to 2021, automating complex HR workflows required rule-based logic engines -- brittle, expensive to maintain, and unable to handle natural language inputs. Agentic AI capable of drafting offer letters, answering policy questions, and generating headcount reports from unstructured queries was not feasible before the LLM wave.

**The API economy matured.** Modern HRIS must integrate with Greenhouse, Workday Payroll, Rippling, Slack, Notion, and dozens of other tools. The API ecosystem that makes deep integrations practical at a startup budget did not exist at this quality level pre-2015.

**Investor conviction was present.** Attracting Stewart Butterfield (Slack), Tobias Lutke (Shopify), and Dylan Field (Figma) -- all founders of platforms that themselves transformed workplace software -- as investors signals both market validation and a strategic network for distribution within the tech company ecosystem.

---

## 3. What Customers Did Before

Before Humaans, globally distributed tech companies typically relied on a patchwork of:

- **BambooHR or Personio:** The SMB/mid-market defaults -- functional for basic record-keeping in single-country environments, but inflexible for global data models and poor at workflow automation.
- **Workday or SAP SuccessFactors:** Enterprise options -- powerful but expensive ($100K-$500K+ implementation), slow to deploy (12-24 month timelines), and architecturally rigid. Appropriate for large enterprises; misfit for 50-500 person fast-growth companies.
- **Spreadsheets and Google Sheets:** The universal workaround. HR teams built their own systems of record in spreadsheets, accepting version control chaos, access control risk, and no automation as the price of flexibility.
- **Point solutions stitched together:** Greenhouse for recruiting, Lattice for performance, Rippling for payroll, Notion for documentation, Slack for communication -- none talking to each other, requiring manual data synchronization.
- **Offshore HR operations teams:** Some companies hired contractors to handle manual administrative workflows at lower cost. This solves throughput but not accuracy, and creates data access risk.

The pre-Humaans experience: either rigid and expensive (Workday) or flexible but manual (spreadsheets plus point solutions).

---

## 4. Product Mechanics

Humaans positions as a next generation HRIS with four primary architectural differentiators:

**Flexible data model:** Unlike BambooHR or Workday with fixed employee record schemas, Humaans allows companies to create and adapt custom data sets to match their unique organizational structure. This is the foundational platform decision that makes everything else possible for globally distributed, rapidly changing companies.

**Deep integrations and fast APIs:** Humaans is built API-first, designed to be a system of record that other tools connect into. This turns HRIS from a standalone database into the data hub for the entire people operations stack.

**AI Companion:** A conversational AI interface for employees and HR admins. Employees can ask questions about policies and documents in natural language; HR admins can generate reports, draft documents, and surface workforce insights without building custom queries. Privacy-first design -- the AI companion works with the company's own data under controlled access.

**Agentic AI Workforce:** Beyond the companion, Humaans is building autonomous AI agents that execute multi-step administrative workflows end-to-end -- automating onboarding sequences, compensation review cycles, performance management processes, and offboarding without requiring HR admin intervention at each step.

**Process Automation Engine:** Humaans automates recurring workflows across the employee lifecycle, reducing manual touchpoints through rule-based and AI-augmented processes.

**Real-time Data Views:** Turnover, headcount changes, salary spend, absence, tenure -- available in real-time without CSV exports or manual aggregation.

The product strategy is clearly to move from system of record to system of action, with AI agents as the execution layer. If AI agents handle workflow execution, HR teams become orchestrators rather than operators.

---

## 5. Key Wedge and Differentiation

**Flexible data model as foundation.** The architecture decision to allow custom data schemas rather than fixed employee fields is the wedge. This solves the single largest complaint about incumbent HRIS platforms for global, fast-growing companies: the inability to model their actual organizational reality.

**Design as a competitive signal.** The founders have explicit product design backgrounds (Giovanni Luperti was Director of Product Design at Qubit). In a market where HR software is notoriously ugly and unusable, consumer-grade user experience is a real differentiator. Employee adoption -- not just admin adoption -- determines whether HRIS data stays current and reliable.

**Angel investor network as distribution.** Butterfield, Lutke, and Field are not passive investors -- they are founders with large, fast-growing tech company networks that represent Humaans' ideal customer profile. This is a distribution moat that cannot be replicated by raising money from financial VCs.

**Agentic AI as moat-building.** If Humaans successfully builds AI agents that execute HR workflows end-to-end and trains on proprietary workflow data across hundreds of companies, the model improves with scale in a way that point solutions cannot replicate.

---

## 6. Customer Profile

**Ideal Customer Profile:** High-growth technology companies, 50-1,000 employees, globally distributed across 2+ countries. These companies have outgrown Google Sheets and BambooHR but are not large enough (or willing to spend) on Workday. They have a dedicated People team managing a non-standard, rapidly changing organizational structure.

**Key characteristics:**
- Multiple employment jurisdictions (UK, EU, US simultaneously)
- Rapid headcount growth (20-100% YoY)
- Strong API literacy within the HR function
- Budget authority resides with Head of People or VP People
- Procurement cycle: 2-4 months
- Reference customers: European-headquartered scaleups (per tech.eu coverage)

**Named investors as implicit customer base:** Companies in the portfolios of Lutke, Butterfield, and Field represent a warm channel into Shopify vendors, Slack-integrated teams, and Figma-adjacent design-led companies -- all natural Humaans users.

---

## 7. Business Model and Pricing

**Model:** B2B SaaS, subscription per employee per month (typical HRIS pricing convention, though specific pricing is not publicly disclosed).

**Revenue signals:**
- $5M seed/initial raise followed by $15M Series A (October 2022, per TechCrunch)
- Total: $20M raised across rounds
- Team of 48 employees as of 2026 -- meaningful headcount indicating commercial traction sufficient to justify ongoing burn
- 10 open job postings (as of scrape date), suggesting active growth mode

**Pricing structure:** Not publicly disclosed. Standard HRIS pricing in this segment ranges from $6-$15 per employee per month for core functionality, with premium tiers for advanced automation and integrations.

**Customer economics:** HRIS is inherently high-retention software -- switching costs are enormous (data migration, re-training, integration rebuilding, change management). Net revenue retention in this category typically exceeds 110% for well-designed products due to seat expansion as customer headcount grows.

---

## 8. Competitive Landscape

**Core segment competitors:**
- **Personio:** European HRIS leader, raised $200M+ at $8.5B valuation (2022). Direct overlap in European scaleup ICP. Personio is larger and more established but criticized for rigidity in data model and slower AI adoption.
- **BambooHR (part of Qualtrics/SAP ecosystem):** US-centric, well-regarded UX, but limited global payroll/compliance support and slower to adopt agentic AI.
- **Rippling:** The most aggressive competitor -- HCM platform combining HR, IT, and Finance. Raised at $13.5B valuation. Significantly broader scope than Humaans; the risk is that Rippling's platform breadth wins deals before Humaans can close.
- **Hibob (Bob):** The most directly comparable European scaleup HRIS competitor.
- **Lattice, Leapsome:** Adjacent HR platforms focusing on performance management and engagement.

**Humaans differentiated position:** Between BambooHR (limited global, limited AI) and Rippling (broad but complex), Humaans occupies the best-in-class HRIS core with agentic AI position. The investor network and design quality create early-mover brand affinity in the European scaleup segment. The key risk is Hibob or Personio matching the AI feature set while leveraging their existing customer base.

---

## 9. Expansion Path

**Near-term:**
- Deepen agentic AI capabilities -- moving from AI companion (answering questions) to AI workforce (executing complete workflow sequences end-to-end without human touchpoints).
- Expand integration ecosystem to cover all major payroll providers by jurisdiction.
- Build compensation benchmarking data product using anonymized salary data across the customer base.

**Medium-term:**
- Move into adjacent product areas: performance management, talent development, succession planning. These expand ARPU significantly without requiring new customer acquisition.
- Launch an API product enabling third-party tools to build on Humaans as the system of record -- turns the platform into infrastructure.
- Geographic expansion: US market entry is the natural next step after European scaleup dominance.

**Long-term:**
- Become the de facto people data platform for the next generation of tech companies, similar to how Gusto became the payroll platform for US SMBs.
- The agentic AI trajectory, if successful, means Humaans becomes not just a system of record but an autonomous HR operations layer -- fundamentally changing the staffing ratio of People teams.

---

## 10. What Is Missing from Public Data

- **Revenue and ARR:** No public disclosure. Critical for assessing burn rate against $20M raised and determining whether a Series B is near.
- **Customer count and growth rate:** Specific customer numbers or logos are absent from public materials.
- **Geographic revenue split:** Are customers primarily UK/European or is there meaningful US presence?
- **AI agent adoption metrics:** Are the agentic AI features in general availability or beta? What percentage of customers are using the Agentic AI Workforce versus just the system-of-record functionality?
- **Net revenue retention:** The stickiness metric that matters most for HRIS.
- **Competitive win/loss rates against Personio and Hibob:** What is the specific messaging that closes deals against the most direct competitors?
- **Payroll capabilities:** The most critical missing feature for a full HRIS -- does Humaans handle payroll directly or only connect to payroll providers?

---

## 11. Founder Interview Questions

1. Humaans raised a $15M Series A in October 2022 -- nearly four years ago. What has happened to the business since then in terms of revenue growth, customer count, and whether a Series B process has started or been deliberately deferred?

2. Rippling is aggressively expanding from US into Europe and combines HR, IT, and Finance in a single platform. In head-to-head deals where Rippling is also being evaluated, what is your win rate and what is the specific decision factor that causes customers to choose Humaans?

3. You describe an Agentic AI Workforce that executes HR admin work end-to-end -- how many customers are using fully autonomous AI agents today versus the AI companion assistant, and what is the error rate or human intervention rate when agents execute complete workflow sequences?

4. The no-payroll gap is a real limitation for companies wanting a single vendor for global employment -- do you handle payroll directly, integrate with Deel or Remote for global payroll, or expect customers to maintain separate payroll systems, and how does this affect deal closure with HR buyers who want end-to-end ownership?

5. Your investor base includes Stewart Butterfield, Tobias Lutke, and Dylan Field -- how much active deal flow do these relationships generate, and is that channel a material percentage of new customer acquisition today?

6. HRIS switching costs are extremely high, which means your existing customers should expand as headcount grows -- what is your actual net revenue retention, and what is the largest customer by employee count currently on the platform?

7. European employment law is extremely complex and varies by country -- how do you handle jurisdiction-specific compliance (German works councils, French DUERP requirements, UK auto-enrollment pensions) within the platform, and does this compliance layer become a moat or a maintenance burden as regulations change?

8. Your data model is described as flexible and customizable -- does that flexibility introduce implementation complexity that lengthens sales cycles or creates support burden, and how do you balance configurability against time-to-value for new customers?

9. The HRIS market historically produces one or two dominant platforms per customer segment (Workday for enterprise, BambooHR for SMB). At 48 employees and $20M raised, what is the specific customer segment and company size where you will be definitively the best choice, and how do you defend that segment from being squeezed between Personio above and BambooHR below?

10. If an AI-native HR company were to emerge -- essentially a system where AI agents own the full people operations stack and the system of record is a secondary output -- how does that competitive scenario affect your roadmap, and is Humaans building toward that vision or defending the traditional HRIS category with AI augmentation?
