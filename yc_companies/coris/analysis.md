# Investment Memo: Coris
**YC Batch:** S22 | **Stage:** Series A | **Sector:** Fintech / Payments Risk / AI | **Location:** San Francisco, CA

---

## 1. Executive Summary

Coris is an AI-powered merchant risk and operations platform for payment processors, SaaS platforms, and banks. The company automates the full merchant risk lifecycle -- onboarding, underwriting, monitoring, and fraud detection -- replacing fragmented manual workflows with a unified AI-driven control plane. Named customers include GoFundMe, Kajabi, Clio, and Cherry; investors include YC, Lux Capital, and Pathlight Ventures, with a $3.7M raise reported in February 2024. Founded in 2022 by two fintech operators with deep domain credentials from Google, WePay, PayPal, and Paysafe, Coris is addressing a structurally painful and high-stakes problem: the majority of payment platforms manage merchant risk through spreadsheets, fragmented vendor tools, and manual analyst review. Coris's vertical depth, multi-product platform, and the experience density of its founding team make this a compelling investment at the Series A stage -- provided commercial traction metrics support the valuation.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2022 |
| YC Batch | S22 (Summer 2022) |
| Team Size | 10 |
| HQ | San Francisco, CA |
| Website | coris.ai |
| Business Model | B2B SaaS; platform fee + usage-based components |
| Investors | YC, Lux Capital, Pathlight Ventures |
| Status | Active |

Coris provides the risk infrastructure layer that payment platforms and banks need to safely onboard merchants, monitor their activity, detect fraud in real time, and run efficient risk operations. The product covers the full merchant lifecycle with modular depth: from initial underwriting through ongoing portfolio monitoring, transaction-level fraud detection, and AI agent-driven case resolution.

---

## 3. Problem and Market Opportunity

**The Problem:** Merchant risk management at payment platforms is a $10B+ operational cost problem:
- Payment processors and SaaS platforms embedding payments are legally liable for the merchants they onboard and the transactions they process
- Traditional merchant underwriting requires manual review of business documents, financial data, and web presence -- taking hours to days per merchant application
- Portfolio monitoring is reactive: risk events are discovered through chargebacks, disputes, and regulatory complaints rather than proactive signals
- Transaction fraud at the merchant level is systematically undermonitored because most fraud tools focus on the cardholder, not the merchant pattern
- Analyst teams drown in alert noise; a typical risk analyst handles 50-200 alerts per day with high false positive rates

**The Market:**
- Global payment processing volumes exceed $5T annually
- Merchant fraud and chargebacks cost the payments industry $40B+ per year
- The SaaS platform payments enablement wave is creating thousands of new merchant risk programs at companies that have never built risk infrastructure before
- Compliance obligations for money transmission (KYC/KYB, AML, MATCH list screening) are increasing under FinCEN and state licensing authorities

**Why Now:** The maturation of AI agents capable of autonomous case resolution -- combined with the explosion of embedded finance creating new risk programs at non-payments-native companies -- creates a unique window. Coris's AI agents can now automate the repetitive triage-and-resolution work that previously required teams of analysts, precisely as the market is creating more of it.

---

## 4. Product and Technology

**Core Platform Modules:**

| Module | Function |
|---|---|
| Merchant Intelligence | Centralized risk profiles combining internal data, third-party signals, proprietary models, and Coris intelligence; powers underwriting decisions |
| Risk Platform | Configurable workflow engine for merchant underwriting, monitoring, and investigations; rules, routing, and resolution in one system |
| Transaction Monitoring | Real-time card and ACH fraud detection using merchant-level signals (not just payer data); blocks suspicious transactions before money moves; integrates with Stripe and Adyen |
| AI Assistants | Natural-language agents that research merchants, summarize cases, explain data patterns, and enable analyst decisions in minutes rather than hours |
| AI Agents (Operators) | Autonomous agents that run risk playbooks -- decisioning alerts, pausing payouts, resolving routine cases end-to-end with full audit trails |
| Managed Risk | Fully outsourced risk operations: Coris deploys a complete risk program, then transitions ownership to the customer when they are ready |

**Key Differentiators:**
- **Merchant-level transaction monitoring:** Most fraud tools monitor at the card/payer level; Coris monitors at the merchant behavioral level -- flagging suspicious merchant patterns (sudden volume spikes, geographic anomalies, category shifts) that precede fraud losses
- **Managed Risk pathway:** Coris can serve as a customer's entire risk team initially, then transition to a self-managed model -- this lowers barrier to adoption for companies without existing risk infrastructure
- **Audit trails on AI agents:** In a regulated payments context, full audit trails for autonomous agent decisions are non-negotiable; Coris builds this from the ground up
- **Stripe and Adyen native integration:** Connecting at the processor level reduces integration friction significantly

