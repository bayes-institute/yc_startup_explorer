# Fazeshift -- Investment Memo

**Batch:** S24 | **Status:** Active | **Team:** 8 | **Founded:** 2023 | **HQ:** San Francisco, CA

---

## 1. Company Overview

Fazeshift is an AI-powered Accounts Receivable (AR) automation platform that replaces the manual, labor-intensive workflows involved in getting paid. The company automates the full order-to-cash cycle -- cash application, collections, contract review, billing, payment disputes, credit management, and customer onboarding -- through a suite of specialized AI agents that connect across ERP, CRM, banking, and payment platforms including NetSuite, QuickBooks, Stripe, Salesforce, HubSpot, and DocuSign.

Founded by Caitlin Leksana (CEO, HBS MBA, BCG, prior startup CEO) and Timmy Galvin (CTO, dual MIT CS degrees, HBS MBA, 7-year nuclear submarine officer, prior fintech AI engineer), Fazeshift is backed by Garry Tan as group partner and has raised approximately $21M total: a $4M seed round in January 2025 and a $17M round closed in May 2026 per Crunchbase reporting.

---

## 2. Problem & Market

Accounts Receivable is one of the most friction-laden back-office functions in B2B companies. A typical mid-market company with $20-200M in revenue may have 3-15 AR staff manually: matching incoming bank payments to open invoices (cash application), calling and emailing overdue customers (collections), reviewing contracts to ensure billing accuracy, and managing payment disputes, credit risk assessments, and customer onboarding paperwork.

The core problem is fragmentation: customer data lives in Salesforce or HubSpot, billing in NetSuite or QuickBooks, payments in Stripe or a bank lockbox, contracts in DocuSign. No single system sees the full picture, so humans act as connective tissue -- a role that AI agents can structurally replace.

The global AR automation market is estimated at $3-5B and growing at 15-20% annually, but the true TAM is the labor currently allocated to the problem: tens of billions in aggregate AR staff costs across the US B2B market alone.

---

## 3. Solution & Product

Fazeshift deploys modular AI agents across eight AR workflows:

- **Cash Application Agent** -- 99% match accuracy claimed; processes all payment types, reduces exceptions requiring human review
- **Collections Agent** -- personalized outreach automation, optimized send timing, real-time DSO analytics, human escalation for complex cases
- **Contract Review Agent** -- extracts billing terms from contracts, flags milestone triggers, prevents revenue leakage from billing errors
- **Billing Agent** -- automates invoice creation and delivery
- **Payment Portal** -- customer-facing self-service payment interface
- **Credit Agent** -- automates credit risk assessment for new customers
- **Payment Dispute Agent** -- routes and resolves payment disputes
- **Onboarding Agent** -- automates new customer onboarding documentation

Integration layer: real-time, bi-directional sync with NetSuite, QuickBooks, Stripe, Salesforce, HubSpot, DocuSign, and bank accounts. SOC 1 & 2 Type II compliant, SSO, GDPR compliant, no model training on customer data.

The key architectural insight: AR automation requires connecting fragmented data sources -- Fazeshift integration infrastructure is the moat. Any competitor must solve the same data connectivity problem, which takes 12-18 months to build properly.

---

## 4. Business Model

Fazeshift uses an enterprise SaaS model with likely usage-based or seat-based components. Specific pricing is not public, but the positioning is as a replacement for AR headcount, implying ACV in the $50K-$500K+ range for mid-market and enterprise accounts.

The ROI narrative is strong: if a single AR staff member costs $65-90K fully loaded, and Fazeshift automates the work of 3-5 people, the customer has a clear 3-6 month payback period at $100-200K ACV. This makes enterprise sales cycles shorter and CFO approval easier.

The company raised a $17M round in May 2026, implying investors have seen strong early commercial traction. The absence of job postings (0 listed) may reflect a lean GTM strategy or recent hiring while investing in product.

---

## 5. Traction & Milestones

