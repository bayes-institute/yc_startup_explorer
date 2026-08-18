# PromptLoop -- VC Investment Memo

**Batch:** W22 | **Stage:** Early Growth | **Team Size:** 2 | **Location:** San Francisco
**Tagline:** AI agents to build B2B datasets

---

## 1. Industry Reality and Underlying Pain

Go-to-market (GTM) teams -- sales development reps, account executives, demand generation
marketers, and revenue operations analysts -- spend a disproportionate share of their time on
a problem that is not their core job: finding out basic facts about prospective companies. Is
this company in our target industry? How many employees do they have? Do they use our
competitor's product? Did they recently raise funding? Who is the right person to contact?

The traditional solution has been data providers (ZoomInfo, Apollo, Clearbit, LinkedIn Sales
Navigator) that sell access to databases of pre-scraped company and contact records. These
databases are large but structurally limited: they reflect data that was accurate at the time
of scraping (which may be months or years ago), they capture only what was publicly available
then (excluding dynamic signals like recent product launches, job postings, or pricing changes),
and they are by definition generic -- every competitor who buys the same database is working
with the same information.

The result: sales teams build outbound sequences based on stale signals from commoditized
sources, generating mediocre response rates and wasting SDR time on accounts that do not fit
the ideal customer profile. Revenue operations spends significant cycles on data hygiene --
reconciling CRM records with current reality.

---

## 2. Why This Problem Deserves a Company Now

The key technical unlock is that large language models can now navigate websites, read content,
and extract specific, structured data points in response to natural language questions --
reliably, at scale, and at a cost structure that makes per-account research economically viable.

Before LLMs, web scraping required deterministic parsers: XPath selectors or CSS selectors
specific to each website's HTML structure, which broke every time the website was redesigned.
Maintaining these parsers at scale across thousands of company websites was prohibitively
expensive. This meant static databases were the only economically viable solution.

LLMs change this: a well-prompted model can read a company's homepage, pricing page, blog, and
job postings and answer specific questions without requiring any website-specific parser.
PromptLoop compounds this by training custom AI models to navigate and extract more reliably
than general-purpose LLMs, and by providing infrastructure to run these agents against thousands
of URLs simultaneously.

The second timing factor: the proliferation of AI-native GTM tools (Clay, Apollo, HubSpot) has
created a buyer who is sophisticated about AI-augmented research workflows and is actively
looking for better data than the commodity providers offer.

---

## 3. What Customers Did Before

Before PromptLoop, GTM and research teams worked around the static-data-provider problem through:

- **Manual research:** SDRs manually visited company websites, checked LinkedIn, and read news
  articles -- 10-30 minutes per account for meaningful qualification. At scale, this is the
  primary bottleneck to outbound volume.
- **ZoomInfo, Apollo, and similar providers:** Purchased access to pre-scraped databases and
  accepted stale data as a cost of doing business. Extensive data hygiene workflows consumed
  ops bandwidth.
- **Virtual assistants and offshore research teams:** Delegated manual research to offshore
  teams at $5-15/hour. This works for moderate volumes but introduces quality inconsistency and
  does not scale to 10,000+ account research runs.
- **Internal scraping tools:** Some sophisticated ops teams built internal Python scrapers, but
  these required engineering maintenance and broke on website changes.
- **Competing AI tools (Clay):** Clay emerged as the category pioneer for AI-augmented data
  enrichment and became the benchmark that PromptLoop explicitly positions against.

---

## 4. Product Mechanics

PromptLoop provides a platform for GTM and research teams to define research tasks and run them
against large lists of company URLs:

**Core workflow:**
1. User inputs a list of company URLs (or the system helps find companies matching target
   criteria).
2. User defines data points to extract -- either from a template library or custom natural
   language questions.
3. PromptLoop's custom AI models crawl the websites, extract answers, and return structured data
   with citations to source content.
4. Results are delivered as a CSV, pushed to HubSpot/Salesforce via integration, or returned
   via REST API for custom applications.

