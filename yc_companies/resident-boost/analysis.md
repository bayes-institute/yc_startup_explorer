# Investment Memo: Zuma (YC S21)

**Company:** Zuma (slug: resident-boost)
**Website:** https://www.getzuma.com
**Batch:** S21 (Summer 2021)
**Stage:** Seed+ / Growth (raised $6.7M Seed led by a16z, Nov 2021; 50-person team implies substantial follow-on capital)
**Team Size:** 50
**Location:** Los Angeles, CA
**Founders:** Shiv Gettu, Kendrick Bradley
**Industries:** B2B, Proptech, AI

---

## 1. Industry Reality and Underlying Pain

Multifamily apartment leasing is a conversion problem masquerading as a staffing problem. The average on-site leasing agent manages 150-250 units and handles inbound inquiries during business hours only. Industry data consistently shows that response time within the first five minutes of a lead inquiry is the single strongest predictor of conversion, yet the structural reality of the job makes sub-five-minute response impossible at scale. The result: 30-40% of inbound leasing inquiries receive no meaningful response within 24 hours, and those prospects rent elsewhere.

On the collections side, rent collection for a 500-unit portfolio requires tracking dozens of delinquent accounts monthly, sending reminder notices at the right intervals, escalating to legal notices on schedule, and executing across multiple channels. Each delinquency requires 8-12 manual outreach touchpoints. With on-site teams stretched thin, collections fall behind, days-past-due mount, and NOI impact compounds.

For property management companies operating thousands of units, even a 1-2 percentage point improvement in lead-to-lease conversion or a one-week reduction in average collection days translates directly into millions of dollars of additional NOI. The pain is financial, quantifiable, and persistent.

---

## 2. Why This Problem Deserves a Company Now

**AI quality has crossed a threshold.** Conversational AI agents can now handle nuanced multifamily dialogues -- discussing floorplan options, explaining pet policies, negotiating move-in dates -- without the stilted feel that made earlier chatbots counterproductive. Conversion rates from AI-handled leads are now competitive with human agents on core metrics.

**PMS integration is mature.** Yardi and RealPage dominate property management software with 80%+ combined market share. Both now expose robust APIs. A leasing AI that pulls real-time unit availability and pricing from Yardi and responds with accurate information in the first exchange is materially different from a generic chatbot.

**NOI pressure is acute.** Rising insurance costs, maintenance expenses, and financing rates are compressing margins for multifamily operators. Any tool that demonstrably improves NOI without adding headcount receives serious budget attention from decision-makers who historically underinvested in technology.

**The category has been validated.** EliseAI's emergence and substantial funding has educated the buyer market that AI leasing assistants are a real category, reducing Zuma's education burden and shortening sales cycles.

---

## 3. What Customers Did Before

Before Zuma, property management companies had four options for after-hours and overflow leasing coverage:

1. **Do nothing.** Leads that came in at 9pm waited until the next morning. This remains the most common approach for smaller operators and is essentially a structured revenue leak.

2. **Third-party answering services.** Human operators answering calls at $8-15 per call, reading from scripts, taking messages. Conversion was low because the operator had no authority to quote prices or schedule tours.

3. **Basic ILS auto-replies.** Listing platforms like Apartments.com or Zillow Rentals offered templated auto-reply features -- not conversational agents capable of qualifying leads or booking tours.

4. **CRM auto-sequences.** Platforms like Knock, Funnel, or Yardi's own CRM could send templated follow-ups on a drip schedule. These improved follow-through but required human intervention for anything beyond the first touchpoint.

For collections, the prior state was either manual outreach by on-site staff or third-party collection agencies charging 15-25% of recovered rent using adversarial tactics that damaged resident relationships.

---

## 4. Product Mechanics

Zuma's core product is "Kelsey," a branded AI leasing and collections assistant operating across SMS, email, and voice channels. Key architectural elements:

**Multi-modal coverage.** Kelsey handles text messages (the dominant inbound channel for prospects under 35), email, inbound and outbound voice calls, and a VoiceAI module for fully AI-handled phone interactions.

