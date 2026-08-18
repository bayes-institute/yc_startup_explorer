# Investment Memo: Cohesive

**Batch:** YC P25 | **Status:** Active | **Founded:** 2024 | **Team:** 2 | **HQ:** New York City, NY
**Investors:** Y Combinator

---

## 1. Company Overview

Cohesive is an agentic CRM purpose-built for blue-collar service businesses -- janitorial companies, pressure washing firms, landscapers, HVAC providers, and pest control operators. The platform automates the full outbound sales and marketing cycle: prospecting local businesses and property owners, executing outreach sequences, managing follow-ups, and tracking leads -- all without requiring the business owner to hire a dedicated sales or marketing person. The target customer is a small-to-mid-size local service company that is too busy servicing clients in the field to run a consistent growth program.

---

## 2. Problem and Solution

**Problem:** Blue-collar service businesses are operationally intensive. The owner-operator or small management team typically has deep domain expertise -- they know how to clean a building or service an HVAC unit -- but limited capacity or expertise for sales and marketing. Most growth comes from referrals or sporadic manual outreach. The market for their services (commercial cleaning contracts, landscaping maintenance agreements, HVAC service contracts) is highly local, highly fragmented, and highly relationship-driven. The tools available to them -- generic CRMs like HubSpot or Salesforce -- are built for tech-savvy B2B sales teams and are operationally overwhelming for a 10-person contracting company.

**Solution:** Cohesive removes the human labor from the sales and marketing function by deploying AI agents that prospect the local market, craft targeted outreach, manage multi-touch follow-up sequences, and surface interested leads into a simple inbox. The platform is designed around the reality that the business owner checks their phone, not a complex dashboard. Cohesive API design reveals a well-structured campaign management system with full conversation threading and lead interest tracking built in. White-label support (the /api/clients endpoint) suggests a channel or reseller strategy as well.

---

## 3. Market Opportunity

The addressable market is compelling. There are approximately 500,000-750,000 small commercial cleaning businesses in the US alone, plus comparable counts across landscaping, HVAC, pest control, and pressure washing. These businesses collectively spend billions on marketing and sales -- or forgo that spend entirely, capping their growth. The blue-collar services market is a multi-hundred-billion dollar industry in the US that is highly fragmented and underdigitized. Cohesive value proposition is that it replaces both the software cost and the human labor cost -- or the foregone revenue from not having either.

The adjacent opportunity in white-label distribution (selling through franchise networks, industry associations, or marketing agencies) could multiply the addressable customer count significantly.

---

## 4. Product

The product is structured around outbound sales automation with AI as the execution layer:

- **Prospecting:** AI agents identify and qualify local businesses and property owners that match the service area and ICP.
- **Outreach Sequencing:** Multi-touch email campaigns with AI-personalized messaging; the API shows rich per-message tracking (open counts, click counts, sequence numbers).
- **Inbox Management:** A unified view of all campaign conversations, filterable by interest level, with AI-generated taglines summarizing each thread.
- **Lead Qualification:** AI flags interested leads so the business owner can focus exclusively on warm conversations.
- **White Label and API:** External API access with full campaign and conversation management, enabling agency and franchise partners to operate Cohesive on behalf of their clients.

The blog content (covering topics like AI Tools for Janitorial Lead Generation, Top 7 CRMs for Landscaping Businesses, How to Generate Leads from Google Maps) functions as SEO-driven top-of-funnel for the exact buyer persona -- a strong signal that the team understands content-led GTM for SMB buyers.

---

## 5. Business Model and Pricing

Pricing is not publicly disclosed. Given the SMB buyer profile, the likely model is a monthly subscription -- probably in the $200-$600/month range for a single business -- with potential per-campaign or usage-based components. The white-label API tier implies a higher-tier or reseller/agency model with per-client pricing. For SMB SaaS targeting blue-collar businesses, churn risk is elevated (these businesses are price-sensitive and have high operational variability), but the value proposition -- effectively replacing a part-time salesperson -- is tangible enough to justify meaningful monthly spend if the product delivers consistent leads.

---

## 6. Traction and Validation

- YC P25 acceptance is the primary external validation signal; the program Spring 2025 cohort reflects a post-GPT-4 AI-native product standard.
- Public API documentation suggests at least some integration-level customers or partners are active, as full API docs are rarely published for a product with zero external usage.
- Blog content covering 2026 topics indicates active content production, suggesting the company is still operating and marketing.
- 0 job postings is consistent with a 2-person team still in early product-market fit mode, not yet scaling the team.

---

## 7. Competitive Landscape

- **Generic CRMs (HubSpot, Pipedrive, Salesforce):** Too complex for the blue-collar SMB buyer; require ongoing configuration and training.
- **Jobber / ServiceTitan / Housecall Pro:** Vertical field service management software focused on operations and scheduling, not outbound sales generation. These are the back-office platforms Cohesive would complement.
- **AI SDR tools (Apollo, Instantly, Smartlead):** Built for tech-savvy B2B sales teams; not designed for local service businesses.
- **Local marketing agencies:** Expensive, inconsistent, and not productized. A blue-collar owner spending $1,500-$3,000/month on a marketing agency is the benchmark Cohesive is competing against.

