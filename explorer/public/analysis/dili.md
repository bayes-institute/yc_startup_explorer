# Investment Memo -- Dili

**Prepared:** August 2026
**Batch:** YC Summer 2023
**Stage:** Series A (recently closed)
**Sector:** AI Compliance Automation, Infrastructure Tech, B2B SaaS
**Location:** New York City, NY
**Group Partner:** Garry Tan
**Founders:** Anand Chaturvedi (Co-Founder and CEO), Brian Fernandez (Co-Founder)

---

## 1. Executive Summary

Dili is an AI-powered compliance automation platform built for the construction, energy, infrastructure, advanced manufacturing, and datacenter industries. The core product automates prevailing wage compliance, apprenticeship monitoring, and certified payroll review -- a critical pain point for developers and engineering-procurement-construction (EPC) firms pursuing federally funded projects under the Infrastructure Investment and Jobs Act (IIJA), the Inflation Reduction Act (IRA), and the CHIPS Act. The company has helped customers secure over $1 billion in federal funding through compliance adherence. In July 2026, Dili raised a $21.7M round from Khosla Ventures and Allianz, validating the thesis and signalling strong investor conviction. With 15 employees and 11 open job postings, the company is in rapid scaling mode. The founding team is exceptional: CEO Anand Chaturvedi brings Coinbase, Apple ML, and Kleiner Perkins credentials; co-founder Brian Fernandez provides domain expertise in physical industry compliance. Dili has the most compelling near-term revenue predictability of the five companies evaluated in this memo set -- compliance automation for federally funded projects is a non-optional spend for large contractors, and the regulatory tailwind is structural and multi-year.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2023 |
| Batch | YC S23 |
| Team Size | 15 |
| Funding | $21.7M (Series A, July 2026); prior YC + seed |
| Products | Full-service compliance monitoring, automated SaaS platform, look-back assessments |
| URL | dili.com |
| HQ | New York City, NY |
| Investors | Khosla Ventures, Allianz, YC, Brick and Mortar Ventures |

Dili began as a due diligence automation tool (evidenced by early YC launch posts) and has expanded to focus on prevailing wage and labor compliance automation for physical industries -- a more specific and defensible vertical than general due diligence. This pivot to compliance automation for federally funded infrastructure projects is well-timed: the IIJA ($1.2T), IRA ($369B in climate and energy), and CHIPS Act ($52B in semiconductor manufacturing) all require stringent Davis-Bacon prevailing wage and apprenticeship compliance from any recipient of federal funds.

---

## 3. Problem and Market Opportunity

**Problem:** Federal funding for infrastructure, energy, and manufacturing projects comes with complex compliance strings:
- **Prevailing Wage (Davis-Bacon Act):** All federally funded construction projects must pay workers at or above federally determined wage rates, which vary by trade, county, and project type
- **Apprenticeship requirements:** IRA-funded projects require 10-15% of labor hours from registered apprentices to qualify for full tax credits
- **Certified Payroll Reports:** Weekly payroll submissions required for every subcontractor on every federally funded project -- a massive paper and administrative burden
- **Penalty exposure:** Non-compliance can result in loss of federal funding, tax credit clawbacks (up to $1M+ per project), debarment from future federal contracts, and DOL audits

The current state of compliance is manual, fragmented, and error-prone: Excel spreadsheets, PDF payroll forms emailed back and forth, compliance consultants charging $50-150/hour to review documents, and no real-time oversight. A single large infrastructure project can involve 50-200 subcontractors, each submitting weekly certified payrolls -- thousands of documents requiring review per year.

**Market drivers:**
- IIJA: $1.2T over 10 years -- the largest infrastructure investment in US history
- IRA: $369B in climate/energy investment with strong apprenticeship requirements attached to tax credits
- CHIPS Act: $52B for domestic semiconductor manufacturing, all with prevailing wage requirements
- Total federal construction spend requiring compliance: estimated $150-250B annually over the next decade

**TAM:**
- Compliance consulting market for federal construction: estimated $5-8B annually
- Software penetration is sub-10% -- most compliance is still managed manually or via expensive consultants
- At 1-2% of managed compliance spend, Dili's TAM is $1.5-3B+ in SaaS revenue