**Technical Moat:** The combination of proprietary merchant intelligence (Coris's own risk models built from cross-customer signal aggregation) with customer-specific rule engines and AI agents creates a compounding data advantage. Each new platform customer enriches the shared intelligence layer.

---

## 5. Business Model

- **Primary Buyers:** Risk teams at payment platforms, SaaS platforms with embedded payments, ISOs, and banks with merchant acquiring programs
- **Pricing:** Not publicly disclosed; likely platform fee plus per-merchant or per-transaction component for monitoring modules; Managed Risk likely a separate retainer
- **Land and Expand:** Land with Merchant Intelligence or Risk Platform, expand to Transaction Monitoring, add AI Agents, optionally offer Managed Risk as a managed service entry
- **Switching Costs:** Extremely high once integrated: Coris holds historical merchant risk data, trained rules, AI agent configurations, and workflow history. Migration would be months of work and would forfeit accumulated intelligence.
- **Revenue Quality:** Payment risk is mission-critical and non-discretionary for regulated platforms -- a Coris customer who has integrated deeply is essentially permanent
- **Managed Risk Expansion:** The fully managed service creates a high-ACV relationship and a natural transition to platform licensing as the customer matures

---

## 6. Traction and Metrics

- **Named Customers:** GoFundMe, Kajabi, Clio, Cherry -- a diverse, recognizable set of logos spanning consumer platforms, SaaS, and vertical fintech
- **Fundraising:** $3.7M total raised (as of Feb 2024 per VentureBeat); investors include Lux Capital (top-tier deep tech VC) and Pathlight Ventures
- **Team Size:** 10 people -- lean but functional for an enterprise B2B company at this stage
- **Hiring Signal:** 1 active job posting -- consistent with a deliberate enterprise sales-led motion
- **Press:** VentureBeat coverage with AI-driven paradigm shift in SMB risk management framing -- indicates media recognition as a category definer

**Gaps:** No ARR, customer count beyond named logos, NRR, or transaction volume processed metrics are publicly available. Given the S22 vintage (4 years in), there should be meaningful commercial scale at this point.

---

## 7. Team

| Name | Role | Background |
|---|---|---|
| Vinodh Poyyapakkam | Co-Founder | Payments fraud, SMB risk, and compliance: Google, WePay, Paysafe, PayPal, Accenture |
| Shyam Maddali | Co-Founder | Ex-WePay, ex-eBay |

**Why This Team:** Vinodh is one of the most credentialed founders possible for this specific problem:
- **WePay (acquired by JPMorgan Chase):** WePay built merchant risk infrastructure for SaaS platforms -- exactly the customer profile Coris serves. Vinodh experienced firsthand what it takes to scale this problem.
- **PayPal and Paysafe:** Exposure to enterprise-scale fraud and compliance infrastructure at global payment networks
- **Google:** Likely Payments-related (Google Pay ecosystem)
- **Accenture:** Financial services consulting background provides enterprise sales and stakeholder navigation experience

Shyam's WePay and eBay experience complements Vinodh's by adding marketplace/platform-side risk context (eBay is a large-scale seller risk management operation). The two founders have highly complementary domain expertise on both the platform side and the payment infrastructure side.

This is as strong a domain-matched founding team as one could design for this market. They have lived the problem at exactly the companies (WePay) that Coris's customers want to emulate.

---

## 8. Competitive Landscape

| Competitor | Positioning vs. Coris |
|---|---|
| Stripe Radar | Card-level fraud; does not address merchant-level risk or KYB workflows |
| Sardine | Fraud and AML platform; strong technically but broader scope; less merchant-specific depth |
| Unit21 | Fraud and AML case management; B2B with bank/fintech focus; no merchant intelligence layer |
| Sift | Transaction fraud; card-level focus; no merchant underwriting |
| Middesk | KYB (business verification); point solution, not a full risk platform |
| Persona | Identity verification and KYB; point solution |
| Alloy | Decisioning orchestration for banking; overlapping use case for underwriting |

**Key Insight:** Coris occupies a distinct position as a merchant-specific risk platform that covers the full lifecycle (underwriting to monitoring to fraud detection to AI case resolution) in one system. Competitors either specialize in KYB, card-level fraud, or general AML/case management without the merchant behavioral intelligence layer. The unified platform is a genuine differentiation when the alternative is buying and integrating 3-5 point solutions.

---

## 9. Risk Factors

1. **Stripe Competitive Response:** Stripe has strong incentive to build merchant risk management natively and could bundle it as a Stripe-native offering, creating competitive pressure for Coris customers who are Stripe-native.
2. **Market Education:** Smaller SaaS platforms may not yet understand that they are liable for merchant risk under payment facilitation arrangements.
3. **Enterprise Sales Velocity:** With 10 people including 2 founders, enterprise sales cycles for payment risk infrastructure can be 6-12 months.
4. **AI Agent Reliability:** Autonomous agents that pause payouts or block transactions must have extremely high precision; false positives have direct customer revenue impact.
5. **Data Privacy and Cross-Customer Intelligence:** Aggregating merchant signals across customers for the shared intelligence layer requires careful data governance.
6. **Pricing Pressure:** As AI commoditizes parts of the workflow (KYB checks, basic eligibility), point solution pricing will compress.

---

## 10. Investment Thesis

**Bull Case:** Coris is the WePay/JPMorgan-era thesis applied to the SaaS payments wave: every company embedding payments needs merchant risk infrastructure, and almost none of them can build it themselves. Coris's founding team built this infrastructure at WePay and PayPal and has translated that into a commercial product with recognizable enterprise customers. The full-lifecycle platform (underwriting through AI agent resolution), combined with the Managed Risk service pathway for customers without existing risk teams, creates a natural land-and-expand motion with very high switching costs. If Coris can expand beyond the current customer base to 50-100 platform customers in the next 12-18 months, the ARR profile should support a strong Series A.

**Bear Case:** If Stripe builds a comprehensive merchant risk management product and bundles it with Stripe Connect, Coris's core TAM shrinks significantly. The 10-person team running a multi-product platform with enterprise customers is lean; execution risk is real. At 4 years in (S22), if ARR is not at $3M+, the growth trajectory may not support the venture return profile.

**Overall:** This is a high-conviction investment based on the founding team's domain expertise, the quality of named customers, the multi-product platform depth, and the structural market need. The primary diligence priority is ARR and growth rate to size the Series A appropriately.

---

## 11. Recommendation and Next Steps

**Recommendation:** Prioritize for Series A due diligence. The founding team's domain credentials and customer reference quality are top decile for this stage. Request financial data room access immediately.

**Diligence Priorities:**
- ARR, MRR, and trailing 12-month growth rate
- Net Revenue Retention and gross logo churn
- CAC by segment (SaaS platforms vs. ISOs vs. banks) and payback period
- Pipeline size and average sales cycle duration
- Competitive win/loss breakdown -- specifically who they are displacing and losing to
- AI agent accuracy rates and false positive rates in production
- Data governance architecture for cross-customer intelligence layer

---

## Founder Questions

1. **ARR and growth:** What is your current ARR, and what has been your growth rate over the past 12 months? What does the mix look like between platform fee and usage-based revenue?

2. **WePay learnings:** You built merchant risk at WePay before it was acquired by JPMorgan. What did you learn there that directly shapes how you have built Coris -- and what mistakes from WePay are you explicitly avoiding?

3. **AI agent precision:** Your AI agents autonomously pause payouts and block transactions. What is the false positive rate in production, and how do you handle cases where an agent takes a wrong action? What is the recovery process for a merchant who was incorrectly blocked?

4. **Stripe risk:** Stripe Connect already has basic KYB and risk features for their platform customers. How do you win against Stripe-native tooling, and how do you respond when a prospect says they will just wait for Stripe to build this?

5. **Managed Risk economics:** The Managed Risk offering is interesting -- you operate the risk program and then hand it off. What is the ACV of a Managed Risk engagement, and what drives a customer's decision to transition to self-managed?

6. **Transaction monitoring differentiation:** Most fraud tools monitor at the card/payer level. How does your merchant-level transaction monitoring work technically, and can you give a concrete example of a fraud pattern you caught that card-level tools would have missed?

7. **Cross-customer intelligence:** You aggregate signal across customers for your shared intelligence layer. How do you handle data governance and customer consent for this aggregation? Have any enterprise customers pushed back on this?

8. **Customer expansion:** GoFundMe, Kajabi, Clio, and Cherry are four very different businesses. What is the most common expansion motion within an existing account -- which modules do customers add after the initial deployment?

9. **Team and hiring:** With 10 people serving enterprise customers with a multi-product platform, where is the operational pressure most acute -- product, customer success, or sales? What are the first 5 hires you would make with Series A capital?

10. **Competitive moat timeline:** If a well-funded startup decided to replicate Coris starting today -- full-stack merchant risk platform with AI agents -- how long would it take them to reach your level of product depth and customer trust, and what would be the hardest thing for them to replicate?
