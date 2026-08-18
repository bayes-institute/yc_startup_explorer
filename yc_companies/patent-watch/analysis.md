# Patent Watch -- VC Investment Memo

**Batch:** F25 (Fall 2025) | **Status:** Active | **Team:** 4 | **Location:** Romania
**Website:** patentwatch.ai | **Stage:** Pre-Series A, seed funded
**Investors:** Y Combinator, FundersClub (lead), Transpose Platform, Blast
**Funding:** 2.8M seed round closed

---

## 1. Industry Reality and Underlying Pain

The global patent system represents one of the most underutilized financial assets in the corporate world. US companies collectively hold millions of patents, each costing 10,000 to 50,000 to file and maintain over a 20-year lifetime -- yet the vast majority of these assets generate zero licensing or enforcement revenue for their holders. The primary reason is not that patents lack merit; it is that the process of identifying infringement, building the evidentiary record, and executing on monetization is extraordinarily expensive, slow, and expertise-intensive.

A single infringement analysis -- reading patent claims, mapping them to a suspected infringing product, and producing a claim chart documenting the correspondence element by element -- can take a specialized patent attorney 20-40 hours and cost 10,000 to 50,000. Multiplied across a portfolio of hundreds or thousands of patents, the economics of systematic enforcement are prohibitive for all but the largest technology companies and specialized patent assertion entities (PAEs). The result: most patent portfolios collect dust, companies facing infringement have no early warning, and potential licensing revenue goes uncaptured.

The prior-art and validity side of the market is equally painful: companies facing litigation or preparing patents for licensing need invalidity searches that require mining millions of prior-art documents, a process that is similarly expensive and slow.

---

## 2. Why This Problem Deserves a Company Now

Patent Watch's seed investor rationale is articulate: large language models and modern search infrastructure are now at a point where this work can be automated reliably, not just as rough drafts but as production-quality deliverables. This is the specific technical unlocking that changes the economics.

Claim chart generation -- the core document of patent infringement analysis -- is inherently a structured reasoning task: map each element of a patent claim to corresponding features of a product. This is exactly the kind of multi-step legal reasoning that modern LLMs can perform with high fidelity when guided by domain-specific context. The same applies to prior-art search, which is fundamentally a semantic retrieval problem across a massive corpus of technical documents.

What was previously a 40-hour attorney task can now become a 10-minute automated workflow. This does not eliminate the role of IP counsel but dramatically changes the economics of who can afford to pursue patent monetization and at what scale.

---

## 3. What Customers Did Before

- **In-house IP teams at large enterprises**: maintained large patent portfolios with dedicated patent engineers and outside counsel, but could only systematically review a fraction of their assets against the market due to per-analysis cost.
- **Patent assertion entities (PAEs)**: built specialized internal tooling and large analyst teams to identify infringement at scale. This is the existing industrialized model -- Patent Watch is essentially offering the PAE playbook as software.
- **IP boutique law firms**: handled infringement analysis and licensing on a matter-by-matter basis, billing high hourly rates with long timelines.
- **Traditional patent analytics platforms** (Derwent, Anaqua, PatSnap): provided patent portfolio management, citation analysis, and landscaping, but not automated infringement analysis or claim charting.
- **Companies in wind-downs**: often sold patent portfolios at deep discounts because they lacked the resources to identify and pursue infringing parties before the sale.

---

## 4. Product Mechanics

Patent Watch's platform automates three core IP workflows:

**1. Infringement Detection:** The system interprets patent claims (parsing legal claim language into structured logical elements), searches across competing products and public technical specifications, and identifies products that potentially infringe each claim element by element. The output is a preliminary infringement analysis that tells the user who is infringing and how.

**2. Claim Chart Generation:** For identified infringement targets, the platform generates formal claim charts -- the standard legal document used in licensing negotiations and litigation -- documenting the correspondence between each patent claim element and the accused product's features. These charts, previously the primary deliverable of 10,000-50,000 attorney engagements, are produced automatically.

**3. AI Invalidity and Prior Art Search:** The platform also performs the defensive analysis -- searching prior art to assess whether a patent is vulnerable to invalidity challenges. This is essential for M&A diligence (assessing whether an acquired patent portfolio is defensible) and for preparing patents for enforcement (ensuring they will hold up in court).

Use cases include: identifying licensing and litigation targets, generating cease-and-desist letter support, finding counter-litigation ammunition, valuing IP in corporate wind-downs, and accelerating M&A diligence on IP assets. The company claims a customer can go from patent to identified infringement targets in 10 minutes.

---

## 5. Key Wedge and Differentiation

Patent Watch's wedge is workflow completeness in a market that has been served by point tools. Existing platforms provide patent search and landscape analytics; Patent Watch extends through to the actionable output -- claim charts and infringement analysis -- that directly converts into licensing conversations or litigation preparation.

The differentiation from general-purpose AI tools is domain specificity: patent claim interpretation requires understanding legal claim construction doctrine, the one-claim-element-at-a-time mapping methodology, and the difference between literal infringement and doctrine of equivalents. A generalist LLM without patent-specific fine-tuning and domain structure produces unreliable output that cannot be used in legal proceedings.

The differentiation from incumbent platforms (PatSnap, Anaqua) is the shift from analytics to action: incumbents help you understand your portfolio; Patent Watch helps you monetize it.

---

## 6. Customer Profile

**Primary buyers:** IP and legal teams at technology companies with established patent portfolios, specialized IP licensing and enforcement firms, M&A advisory firms conducting IP diligence, companies undergoing wind-down or restructuring with IP assets to monetize.