**Human-in-the-loop hybrid.** When Kelsey encounters a scenario outside its confidence threshold -- an unusual objection, a sensitive collections situation, a prospect who demands a human -- a member of Zuma's expert team steps in seamlessly. The resident or prospect experiences a continuous conversation; the handoff is invisible. This is Zuma's most important structural choice.

**Lifecycle breadth.** Kelsey covers: lead engagement and qualification, tour scheduling and reminders, application follow-through, rent collections outreach, and move-out communication. This breadth captures larger ARPU per property than leasing-only competitors.

**PMS integration.** Live data sync with Yardi, RealPage, and other PMS platforms means Kelsey has accurate, real-time unit information. A prospect asking about available units gets a factual answer, not a deflection to the office.

**Customizable brand voice.** Operators configure Kelsey to match their community tone. Kelsey becomes a named character associated with the property, not a generic AI.

**Demonstrated outcomes from public case studies:**
- Case and Associates (30,000+ units): $19M+ in lease revenue, 5,500+ tours booked
- Raintree Partners (7,600+ units): 2.4x higher lead-to-visit rates, 44.8% better conversions
- Unified Residential: 80% to 96% rent collection at one property in 30 days, then scaled portfolio-wide
- Magnolia Capital: boosted tour conversion rates
- Gallery Residential and ZRS Management: improved leasing operations

---

## 5. Key Wedge and Differentiation

Zuma's primary wedge is the **human-backed guarantee** model. In a market where operators are risk-averse about AI (burned by early chatbots that frustrated prospects), Zuma's commitment that a human expert will backstop every AI interaction removes the adoption risk. This is not just a feature -- it is a fundamentally different product promise that allows Zuma to sell on guaranteed outcomes rather than AI capability.

The human backup also handles edge cases that would cause a fully autonomous system to fail visibly -- unusual lease situations, emotional collections conversations, complex objections.

Secondary differentiation drivers:
- **Breadth of lifecycle coverage:** leasing + collections + move-outs + voice in one platform vs. single-function competitors
- **Deep multifamily vertical expertise:** the team describes itself as built by leasing agents for leasing agents
- **White-glove onboarding:** reduces churn risk and accelerates time-to-value in a market where software onboarding failure is common

---

## 6. Customer Profile

**Primary buyer:** Multifamily property management companies operating 500+ units. The economic buyer is the VP of Operations, COO, or VP of Technology. The operational champion is typically the Regional Manager or Director of Leasing.

**Sweet spot:** Mid-market to large operators (2,000-50,000 units). Smaller operators struggle to justify the software cost; above 50,000 units, procurement complexity and internal IT requirements extend sales cycles.

**Confirmed customers (public case studies):** Case and Associates (30,000+ units), Raintree Partners (7,600+ units), Unified Residential, Gallery Residential, ZRS Management, Magnolia Capital.

**Not a fit:** Single-family rental operators, condo/HOA associations, affordable housing operators subject to HUD regulations restricting automated communications.

---

## 7. Business Model and Pricing

Zuma offers a module-based SaaS subscription:
- **Leasing AI** -- for teams focused on lead-to-lease velocity
- **Collections AI** -- for rent collection acceleration
- **Full Platform** -- both modules plus additional capabilities

**Pricing approach:** 30-day free trial, no long-term agreements, no platform lock-in. Deliberately friction-minimizing -- Zuma competes on demonstrated ROI rather than contractual lock-in. Pricing is not publicly disclosed but follows the standard proptech norm of per-unit per-month (PUPM) billing. Given case study outcomes, the value-to-cost ratio is compelling for large operators.

**Revenue characteristics:** Recurring and sticky. Property management technology decisions carry high switching costs once Kelsey persona, workflows, and PMS integrations are embedded in operations. Portfolio expansions are natural upsell vectors.

---

## 8. Competitive Landscape