---

## 4. Product and Technology

**Product suite:**

1. **Full-Service Compliance Monitoring:** End-to-end monitoring of prevailing wage, apprenticeship, and certified payroll -- Dili handles everything including former DOL and EPC compliance experts reviewing outputs
2. **Automated Software Platform:** Self-serve drag-and-drop payroll uploads, automated wage validation, real-time dashboards -- five minutes per week per contractor
3. **Look-Back Compliance Assessments:** Retroactive compliance audits on historical payroll data -- surfaces issues before DOL auditors do
4. **Alterations and Repairs Monitoring:** Specialised prevailing wage monitoring for A&R projects with unique classification and wage determination requirements
5. **Ongoing Monitoring:** Continuous real-time compliance oversight with automated alerts, exception flagging, and weekly status reports
6. **Compliance Training:** Hands-on training for contractors and project teams on prevailing wage, apprenticeship requirements, and certified payroll

**AI/technology layer:**
- **Certified Payroll Ingestion:** AI engine ingests certified payroll reports from any format (PDF, Excel, CSV) and auto-validates against prevailing wage requirements -- eliminating manual document review
- **Wage Determination:** Direct SAM.gov integration for current prevailing wage rates across all 50 states and counties; automatic mapping of correct wage determination to each project
- **Apprenticeship Tracking:** Monitor apprentice-to-journeyman ratios, track registered apprenticeship hours, ensure compliance with state and federal requirements across all subs

**Technical moat:** The moat is in the data layer -- Dili has processed real compliance data from real federal projects, which trains its models to recognise exceptions and edge cases. Each new project adds training signal that improves accuracy for all future projects. A new entrant would need years to accumulate equivalent training data. Additionally, the full-service component (actual compliance experts reviewing outputs) creates a hybrid human-AI model that provides accuracy guarantees that pure-software competitors cannot match.

---

## 5. Business Model and Revenue

**Revenue streams:**
- **Full-Service Compliance Monitoring:** Likely priced as a percentage of project value or fixed monthly retainer per project ($5,000-50,000+/month for large projects)
- **Automated Software Platform:** SaaS subscription per project or per contractor seat
- **Look-Back Assessments:** One-time professional services fee ($50,000-250,000 per look-back)
- **Ongoing Monitoring:** Recurring SaaS

**Revenue characteristics:**
- Sticky: Compliance is non-optional; customers who start mid-project cannot switch without risking their compliance record
- Large deal size: A single large infrastructure project (datacenter, highway, utility-scale solar) can be worth $100,000-500,000 annually to Dili
- Long contract duration: Multi-year federal construction projects create multi-year contracts
- Expansion: Every subcontractor on a project is a potential seat; every new project the customer wins is an expansion opportunity

**Gross margin:** SaaS + services hybrid. Software component should carry 70-80% margins; professional services 30-50%. Full-service compliance monitoring likely blends to 50-60% gross margins.

---

## 6. Traction and Customers

**Funding trajectory:**
- YC S23 (2023) -- accelerator
- TechCrunch Demo Day coverage (Sep 2023)
- Early 2024: coverage for "automating due diligence" (suggests pivot in progress)
- July 2026: $21.7M Series A from Khosla Ventures and Allianz -- the definitive traction signal

**Key metrics signalled:**
- $1B+ in federal funding secured for customers through compliance adherence
- Team scaled to 15 people with 11 open roles -- doubling headcount implied
- Customers span energy, infrastructure, datacenters, advanced manufacturing, and construction
- Allianz as an investor is notable -- Allianz is the world's largest insurance group and is deeply involved in infrastructure investment globally

**Media coverage:**
- TechCrunch (twice): Demo Day 2023 and July 2026 funding round
- Yahoo Finance: Series A coverage

**Assessment:** The $21.7M Series A from Khosla and Allianz in July 2026 is the strongest traction signal in this memo set. Khosla is highly selective (especially for infrastructure/hard tech); Allianz brings strategic validation that the enterprise customer base is real and paying.