**Champions:** Chief IP Counsel, Director of Intellectual Property, General Counsel, M&A transaction counsel.

**Adjacent buyers:** Patent assertion entities (PAEs) seeking to scale their existing workflows at lower cost; small and mid-sized companies that hold patents but previously could not afford systematic enforcement; universities and research institutions with technology transfer IP.

**Geographic note:** The founding team is Romania-based with a likely US-focused go-to-market, given that the US is the most active patent enforcement jurisdiction globally and where the highest-value licensing activity occurs.

---

## 7. Business Model and Pricing

Specific pricing has not been disclosed. The natural pricing model for this category is some combination of:
- **SaaS subscription** for ongoing portfolio monitoring and infringement detection (recurring revenue)
- **Per-analysis or per-claim-chart fees** for on-demand output generation
- **Success-based or contingency models** potentially relevant for pure patent monetization plays, though this creates alignment complexity for a software company

The 2.8M seed round is consistent with a team of four focused on product development and initial commercial traction. The target customer's current alternative is spending 10,000 to 50,000 per infringement analysis with outside counsel, creating enormous room for a software product priced well below the status quo while maintaining strong gross margins.

---

## 8. Competitive Landscape

- **PatSnap / Derwent Innovation**: large, established patent analytics platforms with landscape and portfolio management tools. Not focused on automated infringement analysis or claim charting.
- **AcclaimIP / Innography**: search-focused patent analytics tools. Same limitation.
- **TurboPatent / Specifio**: AI for patent drafting (prosecution side), not monetization/enforcement.
- **IPwe**: blockchain-based patent marketplace with some AI analytics. Focused on transactions, not automated infringement analysis.
- **Human IP litigation boutiques** (Desmarais, McKool Smith, WilmerHale IP): the true status quo alternative. Not software -- the competitive displacement is economics, not feature comparison.
- **Emerging AI competitors**: ClaimMaster, PatSnap Eureka, and potentially large legal AI platforms (Harvey, Lexion) could add patent-specific modules. This is the primary competitive risk.

The market is currently underserved by purpose-built software, giving Patent Watch a window to establish position before larger legal AI platforms move in.

---

## 9. Expansion Path

Near-term: establish the core infringement detection and claim charting product in the US market, targeting mid-sized technology companies and IP boutique law firms as first commercial accounts. Build reference customers with documented claim chart output quality.

Medium-term: expand from inbound IP monetization to portfolio intelligence -- proactive monitoring of competitor patent filings and product launches, alerting customers to new infringement opportunities as they emerge. Add integration with patent docketing and portfolio management systems (Anaqua, CPA Global).

Long-term: become the full-stack platform for IP monetization, adding licensing workflow management (negotiation tracking, licensing agreement templating, royalty modeling) and creating a network effect as more licensing transactions flow through the platform.

---

## 10. What Is Missing from Public Data

- Revenue and commercial traction are not disclosed -- it is unclear whether the product has paying customers beyond early pilots
- The accuracy and reliability of automated claim charts has not been independently validated; in legal contexts, errors in claim charts can be professionally damaging to the attorneys relying on them
- The founders' backgrounds are unconventional for this domain (day trading, digital advertising, Philips Research) -- it is unclear how they developed patent law domain expertise
- Regulatory risk: in most jurisdictions, providing legal analysis (including infringement analysis) constitutes the practice of law, which requires licensure. How Patent Watch navigates unauthorized practice of law (UPL) risk is not addressed publicly
- Sales motion is completely opaque -- no information on go-to-market strategy, whether they are selling directly to IP teams or through law firms
- No customer testimonials or case study evidence of successful monetization outcomes using the platform

---

## 11. Founder Interview Questions

1. Walk me through a live claim chart your system generated for a real patent against a real product. At what percentage of the elements is the automated output usable without attorney review, and what categories of error occur most frequently?

2. Infringement analysis and claim charting constitute legal work in most jurisdictions. How do you structure your product and terms of service to avoid unauthorized practice of law liability, and has this come up in any customer conversation?

3. Your founding backgrounds are in trading, advertising, and hardware research -- not IP law. Who on the team has deep patent prosecution or litigation experience, and who are your domain advisors?

4. You raised 2.8M at the seed. What does the 18-month plan look like in terms of revenue targets, team growth, and what milestone would you need to achieve to make a compelling Series A case?

5. Patent assertion entities are the existing industrialized version of what you are building as software. Have any PAEs become customers, evaluated the product, or tried to build something similar internally -- and what did they say?

6. Your use cases include M&A diligence. Patent diligence buyers (law firms, investment banks) are extremely brand-sensitive and risk-averse. Have you closed any M&A diligence engagements, and how did the output quality compare to the firm's own work?

7. The 10-minutes-from-patent-to-infringement-targets claim is a powerful hook. Walk me through what happens in those 10 minutes -- what inputs does a user provide, what data sources does the system query, and what exactly is in the output?

8. Prior art search is the other side of your platform. How do you access the prior art corpus -- are you using publicly available patent databases, academic literature, and product documentation -- and how current is your corpus?

9. What is your current pricing model, who are your first three paying customers, and what were the contract sizes?

10. Harvey AI and other legal AI platforms are well-funded and moving toward IP-specific capabilities. If a well-resourced competitor enters patent infringement automation in 18 months, what is your durable advantage, and what have you built in the next 6 months that they cannot quickly replicate?