| Competitor | Funding | Model | Gap vs. Zuma |
|---|---|---|---|
| EliseAI | $75M+ raised, ~$1B valuation | Fully autonomous AI | No human backup; reportedly larger install base |
| Funnel CRM | $13M raised | CRM + drip sequences | Not conversational AI; less autonomous |
| Knock CRM | Acquired by RealPage | CRM workflow | Incumbent CRM, not AI-native |
| Nurture Boss | Series A | Text nurturing | Single-function vs. Zuma breadth |
| Yardi/RealPage native AI | Public/private | Embedded in PMS | Bundling risk; historically very slow to ship AI |

EliseAI is the most critical competitor. It is better funded, has a larger reported customer base, and is further along in enterprise sales. The central question is whether Zuma's human-hybrid model is a permanent strategic advantage or a temporary feature gap. EliseAI's recent emphasis on escalation paths suggests it is moving toward hybrid approaches, which would narrow Zuma's differentiation.

---

## 9. Expansion Path

**Near-term (0-24 months):**
- Deepen renewal automation -- the lease renewal cycle (6-12 months before expiration) is an untapped workflow
- Expand VoiceAI to full inbound call handling, replacing answering services entirely
- Increase integration depth with Entrata, AppFolio, and MRI to address the 20% of the market not on Yardi/RealPage

**Medium-term (2-4 years):**
- Maintenance request routing and resident communication -- natural extension of the AI communication layer
- Revenue management AI integration -- tie Kelsey lead conversion data to pricing decisions
- International expansion -- Australia, UK, and Canada have large multifamily markets with similar structural pain

**Long-term:**
- Data flywheel -- millions of leasing conversations create a proprietary training dataset for multifamily-specific AI models
- Full resident lifecycle AI -- from prospect through renewal to move-out, entirely handled by Zuma's AI layer with human backup

---

## 10. What Is Missing from Public Data

- **ARR and revenue growth rate.** The $6.7M seed was announced November 2021. No subsequent public funding rounds. At 50 people in 2026, salary costs alone exceed $5-8M per year -- revenue must be substantial, or additional capital was raised quietly.
- **Exact pricing.** Without per-unit pricing, it is impossible to model unit economics or market share.
- **Human team unit economics.** The percentage of interactions requiring human intervention, and the trend of that percentage over time, are the most important operating metrics not in the public record.
- **Net Revenue Retention (NRR).** In proptech SaaS, operator churn and expansion dynamics are crucial signals.
- **Win/loss dynamics vs. EliseAI.** Understanding Zuma's win rate in competitive bake-offs and the primary reasons for losses.

---

## 11. Founder Interview Questions

1. What percentage of Kelsey's interactions today require human intervention, and how has that percentage trended over the past 18 months? At what percentage does the hybrid model become indistinguishable in cost from a fully human team?

2. When you lose a competitive evaluation to EliseAI, what is the primary stated reason -- price, feature set, brand recognition, or something else?

3. What is your Net Revenue Retention (NRR) among property management company customers, and has any customer with 5,000+ units churned in the last two years?

4. You have been operating since 2021 with a $6.7M seed. Have you raised additional capital since then? If not, what does that say about your current unit economics and profitability trajectory?

5. How do you price the human backup component -- is it a cost center absorbed into gross margin, or is it separately priced? What is your blended gross margin today?

6. VoiceAI is listed as a product module -- what is the current attach rate among existing customers, and where does voice AI outperform or underperform relative to text-based Kelsey?

7. Walk me through the Yardi integration quality in detail -- how real-time is unit availability data, and what are the most common failure modes when PMS data is stale or the integration breaks?

8. Case and Associates represents 30,000+ units. What is your largest single customer as a percentage of total ARR, and what would their churn do to the business?

9. How are you thinking about the threat of Yardi or Entrata building native AI assistants? Do you have data-sharing agreements or preferred integration relationships with either PMS vendor that would create a structural moat?

10. What is your current geographic distribution of customers -- how concentrated are you in specific markets, and does that create concentration risk if those markets experience vacancy spikes?
