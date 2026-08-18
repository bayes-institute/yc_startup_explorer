# Investment Memo: Closera

**Date:** August 2026
**Batch:** YC S25 | **Stage:** Pre-seed/YC | **Sector:** AI, E-commerce, B2B SaaS | **Location:** New York City, NY

---

## 1. Executive Summary

Closera builds an AI-powered shopping agent that embeds directly into e-commerce storefronts, acting as a virtual sales associate that converts browsing sessions into purchases. The company claims a 600% increase in conversion rate, a 36% increase in average order value (AOV), and a 12% increase in order size for merchant customers. Founded in 2025 by two Stanford alumni with deep Google and AI pedigrees, Closera is backed by YC S25 and advised by partner Gustaf Alstromer. The team is among the strongest in the batch. The primary risk is differentiation in an increasingly crowded AI-for-commerce landscape; the claimed metrics require rigorous A/B validation before committing capital.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Closera |
| Website | closera.com |
| Founded | 2025 |
| Batch | YC S25 |
| Team Size | 2 |
| HQ | New York City, NY |
| YC Partner | Gustaf Alstromer |

Closera deploys an AI shopping agent on merchant storefronts. The agent builds a Customer Graph for each visitor, adapts to the brand voice, and applies a Guardian Protocol to prevent off-brand or hallucinated responses. The company positions itself as a consultative selling tool rather than a traditional chatbot, targeting the behavioral gap between a top human sales associate and an average anonymous online visit.

---

## 3. Problem

E-commerce conversion rates have been stubbornly low for two decades, hovering around 1-3% across most verticals. Online stores present static catalog experiences to heterogeneous buyers with varying intent, context, and knowledge. Human retail associates close sales at dramatically higher rates because they ask questions, surface relevant products, handle objections, and personalize the interaction in real time. Most e-commerce stores have no equivalent capability. Rules-based chatbots and algorithmic recommendation engines fail to replicate genuine consultative selling. The result is massive revenue left on the table: a merchant converting at 2% who reaches 4% doubles revenue on identical traffic.

---

## 4. Solution

Closera deploys an AI agent on the storefront that behaves like the merchant's best sales associate. Key components:

- **Customer Graph:** Builds a dynamic profile of visitor intent, preferences, and context in real time, enabling hyper-personalized recommendations and conversational guidance.
- **Brand Customization:** The agent adopts the merchant's tone, product knowledge, and selling style, creating a consistent brand experience rather than a generic chatbot.
- **Consultative Selling Loop:** The agent proactively asks qualifying questions, surfaces relevant products, handles objections, and guides the user toward purchase.
- **Guardian Protocol:** A safety layer preventing hallucinations, incorrect product information, or off-brand responses that could damage merchant trust.

The product integrates with existing e-commerce stacks without requiring storefronts to be rebuilt.

---

## 5. Market Opportunity

Global e-commerce GMV exceeded USD 6 trillion in 2024 and is projected to reach USD 8 trillion by 2027. Key addressable spend:

- Global e-commerce personalization software market: estimated USD 5-7B, growing approximately 20% annually.
- Merchants already spend heavily on traffic acquisition (Google Ads, Meta), making conversion rate improvement extremely high ROI.
- The AI shopping agent category is nascent with no dominant incumbent. First-mover advantage combined with proprietary behavioral data could be durable.

Closera's serviceable market is any DTC e-commerce merchant willing to pay for conversion optimization -- hundreds of thousands in the US alone, millions globally.

---

## 6. Business Model

Pricing is not publicly disclosed. Standard models for conversion-optimization SaaS include:
- **SaaS subscription** based on store GMV, traffic volume, or seat count.
- **Performance-based** pricing tied to incremental revenue generated.

Given the strength of claimed metrics, a performance-based or hybrid model would create strong merchant alignment. Gustaf Alstromer's consumer growth expertise is well-suited to advising on GTM design.

---

## 7. Traction and Metrics

Claimed outcomes: 600% increase in conversion rate, 36% increase in AOV, 12% increase in order size. These are extraordinary claims that, if independently verified, would represent among the strongest unit economics in CRO software. The company was founded in 2025 and is at the early customer/pilot stage. No specific customer counts or ARR figures are publicly available. Key due diligence centers on whether the conversion lift metrics derive from controlled A/B tests or anecdotal observations, and on the breadth of the merchant cohort producing these results.