Cohesive differentiation is the combination of vertical specificity (blue-collar service businesses), geographic targeting capability (local market prospecting), and full automation from prospecting through follow-up. The white-label capability adds a channel moat if executed.

---

## 8. Team

**Kevin Zhang (Co-Founder):** Building Cohesive; active on X as @KevinCohesive. Limited public bio beyond the company mission.

**Nam Nguyen (Co-Founder, likely CTO):** Former founding engineer at Starlight (South Park Commons fintech portfolio company); former ML engineer at Microsoft. Coding pedigree in systems programming and math, ML background, and early-stage startup experience. Has seen both hyperscaler ML infrastructure (Microsoft) and early-stage product building (Starlight). Strong technical co-founder profile.

**Group Partner:** Aaron Epstein (YC) -- known for working with consumer and marketplace companies. Relevant experience in product-led growth and community.

At 2 people, the team is at the minimum viable stage. Both founders appear to have complementary skill sets (business/sales-facing vs. technical/ML), but the team will need to expand significantly to execute on both product depth and GTM simultaneously.

---

## 9. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| SMB churn -- blue-collar businesses cancel when revenue dips | High | Anchor value to concrete ROI; results-based retention |
| Payment delinquency and involuntary churn | Medium | Credit card billing, annual prepay incentives |
| CAC in fragmented SMB market | High | White-label/agency channel can reduce direct CAC dramatically |
| Very small team for multi-vertical strategy | High | Must nail one vertical first before expanding |
| Email deliverability at scale | Medium | Growing scrutiny on AI-generated outbound; must manage domain reputation |
| Limited defensibility vs. larger AI SDR tools entering vertical | Medium | Deep vertical workflow and local prospecting data moat |

---

## 10. Investment Thesis

Cohesive is targeting a real and underserved buyer -- the blue-collar service business owner who cannot afford a salesperson but operates in a market where consistent outbound would meaningfully compound revenue. The insight that this buyer needs full automation (not tools) is correct: a pressure washing company owner will not configure Apollo sequences. The product architecture suggests a technically sophisticated team building toward agency/white-label distribution, which is the right GTM lever for reaching fragmented SMBs at scale. The analogy is Toast (restaurant vertical) or Jobber (field service ops) -- vertical SaaS companies that built dominant positions by being 10x better than generic tools for one underserved industry.

The risk is execution: 2 people against a fragmented market with high churn risk is a narrow path. Success depends on finding a repeatable acquisition channel (likely via industry associations, franchise networks, or marketing agencies in the trades) and proving retention above 12 months.

---

## 11. Verdict and Recommendation

**Conviction Level: MODERATE**

Cohesive has a clear thesis, a technically credible team, and an underserved market. The product architecture is more sophisticated than typical pre-revenue YC companies, suggesting real customer development has occurred. The primary unknowns are traction (revenue, customer count, retention) and whether the team can build a scalable acquisition channel for a highly fragmented buyer base. The white-label API is a promising sign of channel thinking. Worth a follow-on conversation and diligence call focused on early customer outcomes.

**Recommend:** Request early customer references, month-over-month revenue data, and detail on which vertical (janitorial vs. HVAC vs. landscaping) is driving the most engagement.

---

## 10 Founder Questions

1. **How many paying customers do you have today, and what is your average monthly revenue per customer?** Establishes baseline commercial traction at the earliest stage.

2. **Which service vertical is working best -- janitorial, HVAC, landscaping, or another -- and why?** Verticals have different buying cycles, contract values, and outreach receptiveness; understanding which is converting defines where to double down.

3. **What does a typical customer outcome look like -- how many new leads or contracts does Cohesive generate per month for an average user?** Outcome data is the core retention driver and the sales story.

4. **What is your monthly churn rate, and what are the most common reasons customers cancel?** At this stage, churn reasons reveal product gaps more than almost anything else.

5. **How do you acquire customers today, and what is your effective customer acquisition cost?** Given the SMB buyer, acquisition strategy (content, paid, outbound, channel) is the primary GTM question.

6. **Tell me about the white-label API -- do you have any agency or franchise partners using it today?** The white-label capability is the highest-leverage distribution insight in the product.

7. **What does a successful outbound campaign look like in your platform -- open rate, reply rate, meeting booked rate?** Performance benchmarks validate that the AI is actually working against the spam-detection landscape.

8. **How do you handle email deliverability at scale, given increasing scrutiny on AI-generated outbound?** This is a technical risk that could kill the product if not managed carefully.

9. **What is your 18-month plan -- stay focused on one vertical or expand across all five?** Tests strategic discipline; the right answer at this stage is usually one vertical done right.

10. **Why are you the right founders to win this market specifically?** Understanding the founders connection to the blue-collar services industry (personal background, prior business relationships, etc.) informs conviction on founder-market fit.