**Scale:** 10,000+ accounts can be processed simultaneously -- the primary competitive advantage
over any manual research workflow.

**Cost structure:** PromptLoop claims 10% of the cost of manual research. At $0.015-$0.035 per
credit and 200-300 companies per 1,000 credits, the cost is roughly $0.05-$0.18 per company
researched -- compared to $5-15 per company for a research VA.

**Custom AI models:** The company trains proprietary models on web navigation and extraction
tasks, updating them weekly. This is the core competitive moat claim.

**Integration layer:** HubSpot and Salesforce native integrations, REST API for custom systems.

---

## 5. Key Wedge and Differentiation

**Freshness and customizability.** PromptLoop's data is pulled live from the web at the time
of the research run -- it reflects what is on a company's website today, not 6 months ago. For
signals like "is this company actively hiring?" or "have they changed their pricing?", live data
is categorically better than database data.

**Question specificity.** Database providers can answer "how many employees does this company
have?" because that is a field they capture. PromptLoop can answer "does this company's pricing
page mention enterprise SSO support?" -- a question too idiosyncratic for any database provider
to pre-index.

The explicit comparison to Clay in their FAQ reveals the competitive positioning: PromptLoop's
custom-trained models versus Clay's general-purpose AI waterfall. This battle is ultimately
about extraction accuracy and cost efficiency on complex, website-specific research tasks.

---

## 6. Customer Profile

**Primary buyers:**
- Sales development representatives (SDRs) and their managers at B2B SaaS companies
- Revenue operations (RevOps) teams responsible for CRM data quality and lead routing
- Market research analysts at consulting firms, investment firms, or large enterprises
- Growth marketers building targeted outbound lists for account-based marketing

**Named accounts:** CenterOak appears prominently on the pricing page (multiple logo images),
suggesting they are a reference customer. CenterOak is a private equity firm -- indicating the
research use case extends to investment research, not just GTM.

**Pricing spectrum:** The $18/month individual plan and $400+/month team plan suggest PromptLoop
serves a very wide range -- from individual SDRs to teams running 50,000+ accounts per month.

---

## 7. Business Model and Pricing

Pricing is public and transparently credit-based:

**Free tier:** 500 credits (approximately 100-150 companies at basic research depth)

**Individual:** $18/month -- 1,000 credits/month, equivalent to 200-300 companies. Overage at
$0.035/credit. Remarkably low price point for individual SDRs, suggesting a volume/conversion
play over margin.

**Team:** Starting at $400/month -- volume pricing as low as $0.015/credit for 5,000-50,000+
monthly credits. At $0.015/credit and 200 companies per 1,000 credits, this is approximately
$0.075 per company researched at scale.

**Implicit enterprise tier:** Custom AI models in Excel, enterprise API access, and CRM
integrations suggest a higher-ACV enterprise conversation.

The economics at the team level are compelling: a team spending $400-$2,000/month on PromptLoop
and processing 5,000-25,000 accounts monthly is replacing 2-5 weeks of SDR manual research
time -- an obvious ROI for any sales leader.

The credit model creates natural expansion revenue as teams find more use cases (ongoing
monitoring, competitive intelligence, market mapping).

---

## 8. Competitive Landscape

| Competitor | Positioning | Gap vs. PromptLoop |
|---|---|---|
| Clay | AI-powered data enrichment, no-code workflows | More no-code/visual; PromptLoop claims better custom model accuracy |
| Apollo.io | Contact and company database with AI features | Primarily database-driven; limited live web extraction |
| ZoomInfo | Enterprise B2B data platform | Static database; no live extraction capability |
| Clearbit | Firmographic enrichment API | API-only, database-driven; limited real-time capability |
| Browse.ai | No-code web scraper | Requires site-specific setup; less AI-native |
| PhantomBuster | LinkedIn and social scraping automation | Narrow channel; compliance risk with LinkedIn ToS |