- **$4M seed** closed January 2025 (Axios coverage)
- **$17M round** closed May 2026 (Crunchbase exclusive, described as investors betting on AI-powered finance ops)
- **Total raised: approximately $21M** -- significant capital for an 8-person team, suggesting aggressive product investment before scaling GTM
- **Garry Tan as group partner** -- YC president/CEO directly involved; indicates YC considers this a high-conviction bet
- **Customer testimonials:** "With Fazeshift, we were able to custom-build our existing process into an automated software" -- suggests flexibility and configurability that enterprise buyers require
- **S24 launch:** "Better Accounts Receivable, with zero employees" -- bold and memorable YC launch framing

Revenue and customer count are not publicly disclosed. The $17M round at the 8-person stage strongly suggests either strong pilot metrics or signed initial ARR that justified the valuation.

---

## 6. Competitive Landscape

| Competitor | Positioning | Threat Level |
|---|---|---|
| HighRadius | Dominant enterprise AR AI platform | High -- market leader, deep integrations |
| Billtrust | Mid-market AR automation | High -- direct competitor |
| Versapay | Collaborative AR / payment portal | Medium -- different go-to-market |
| Tesorio | Cash flow forecasting + collections | Medium -- narrower scope |
| Gaviti | SMB collections automation | Low -- different segment |
| NetSuite native AR | ERP-bundled basic AR | Medium -- bundled risk |

The key competitive question is whether Fazeshift can displace HighRadius, which has a 10-year head start and deep enterprise relationships. The answer likely lies in: (1) faster deployment vs. HighRadius 9-18 month implementation cycles, (2) modern LLM-powered accuracy vs. older ML models, and (3) willingness to serve mid-market accounts that HighRadius ignores.

Fazeshift structural advantage over pure SaaS competitors is the integration layer -- connecting 6+ platforms in a data-consistent way is genuinely hard. The $17M funding suggests investors believe the integration infrastructure is defensible.

---

## 7. Team Assessment

**Caitlin Leksana (CEO):** Harvard Business School MBA, 2 years at BCG (tech advisory), then CEO of a crypto marketing automation startup where she sold to Square Enix, dYdX, and the founder of Marvel Studios. Direct prior experience building B2B sales processes and experiencing AR pain firsthand. Strong commercial and product instincts.

**Timmy Galvin (CTO):** Two MIT CS degrees, HBS MBA, 7 years as a nuclear submarine officer (extreme operational discipline and reliability standards), taught cybersecurity at the US Naval Academy, holds a software patent for data algorithms, and previously worked at a fintech startup using AI to automate bank operations. The combination of deep CS, military operational rigor, and prior fintech AI experience is almost exactly what AR automation requires: systems that cannot fail, data that must be accurate, and financial workflows that demand auditability.

This is an unusually strong founding pair for a fintech infrastructure company: one commercial and domain expert, one deep technical expert with financial systems experience. The MIT/HBS/BCG pedigree will open enterprise doors. The operational background from the Navy and BCG suggests execution discipline.

---

## 8. Risks & Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| HighRadius and incumbents fight back with AI upgrades | High | Fazeshift speed-to-value and modern LLM accuracy advantage needs to hold for 18-24 months |
| Enterprise sales cycles slow growth | Medium | ROI narrative (replacing headcount) accelerates CFO buy-in |
| Integration complexity causes implementation failures | Medium | SOC 2 compliance, configurable workflow engine, engineering depth |
| Small team (8 people) vs. large enterprise expectations | Medium | $17M raise enables rapid hiring; operational discipline from military background |
| ERP vendors bundle AR automation natively | Medium | NetSuite native AR is weak; Salesforce Revenue Cloud is limited -- multi-ERP coverage is the moat |
| LLM hallucinations in financial data | Low-Medium | No model training on customer data; deterministic validation layers on top of inference |

---

## 9. Investment Thesis

