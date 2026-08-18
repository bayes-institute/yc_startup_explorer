# Investment Memo: Ponyrun

**Batch:** W22 | **Stage:** Early | **Location:** San Francisco, CA | **Team Size:** 3
**Tagline:** Automate prospect research at scale
**Website:** http://www.ponyrun.ai

---

## 1. Industry Reality and Underlying Pain

Sales development is one of the most labor-intensive and data-quality-sensitive functions in any B2B organization. The core problem is this: the people who receive cold outreach are not equally qualified, but the cost of evaluating qualification manually is nearly as high as the cost of the outreach itself.

A typical SDR spends 30 to 40 percent of their working time on research, visiting LinkedIn profiles, reading company websites, checking funding news, trying to determine whether a prospect is senior enough, at the right company stage, in the right role, with the right likely pain. This research is manual, repetitive, low-skill, and high-volume work. It does not require judgment; it requires synthesis of publicly available information against a fixed set of evaluation criteria. That is precisely the kind of task that AI should automate.

The downstream consequence of poor prospect qualification is severe: misrouted meetings that waste AE time, high email unsubscribe rates that damage sender reputation, SDR burnout from endless low-signal research, and ultimately pipeline that looks full but converts poorly.

## 2. Why This Problem Deserves a Company Now

The LLM revolution changed the economics of this problem in 2022 to 2024. Models can now read and synthesize unstructured web content at a cost that makes per-person automated evaluation economically viable. APIs for accessing structured professional data have proliferated and become accessible at smaller scale. The sales engagement tooling market has not solved the evaluation problem: tools like Apollo and ZoomInfo provide data, but not judgment. Ponyrun's insight is that the bottleneck is not data access but data synthesis and evaluation against bespoke criteria.

The timing is also driven by market forces: SDR headcount is being cut at technology companies as AI-augmented sales processes become more accepted. The companies that survive this transition are the ones that automate the research workflow rather than just automating the outreach.

## 3. What Customers Did Before

Before Ponyrun, teams had four options for prospect evaluation. Manual SDR research takes 5 to 15 minutes per prospect and does not scale economically beyond 30 to 50 evaluated prospects per SDR per day. Enrichment tools like ZoomInfo, Clearbit, and Apollo provide data fields but do not evaluate fit; the SDR still has to read and assess. Virtual assistants and offshore research teams are somewhat scalable but slow (24 to 48 hour turnaround), inconsistent in quality, and require significant management overhead. Scoring models in CRMs use rules-based lead scoring that is brittle and requires ongoing manual maintenance.

## 4. Product Mechanics

Ponyrun takes a clean, functional approach to the evaluation problem.

Input: User provides either a LinkedIn search URL (which defines a pool of prospects) or a CSV list of people.

Evaluation criteria: User specifies in natural language what they want to evaluate, for example: Has this person recently changed jobs? Does their current company show signs of Series B fundraising? Are they likely a buyer for enterprise DevOps tooling? Would they be a strong candidate for a senior product role?

Research and synthesis: Ponyrun accesses available public information about each person (primarily LinkedIn) and evaluates them against the stated criteria.

Output: A structured response for each person, evaluated, scored, or sorted by fit, delivered at scale and speed that is impossible manually.

The product's elegance is in the natural language evaluation specification. Rather than requiring users to build complex scoring rules or train a model, they simply describe what a good prospect looks like in plain language.

## 5. Key Wedge and Differentiation

Ponyrun's differentiation is bespoke evaluation at scale rather than generic data enrichment.

Every company has a different ideal customer profile. A company selling compliance tooling to financial services firms has entirely different evaluation criteria than one selling DevTools to engineering leaders at seed-stage startups. Standard enrichment tools produce the same data for every customer. Ponyrun's natural language evaluation interface means the evaluation logic is specified by the customer, not baked into the product, making the output genuinely useful rather than a data dump.

Key wedge factors: Non-technical user interface means no ML expertise or data engineering required. Multi-use-case flexibility means the same core product works for sales (prospect fit), recruiting (candidate fit), and other evaluation contexts. Speed enables automated evaluation at hundreds or thousands of prospects per hour versus 5 to 15 minutes per prospect manually.

## 6. Customer Profile

The primary ICP is B2B technology companies with active outbound sales motions, 10 to 200 employees, with SDR or BDR functions and a defined ideal customer profile that requires more nuance than simple firmographic filtering.

The secondary ICP is recruiting teams, particularly at high-growth startups, that are sourcing candidates from LinkedIn at scale and need to pre-screen large pools before scheduling calls. This is the Should you interview them? use case explicitly described in Ponyrun's positioning.

The tertiary ICP is VC and PE firms conducting deal sourcing, competitive intelligence, or portfolio recruiting at scale.

