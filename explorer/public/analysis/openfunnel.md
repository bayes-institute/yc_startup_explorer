# Investment Memo: Openbenchmarks (YC F24)
Filed under folder: openfunnel -- company has pivoted/rebranded to Openbenchmarks

Tagline: Openbenchmarks helps Agents pick the right vendors via Benchmarking
Batch: Fall 2024 | Status: Active | Team: 4 | Location: San Francisco
Website: openbenchmarks.com

---

## 1. Industry Reality and Underlying Pain

Software discovery and purchasing is undergoing a structural shift. For decades, the go-to-market playbook was built on the assumption that a human buyer would evaluate vendors: read a G2 review, watch a demo, talk to sales. That assumption is breaking. AI agents are increasingly the first interface between a company budget and a vendor product -- agents that search, compare, and recommend software autonomously.

The problem is that agents do not trust marketing copy or SEO-optimized landing pages. They trust structured, independently verifiable data. Benchmarks. Vendor comparisons. Third-party evaluations. The current benchmarking ecosystem is fragmented, vendor-sponsored, or incomplete. Most public benchmarks measure academic performance on narrow tasks. There is no credible, independent, continuously updated evaluation layer that agents can reliably cite when recommending or purchasing tools, APIs, or software services.

For vendors, this creates an existential visibility problem: if an AI agent never considers your product in its recommendation because you lack verifiable benchmark data, you have lost a deal that never even reached a human. This is fundamentally different from losing on price or feature set -- it is being excluded from consideration entirely.

## 2. Why This Problem Deserves a Company Now

The timing is driven by two simultaneous forces. First, agentic AI is rapidly moving from demos to deployed production workflows. Procurement agents, code-writing agents, and research agents are being embedded inside enterprises at scale. The infrastructure to support how those agents make vendor selections does not yet exist. Second, traditional SEO-based discovery is degrading in utility precisely as AI search and reasoning models become the default interface to the internet -- a trend the founders have publicly analyzed in Forbes across multiple articles on topics including how reasoning models are killing traditional search.

Early entrants who establish themselves as the trusted, independent benchmark authority will have a structural moat: once agents are trained on or consistently cite a benchmark source, switching costs are very high. The window to establish that authority is 12 to 24 months before larger players such as G2, Gartner, and hyperscalers recognize the threat and attempt to occupy this space.

---

## 3. What Customers Did Before

Vendors seeking discovery by AI-first buyers had no structured alternative. They relied on traditional SEO and content marketing (increasingly ineffective as reasoning models bypass web pages), G2/Capterra reviews (human-authored, not structured for agent consumption), self-published benchmarks (lacking credibility because they are self-published), and developer-focused communities like GitHub stars or Hacker News threads (signal-rich but not machine-readable or standardized).

Buyers or their agents had similarly poor alternatives: scraping disparate documentation, running their own internal evals (expensive, time-consuming), or defaulting to brand recognition, which advantages incumbents unfairly.

---

## 4. Product Mechanics

Openbenchmarks operates on two rails.

Public benchmarking layer: Open, independent evaluations across APIs, developer tools, infrastructure vendors, and AI models. Structured for agent consumption with machine-readable formats, stable URLs, and citation-friendly outputs. Agents consulting these benchmarks get standardized comparisons across cost, latency, accuracy, and reliability dimensions.

Private analytics product (revenue layer): Vendors pay for private benchmarking runs that show exactly how their product performs against specific competitors across specific criteria. This includes gap analysis -- where the vendor is losing -- and presumably a path to improvement. This is the B2B SaaS monetization vehicle: sell intelligence back to vendors who need to win agent attention.

The flywheel is elegant: more public benchmarks attract more agent citations, which drives more vendor anxiety about their standing, which converts to private analytics subscriptions. The public good subsidizes the private revenue.

---

## 5. Key Wedge and Differentiation

The wedge is independence and structural trust. Any vendor can publish their own benchmarks; the value of Openbenchmarks is that neither buyer nor agent has reason to distrust them. This is the same moat Underwriters Laboratories built in safety certification or what FICO built in credit scoring -- authority through consistent, verified neutrality.

Secondary differentiation: the founders have backgrounds in cloud/AI infrastructure scaling (Oracle 23ai Cloud DB across GCP, Azure, AWS) and ML research (distributed large-scale ML at American Express AI Labs, agentic AI for PropTech). They understand both the infrastructure side of the products they are benchmarking and the agent behaviors they are serving. The GitHub presence (openbenchmarks-labs) suggests open-source components, which would further anchor community trust and agent training data inclusion.

---