Fazeshift is attacking a large, labor-intensive back-office function at the exact moment when LLM-powered data extraction and workflow automation have become capable enough to replace human judgment in structured financial processes. The founding team is technically excellent and commercially credible. The integration infrastructure -- connecting banks, ERPs, CRMs, and contract management systems -- is a genuine moat that takes years to replicate.

The bull case: Fazeshift becomes the category leader in mid-market AR automation for companies with $50M-$1B in revenue that HighRadius ignores or overcharges. It wins by being faster to deploy, more accurate, and better integrated. As AI penetration in finance operations accelerates, Fazeshift expands from AR into AP (Accounts Payable), then broader CFO suite functions. The total opportunity is a multi-hundred-million-dollar ARR business.

The bear case: HighRadius and Oracle/NetSuite accelerate their own AI roadmaps, squeezing Fazeshift window. Alternatively, Fazeshift discovers that enterprise AR buyers are more conservative than anticipated, slowing sales cycles and extending time to scale.

At the current $21M raised with an 8-person team, the company has room to scale significantly before reaching Series B territory. The $17M round at this team size suggests either very high ACV contracts or investor conviction in the technology -- either is a positive signal.

---

## 10. Key Metrics to Watch

1. **ARR and growth rate** -- particularly whether the $17M raise was preceded by meaningful ARR or is primarily a technology bet
2. **Average ACV** -- is Fazeshift winning $50K deals (good) or $500K deals (great)?
3. **Implementation time** -- can they deploy in days/weeks vs. HighRadius months?
4. **Cash application accuracy rate** -- the claimed 99% is a specific, verifiable metric
5. **DSO reduction for customers** -- the ultimate business outcome metric
6. **Net Revenue Retention** -- do customers expand usage across more agent modules over time?
7. **Customer count by segment** -- are they winning mid-market, enterprise, or both?
8. **Headcount growth post-$17M round** -- how quickly are they scaling the team?

---

## 11. Verdict / Recommendation

**High Conviction -- Proceed to Detailed Diligence**

Fazeshift has the right product (AI agents for a labor-intensive, data-fragmented workflow), the right team (technical depth + commercial credibility + domain experience), the right timing (LLMs now capable of financial data extraction), and early investor conviction (Garry Tan, $21M raised). The addressable market is large and the incumbent (HighRadius) is vulnerable to a faster, cheaper, better-integrated challenger.

The primary diligence questions are around ARR, implementation velocity, and customer retention. If those metrics hold up, Fazeshift is a strong candidate for a Series A or B investment, with a credible path to becoming the category-defining AR automation platform for mid-market and lower-enterprise companies.

---

## 10 Founder Questions

1. What is the current ARR, how many customers are live in production, and what is the typical ACV? Are deals signed and not yet deployed, or are most customers actively using the platform?

2. What does a typical implementation look like -- time from contract signing to going live, resources required from the customer team, and common blockers that slow deployment?

3. HighRadius has significant market share and is investing in AI upgrades. What is the competitive win rate against them, and what are the top three reasons customers choose Fazeshift?

4. The cash application agent claims 99% match accuracy. What is the methodology for measuring this, and what happens to the 1% -- does it go to a human queue, and how does that compare to customer baseline accuracy before Fazeshift?

5. The company has raised $21M with an 8-person team. What does the capital deployment plan look like -- primarily investing in product and integrations, or ramping GTM? What does the team look like 12 months from now?

6. How does the no-model-training-on-customer-data commitment work technically -- is the architecture RAG with customer data in context, or a different approach? How does the system ensure hallucinations do not cause financial errors?

7. What is the integration development roadmap -- which ERP/CRM/payment platforms are next, and how long does adding a new integration typically take?

8. Revenue leakage from contract-to-billing mismatches is a large but underappreciated problem. Is there data on how much revenue the contract review agent recovers for customers, and how is that measured?

9. AR automation touches highly sensitive financial data. What is the incident response plan for a customer data breach, and have there been any security events to date?

10. What is the vision beyond AR -- does the roadmap extend to AP automation, a full CFO suite, or something else? And at what scale of ARR does that expansion make sense?