---

## 7. Competitive Landscape

| Competitor | Approach | Weakness vs. Dili |
|---|---|---|
| LCP Group / traditional compliance consultants | Manual consulting | $50-150/hr; not scalable; no software layer |
| Procore | Project management | No compliance automation; no prevailing wage/payroll review |
| Arcoro (HCM for construction) | HR/payroll for construction | Payroll management, not compliance automation |
| Raken | Field data and daily reports | Field ops focus, not compliance |
| Davis-Bacon consulting firms | Manual determination | Not automated; no real-time monitoring |

**Key insight:** There is no well-funded, AI-native direct competitor to Dili in prevailing wage compliance automation. The market is served primarily by expensive manual consultants and legacy payroll software. Dili is the first mover with an AI-native, full-stack approach.

**Potential future competition:** Large construction management platforms (Procore, Autodesk) could build compliance modules. However, compliance expertise is a deep domain -- it requires knowledge of Davis-Bacon Act nuances, SAM.gov integration, state-level variations, and DOL audit procedures. This is not easily replicable by a PM team at a large company.

---

## 8. Team Assessment

**Anand Chaturvedi -- Co-Founder and CEO**
- Led engagement growth at Coinbase (YC S12) -- helped increase revenue by $50M; built KYC/AML compliance systems (directly relevant domain)
- ML research at Apple -- worked on new hardware products
- Kleiner Perkins Fellow -- top-tier VC affiliation demonstrating investor recognition pre-founding
- Georgia Tech BS + MS in Machine Learning -- strong technical foundation
- Twitter: @metanand -- active in tech community

This is an exceptional CEO profile: Coinbase KYC/AML experience means Anand has built compliance automation at scale in a heavily regulated industry before. Georgia Tech ML gives him the technical depth to evaluate and build AI models. The domain leap from financial compliance (KYC/AML) to construction compliance (Davis-Bacon) is non-trivial but the pattern-matching is direct -- regulated industries, government requirements, document review at scale.

**Brian Fernandez -- Co-Founder**
- "Building compliance automation that keeps America's big projects moving" -- domain-focused framing
- LinkedIn profile suggests physical industry compliance expertise -- provides the domain depth that Anand's financial compliance background complements

**Team Assessment:** One of the strongest founding team profiles in this memo set. Anand's Coinbase KYC/AML background is the most relevant possible preparation for this specific problem -- he has already automated compliance in a regulated industry. The Series A from Khosla (which does extensive founder reference checking) confirms the market's assessment of the team.

**Hiring signal:** 11 open job postings on a 15-person team is aggressive scaling -- implies strong revenue and the Series A provides the capital to approximately double headcount.

---

## 9. Investment Thesis

**Bull case:** Dili is building infrastructure-grade compliance software at exactly the moment that $1.5T+ in federal infrastructure investment is creating mandatory demand. Prevailing wage compliance is not a nice-to-have -- contractors who fail compliance reviews lose their federal funding and tax credits, creating existential stakes for non-compliance. Dili is the only AI-native full-stack compliance platform in this space. The regulatory tailwind is locked in: the IIJA, IRA, and CHIPS Act spending will continue for 5-10 years regardless of near-term political changes, as the projects are already in progress. The Allianz strategic investment gives Dili access to Allianz's infrastructure investment portfolio as a direct customer channel -- Allianz invests in $100B+ of infrastructure globally and needs compliance solutions for its portfolio companies.

**Comparable:** What AssemblyAI did for speech transcription APIs (replacing expensive, slow, manual transcription with API-first AI), Dili is doing for compliance document review -- replacing expensive, slow, manual consulting with AI-powered automation. The pattern of AI-API disruption of expensive professional services is validated.

---

## 10. Key Risks