Buyer: Sales Operations, Head of Sales, VP Sales, Chief of Staff at high-growth startups. Budget typically sits in sales and marketing or in G&A as a recruiting tool.

## 7. Business Model and Pricing

Ponyrun's website returned a 404 at the time of research, which suggests the product may be in a period of repositioning or limited access. Based on the company description and category norms, the likely model is usage-based or seat-based SaaS with a credit system for evaluations. Per-evaluation pricing at $0.10 to $0.50 per prospect plus a platform fee is common in this category. Clay.com (the closest comparable tool) charges $149 to $800+ per month depending on credits. For large sales teams (100+ SDRs), the evaluation workload is substantial enough to support five-figure annual contracts.

The unit economics are compelling: if Ponyrun costs $500 per month and saves 5 SDRs 2 hours per day of manual research at $25 per hour loaded cost, the monthly savings are $5,000, a 10x ROI. This makes the sales conversation straightforward.

## 8. Competitive Landscape

The most direct competitor is Clay.com, which also uses AI to research and enrich prospects at scale. Clay is more powerful and flexible for technical users (it functions almost like a spreadsheet with API-calling capabilities), but that power creates complexity. Ponyrun's differentiation is simplicity: a non-technical SDR can specify evaluation criteria in plain English and get results without needing to understand APIs or waterfall enrichment logic.

Other competitors include Apollo.io (data plus sequencing with basic scoring), ZoomInfo (enterprise data with intent signals), Seamless.AI (real-time data with no evaluation layer), and Persana AI (AI prospecting with some customization).

The risk: Clay has substantial funding and a strong community. If Clay ships a simplified NL interface that matches Ponyrun's ease of use, the differentiation collapses. LinkedIn's own AI features and Sales Navigator's improving recommendation algorithms also compete for the same workflow.

## 9. Expansion Path

Near-term (0 to 18 months): Deepen LinkedIn data access, since the quality of Ponyrun's evaluation is constrained by the depth and freshness of LinkedIn data available. Add more data sources including company news, SEC filings, GitHub activity, and job postings as evaluation signals. Build CRM integration (Salesforce, HubSpot) so evaluated prospects flow directly into sales workflows.

Medium-term (18 to 36 months): Expand into full outreach orchestration: evaluate, prioritize, personalize, and sequence, all in one workflow. Move into recruiting as a first-class product line: sourcing plus evaluation plus ATS integration. Build an API or platform play that allows customers to embed Ponyrun's evaluation capabilities in their own tools.

Long-term: If Ponyrun sees millions of evaluations across thousands of customers, it can identify patterns that make its models better, which company types are high-converters, which signals predict deal closures. This data could create a proprietary intelligence layer that enrichment tools cannot replicate.

## 10. What Is Missing from Public Data

Product status is unclear: the 404 on the website is concerning and needs to be investigated directly. Revenue traction data (ARR, customer count) is not available. How Ponyrun accesses LinkedIn data at scale, whether through official partnerships, third-party data providers, or scraping, is a key legal and operational risk. Accuracy and precision metrics on evaluations are not public. Differentiation from Clay has not been clearly established from public information alone. Team background detail: Neil Chen's LinkedIn references a prior company (Nimbus), and his bio seems partially recycled.

## 11. Founder Interview Questions

1. The Ponyrun website currently returns a 404. Is the product live and generating revenue, and if so, how are customers finding and accessing it today?

2. What is your current customer count and MRR? What does your month-over-month retention look like?

3. How does Ponyrun access LinkedIn data at scale? Have you received any legal notices from LinkedIn, and how do you think about this risk as you grow?

4. Walk me through a specific customer: who are they, how did they find you, what evaluation criteria do they use, and what measurable outcome has Ponyrun driven for their sales or recruiting function?

5. Clay.com has a sophisticated and well-funded product that also uses AI for prospect research at scale. How specifically does Ponyrun beat Clay for a prospect who is evaluating both tools?

6. What is the quality signal you use internally to measure whether your evaluations are accurate? Have you run controlled experiments comparing Ponyrun's evaluation to human SDR judgment on the same prospect list?

7. The natural language evaluation interface is the core differentiator. What prevents a well-funded competitor like Apollo, ZoomInfo, or Salesforce from shipping a similar NL interface on top of their existing data moat?

8. You have two founders with strong engineering backgrounds at TikTok and Facebook. Who owns the go-to-market motion, and what does your current sales process look like?

9. Recruiting is mentioned as a secondary use case alongside sales prospecting. Which ICP has shown stronger product-market fit so far, and does the product roadmap prioritize one over the other?

10. What does the ideal outcome look like for you in five years: is this a company that gets acquired by a sales intelligence incumbent like ZoomInfo or Apollo, or do you intend to build an independent platform?