The Clay comparison is most important: Clay is a better-funded, more feature-rich product with
a strong growth marketer community. PromptLoop's differentiation must ultimately rest on accuracy
on complex extraction tasks and price efficiency at scale.

---

## 9. Expansion Path

**Near term:**
- Expand the template library for specific verticals (healthcare, financial services, legal)
  where compliance and market segmentation questions are highly specific.
- Improve people-level data capabilities (contact finding, role research) alongside company-level
  research -- this completes the GTM research workflow.
- Deepen Salesforce and HubSpot integrations to enable ongoing monitoring (not just one-time
  enrichment) -- accounts monitored weekly for buying signals generate continuous credit
  consumption.

**Medium term:**
- **Vertical market products:** Dental clinic data and CPA firm data are already listed as
  products -- suggesting a pre-built dataset product for industries where the same research
  questions apply to thousands of targets.
- **Competitive intelligence:** Monitoring competitor websites, pricing pages, and feature
  releases at scale -- a high-value use case for product and strategy teams.
- **Investment research:** The CenterOak reference customer suggests PE and VC firms are a
  high-ACV customer segment.

**Long term:**
- Build toward a data marketplace where PromptLoop-generated research on specific company
  attributes can be purchased as a dataset, creating recurring revenue without incremental
  computation.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** PromptLoop has been operating since W22 (2022) with a
  two-person team. No funding rounds disclosed and no public ARR figures -- it is unclear
  whether this is a capital-efficient profitable business or a pre-revenue product.
- **Accuracy benchmarks:** What is PromptLoop's extraction accuracy on complex natural language
  questions versus Clay versus a human researcher? This is the core product claim with no
  public validation.
- **Comparison to Clay in practice:** PromptLoop explicitly positions against Clay, but Clay
  is growing very fast with a strong community. Understanding where customers choose PromptLoop
  over Clay would clarify the competitive moat.
- **Retention and expansion:** With credit-based pricing, is PromptLoop growing within accounts
  (customers using more credits over time) or is it a one-time tool that teams exhaust?
- **Custom model training details:** The claim of weekly model updates is significant -- what
  is the training dataset, how is accuracy measured, and what is the cost structure versus
  standard API providers?

---

## 11. Founder Interview Questions

1. You have been operating since W22 (2022) -- what is your current ARR and growth rate, and
   have you taken any capital since YC, or are you operating as a bootstrapped profitable
   business?

2. You explicitly compare to Clay in your FAQ -- what is the most common reason a customer
   chooses PromptLoop over Clay, and when does Clay win?

3. What is your extraction accuracy on complex natural language questions -- for example,
   "does this company use Salesforce as their CRM?" -- compared to a human researcher reviewing
   the same website, and how do you measure this systematically?

4. CenterOak (a PE firm) appears to be a prominent customer -- are investment research and
   private equity due diligence meaningful segments of your revenue, and how different is the
   product experience for a PE analyst versus an SDR?

5. The custom AI model claim (trained specifically for web navigation and extraction, updated
   weekly) is significant -- can you describe what that training process looks like, what data
   it is trained on, and how it differs in practice from a well-prompted general-purpose LLM?

6. At team size 2, what is the operational model -- are all infrastructure, model training,
   integrations, and customer support handled by the two founders? How do you think about the
   team scaling constraint?

7. What is the credit expansion rate within accounts -- do customers who start on the individual
   or team plan grow their usage meaningfully over time, and what drives that expansion?

8. You mention 10k+ accounts can be processed simultaneously -- what is the underlying
   infrastructure, and what is the actual latency and cost structure for a 10,000-company
   research run?

9. Vertical data products (dental clinic data, CPA firm data) appear on your pricing page --
   are these pre-built datasets you sell as a product, or templates for running PromptLoop
   searches? What is the business model for those?

10. What does the path to scale look like from a team of 2 -- do you intend to stay lean and
    capital-efficient, or are you actively seeking growth capital to hire and compete with
    better-funded players like Clay?