| Risk | Severity | Mitigation |
|---|---|---|
| Political risk: IRA/IIJA rollback reduces prevailing wage requirements | Medium | Projects already funded and underway are locked in; near-term pipeline is protected even under policy changes |
| Procore or Autodesk building compliance modules | Medium | Deep domain expertise required; Dili's data moat is years ahead |
| Accuracy risk: AI compliance errors could expose customers to DOL audits | High | Full-service human-in-the-loop layer mitigates; Dili effectively provides a compliance guarantee |
| Geographic concentration in US federal market | Medium | EU and international infrastructure markets have similar requirements |
| Sales cycle length for government-adjacent enterprise deals | Medium | Demonstrated by existing enterprise traction and Khosla validation |
| Services scaling constraints (full-service requires expert compliance staff) | Low-Medium | Automation layer reduces expert headcount per dollar of revenue |

---

## 11. Recommendation and Rating

**Rating: STRONG BUY -- SERIES A JUST CLOSED**

Dili is the most de-risked investment in this memo set. The $21.7M Series A from Khosla Ventures and Allianz in July 2026 has already occurred -- this memo is relevant for evaluating Series B positioning or secondary market interest. The thesis is proven: regulatory tailwind is structural, the founding team has directly applicable domain experience, the product is working ($1B+ in federal funding secured for customers), and no AI-native direct competitor exists. The primary outstanding question is revenue scale -- understanding ARR and NRR at Series A would determine whether this is a $10-20M ARR business growing to $100M+ or an earlier-stage business with more execution risk. Given the $21.7M raised and 15-person team with 11 open roles, a $10-20M ARR run rate with strong NRR is the likely current state.

**For existing investors:** Dili should be on every infrastructure tech investor's watchlist for Series B. The Allianz relationship alone could drive $20-30M in ACV from a single strategic investor's portfolio.

**Suggested entry point:** Series B participation when raised, likely in 12-18 months at $60-100M pre-money based on growth trajectory implied by Series A.

---

## 10 Founder Questions

1. **What is the current ARR and MoM growth rate, and how did ARR grow from YC S23 graduation through the Series A close in July 2026?** The three-year arc from YC to $21.7M Series A is the core narrative; we want to understand the revenue trajectory that justified Khosla's bet.

2. **What is net revenue retention across your customer base -- are customers expanding as they win more federal projects?** In compliance automation, expansion revenue should be very high because each new project is a new contract. We want to confirm this is happening.

3. **Allianz is both an investor and a potential customer -- what does the commercial relationship look like, and how many of Allianz's infrastructure portfolio companies are on Dili's platform?** Strategic investors who also buy are the most powerful validation; the size of the Allianz commercial relationship matters.

4. **What is the accuracy rate of your AI on certified payroll review -- specifically, what percentage of flagged items are true compliance violations vs. false positives?** In a high-stakes compliance context, false positives waste contractor time and erode trust; false negatives expose customers to DOL audits. The accuracy number is critical.

5. **How does the product handle prevailing wage requirements for IRA-funded projects, which have different wage determination requirements than traditional Davis-Bacon?** The IRA introduced new wage rules in 2023-2024; we want to understand whether Dili has kept pace with the regulatory changes.

6. **What is the deal size distribution across your customer base -- what does a typical contract look like for a mid-size EPC vs. a large infrastructure developer?** Understanding whether the business is driven by many small contracts or fewer large ones shapes sales team design and CAC.

7. **Have any customers experienced DOL audit findings on projects managed through Dili, and if so, how did you handle it?** The ultimate test of a compliance product is what happens when regulators look; Dili's track record under actual DOL scrutiny is a key reference check.

8. **What is the product roadmap for expanding beyond prevailing wage and apprenticeship -- are there adjacent compliance domains (OSHA, environmental, EEOC) you plan to enter?** Compliance adjacencies could dramatically expand TAM; we want to understand the expansion thesis.

9. **The 11 open job postings on a 15-person team is aggressive -- what is the planned headcount in 12 months, and what is the distribution between product/engineering, sales, and compliance operations?** Hiring velocity and team composition at this stage reveals the strategic priority.

10. **If IRA tax credit requirements for apprenticeship and prevailing wage were substantially reduced or eliminated in the next Congress, what happens to your business?** We want to understand how much revenue is tied to IRA-specific compliance vs. traditional Davis-Bacon (which has existed since 1931 and is not subject to political reversal).