## 6. Customer Profile

Benchmark consumers: AI agents, developers, and procurement teams evaluating APIs and software tools -- primarily in technical buyer organizations. Initially developer-tools companies and AI-native teams.

Paying customers: Software vendors, API providers, and SaaS companies who are watching their inbound from agent-assisted pipelines and want to understand and improve their agent-visibility score. Early adopters would be growth-stage B2B SaaS companies and API-first businesses -- payment APIs, LLM APIs, data APIs -- where a single agent-recommended deal can be worth hundreds of thousands of dollars in ARR. The addressable market expands as agentic procurement becomes mainstream -- eventually any vendor selling to businesses becomes a potential customer.

---

## 7. Business Model and Pricing

The visible model is a two-sided structure: free and open public benchmarks drive traffic, agent citations, and vendor urgency, while paid private analytics let vendors see detailed competitive positioning and improvement pathways. Pricing is not publicly disclosed. Likely land-and-expand SaaS with tiered access: basic benchmark visibility (freemium), advanced gap analysis and competitor deep-dives (mid-market), and custom enterprise benchmark design (high ACV). The enterprise tier likely includes ongoing monitoring and alerts when competitive standing changes. A plausible comp is G2 vendor intelligence, which charges vendors thousands per month for review analytics and competitive positioning data.

---

## 8. Competitive Landscape

No company has explicitly positioned around agent-readable vendor benchmarks at launch. Closest analogues are G2, TrustRadius, and Gartner Peer Insights (human-review platforms not structured for agent consumption with vendor-funded dynamics that create trust issues) and MLCommons/HELM (academic ML benchmarks that are not commercial and narrow to ML models rather than SaaS tools broadly). Emerging threats include hyperscalers that could build native benchmarking into their marketplaces, and large LLM providers that could bake vendor selection directly into agent workflows. These risks require Openbenchmarks to move fast enough to establish citation authority before being disintermediated.

---

## 9. Expansion Path

Phase 1 targets developer tools and API benchmarks -- highest signal/noise ratio, easiest to benchmark objectively, fastest to reach agent-training inclusion. Phase 2 expands to broader SaaS categories such as CRM, security tools, and data infrastructure, where each new category is a new TAM expansion for the private analytics product. Phase 3 aims to become the Underwriters Laboratories of software -- a certification and compliance layer where vendors pay for Openbenchmarks certification and agents are trained to prefer certified vendors, shifting the business from analytics to a recurring standards-body model with substantially higher margins. International expansion eventually targets European and APAC markets where regulatory pressure on AI transparency creates additional demand for independent evaluations.

---

## 10. What Is Missing from Public Data

No ARR, customer count, or benchmark catalog size has been disclosed. The agent citation mechanism -- how exactly agents discover and trust Openbenchmarks outputs -- is unclear from public data; it is unknown whether there is a formal integration with LLM providers or whether this is organic through web crawling. The rigor and reproducibility of the evaluation methodology is unstated, which is foundational to the trust moat. The pivot from OpenFunnel to Openbenchmarks is not fully explained in public materials; the rationale and timing matter for understanding founder conviction. There is no evidence of paying customers in public data.

---

## 11. Founder Interview Questions

1. OpenFunnel to Openbenchmarks appears to be a meaningful pivot -- what did you learn from OpenFunnel that led you here, and how long ago did you make this shift?

2. When an AI agent actually cites or uses your benchmarks today, what does that look like mechanistically -- is it web search retrieval, a structured API call, or something else?

3. Who are your first two or three paying private analytics customers, and what did they pay? What drove the conversion from free benchmark consumer to paid subscriber?

4. How do you ensure your benchmarks remain independent and trustworthy when you are simultaneously selling analytics to the vendors being benchmarked? What is your governance model?

5. What is the size and composition of your public benchmark catalog today -- how many categories, how many vendors evaluated, and how frequently are they refreshed?

6. Large LLM providers could plausibly incorporate vendor recommendation logic directly into their models. How do you position against that risk?

7. Your Forbes bylines suggest you have been building a thought leadership moat in the agent engine optimization space -- how directly does that content drive customer acquisition or agent citation volume?

8. What does the benchmarking methodology look like for something as qualitative as a CRM or a marketing tool, where performance is harder to quantify than API latency?

9. Given both co-founders have deep ML and cloud infrastructure backgrounds, do you see Openbenchmarks eventually moving into model-level evaluation competing with LMSYS or staying in the software-vendor layer?

10. What would it take for a major marketplace such as AWS Marketplace or Salesforce AppExchange to integrate your benchmarks natively, and have you had those conversations?