---

## 8. Competitive Landscape

| Competitor | Approach | Weakness vs. Closera |
|---|---|---|
| Octane AI | Quiz-based personalization | Prescriptive, not conversational |
| Rebuy | Algorithmic recommendations | No agentic conversation layer |
| Gorgias | Customer service AI | Reactive, not proactive selling |
| Rep AI | AI shopping assistant | Similar positioning; differentiation unclear |
| Tidio | Chatbot with AI | Generic, not merchant-specialized |

The risk is that Shopify deploys a native AI shopping assistant, or that Salesforce Commerce Cloud ships agent features. Closera's defensibility depends on accumulating Customer Graph data faster than competitors and building brand-specific fine-tuning that a generic platform cannot replicate.


---

## 9. Team

**Anmol Tukrel -- Co-Founder and CEO.** Stanford CS. Former Google PM with P&L responsibility for monetizing Gemini, NotebookLM, and Flow. Previously APM on Gmail and Photos. In high school, built an app with users in 120+ countries, named one of TechCrunch's top AI stories of the year. Featured in a Google commercial alongside a Nobel Prize winner, a Turing Award winner, and the Prime Minister of Canada.

**Chinmay Patel -- Co-Founder.** Stanford BS/MS CS, joint master's program at Harvard and MIT. Advised F500 companies on AI automation at BCG. Built AI to analyze drone footage for investment insights at Point72. Shipped creator products to millions at Roblox. Collaborated with John Hennessy (Alphabet Chairman, former Stanford President) on ReadRite, a platform to combat online misinformation.

**Assessment:** Exceptional founding team. Both founders have built AI products at scale, understand enterprise sales cycles, and have direct experience monetizing AI at Google-level complexity. This is one of the strongest S25 teams on paper.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Unverified conversion lift claims | High | Require audited A/B test data from multiple merchants before investment |
| Shopify builds natively | High | Build merchant-specific data moats; prioritize platform agnosticism |
| Small team (2) for GTM and product | Medium | YC network and Gustaf Alstromer expertise accelerate hires |
| Crowded AI-for-commerce space | Medium | Proprietary Customer Graph and brand fine-tuning differentiate |
| Pricing model undefined | Low | Strong founders can iterate quickly on GTM |

---

## 11. Investment Recommendation

**Verdict: Conditional Interest -- High Conviction on Team, Due Diligence Required on Metrics**

Closera has the strongest founding team credential profile in this cohort. Both founders have built and monetized AI products at Google-scale. The claimed metrics are extraordinary and, if substantiated, would justify aggressive follow-on. The primary risk is that the metrics come from a small or uncontrolled sample.

**Recommended action:** Request merchant-level A/B test data, cohort retention data, and at least 3-5 reference customer interviews before committing. If metrics hold, this is a strong seed investment at YC standard terms.

---

## Founder Questions

1. Walk us through the methodology behind the 600% conversion lift claim. How many merchants were in the cohort, over what time period, and was this a controlled A/B experiment or observational data?

2. Who are your first five paying customers and what verticals are they in? What was the sales cycle length and how did you acquire them?

3. How does the Customer Graph work technically? What signals does it use, how does it persist across sessions, and what happens for first-time anonymous visitors?

4. What does the Guardian Protocol prevent specifically? Give examples of failure modes already encountered and how the protocol caught them.

5. What is your current pricing model and how did you arrive at it? Is it flat-rate SaaS, GMV-based, or performance/revenue-share?

6. How are you thinking about Shopify launching native AI shopping features? What is your strategy if they ship an agentic assistant to all Shopify merchants by default?

7. What does your integration process look like for a new merchant? How long from contract to live deployment, and what is required from the merchant's technical team?

8. Where is customer data stored and processed? How do you handle PII for end-consumers and what is your GDPR/CCPA compliance posture?

9. What is the single metric you track above all others as a proxy for product-market fit? How is it trending week-over-week?

10. If you had 18 months and USD 3M in the bank starting today, what does the company look like at the end in terms of ARR, customer count, and team size?
