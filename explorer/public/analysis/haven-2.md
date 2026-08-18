# Investment Memo: Haven

**YC Batch:** W23
**Stage:** Early (team of 3, founded 2022)
**Location:** New York City, NY
**Tagline:** AI workforce for property management
**Website:** usehaven.ai

---

## 1. Industry Reality and Underlying Pain

Property management is one of the most operationally intensive industries in the American economy. A property management company (PMC) is responsible for the ongoing operations of residential or commercial real estate on behalf of building owners -- collecting rent, handling lease renewals, managing vendor relationships, maintaining the property, responding to tenant issues, and ensuring regulatory compliance. The economics of property management are tight: typical management fees are 8-12% of monthly rent collected, meaning a PMC managing 200 units at $1,500 average rent earns roughly $2.4M-$3.6M in annual revenue. Every dollar spent on administrative overhead directly compresses already-thin margins.

The maintenance coordination problem is the most operationally painful part of property management. When a tenant has a maintenance issue -- a broken HVAC system, a leaking pipe, a non-functioning appliance -- they call or text the property manager. The property manager must: receive the request, triage its urgency (is this an emergency or a routine repair?), diagnose the issue enough to dispatch the right vendor, communicate with the tenant to set expectations, coordinate with the vendor on scheduling and access, verify that the work was completed, and close out the request with the tenant. For a company managing hundreds of units, this can mean dozens of inbound maintenance requests per day, each requiring multiple communications and handoffs.

The problem is exacerbated by after-hours emergencies (which require on-call staff or expensive emergency service contractors), language barriers (many maintenance staff and some tenants communicate in languages other than English), and vendor coordination across multiple trades (plumbing, electrical, HVAC, general contracting) with different response times and availability.

The result: maintenance coordination is a significant portion of property management labor cost, property managers report it as their most time-consuming task, and poor maintenance responsiveness is the primary driver of tenant dissatisfaction and turnover. High tenant turnover is costly -- vacancy, re-leasing commissions, and unit preparation can cost a landlord 1-2 months of rent per vacancy event.

---

## 2. Why This Problem Deserves a Company Now

Conversational AI (voice and text) has crossed the capability threshold required to handle maintenance intake calls effectively. Tenant calls about maintenance issues follow predictable patterns: the tenant describes a symptom, the system asks clarifying questions, the system either resolves the issue with guidance or dispatches a technician. This is a bounded conversation with a limited set of outcomes -- exactly the type of interaction that LLM-powered voice agents can now handle reliably.

Property management is also a structurally fragmented industry with limited IT sophistication. The largest property management companies are still relatively small by enterprise software standards, and many operate with legacy software (AppFolio, Buildium, Yardi) that does not natively include intelligent automation. This creates an opportunity for a vertical AI product that integrates with existing workflows rather than replacing them wholesale.

The AI agents category has matured enough -- in voice synthesis, natural language understanding, and integration capabilities -- to make an AI maintenance coordinator that tenants cannot easily distinguish from a human a realistic product in 2023-2026. Haven W23 timing placed them early in this wave, giving them time to iterate on the product and build the operational model before the category becomes crowded.

---

## 3. What Customers Did Before

Property management companies handled maintenance coordination through:

- **In-house coordinators:** Dedicated staff whose job is fielding maintenance calls, creating work orders, and following up. This is effective but expensive -- a full-time coordinator in a major city costs $45,000-$65,000 per year, and most PMCs need multiple coordinators to cover volume and hours.
- **After-hours answering services:** Third-party services that answer calls outside business hours, typically with human operators following scripts. These services are inconsistent in quality, do not actually understand the maintenance context, and often result in unnecessary emergency dispatches.
- **Tenant self-service portals:** Resident portals (in AppFolio, Buildium) where tenants submit maintenance requests online. These reduce phone volume but miss the conversational triage that identifies urgency and collects the right information upfront.
- **Voicemail and callback queues:** Many smaller PMCs simply let calls go to voicemail during off-hours, creating frustration and delay.

None of these approaches fully addresses the problem. In-house coordinators are expensive and limited by working hours; answering services are unreliable; portals miss urgent issues; voicemail is worst-in-class. Haven proposition is to replace all of these with an AI agent that is always available, consistently high-quality, and genuinely understands property maintenance contexts.

---

## 4. Product Mechanics

Haven first AI agent focuses on maintenance coordination. The described workflow is:

1. **Answer the phone** when tenants call with a maintenance issue -- this means a voice AI agent, available 24/7, that picks up on the first ring.
2. **Diagnose the issue** -- the AI asks clarifying questions to understand the nature and severity of the problem. Is the HVAC not working at all, or just not cooling as well as usual? Is there visible water damage? Is there a safety risk?
3. **Dispatch a technician** -- based on the diagnosis, the AI creates a work order, identifies the appropriate vendor, and schedules service. This requires integration with the PMC existing vendor network and scheduling systems.
4. **Follow up with tenants** -- after the work is completed, the AI contacts the tenant to confirm resolution and capture feedback.

This workflow spans the full lifecycle of a maintenance request, which is a more comprehensive scope than simply answering calls or creating work orders. The integration requirements are significant -- Haven must connect to the PMC property management software (AppFolio, Yardi, Buildium, etc.) and vendor dispatch systems.

Haven broader positioning -- "AI Workers. Built for Property Management" and "train and manage custom AI workers" -- suggests a platform play where maintenance coordination is the initial use case but additional AI workers (leasing, rent collection, lease renewals) are on the roadmap.

---

## 5. Key Wedge and Differentiation

**Wedge:** Maintenance coordination as the highest-pain, most time-consuming workflow in property management. By solving the problem that property managers hate most, Haven earns the right to expand into adjacent workflows.

**Differentiation:**

- **Full-cycle automation:** Many competitors focus on intake only (capturing the request). Haven claim to also diagnose, dispatch, and follow up covers the full workflow, which dramatically increases the value delivered per interaction.
- **Voice-first:** Property maintenance issues often require a back-and-forth conversation to diagnose correctly. Text-based portals miss this. A voice AI agent that can conduct a real diagnostic conversation is genuinely superior for the maintenance use case.
- **Vertical specialization:** A general-purpose AI phone system would need significant customization to handle maintenance intake well. Haven product is trained on property management contexts -- it knows what "the unit above me is leaking" means in terms of urgency and dispatch routing.
- **YC pedigree and partner:** Harj Taggar (YC founding partner) as group partner is a strong signal of backing and guidance for a company in the labor automation space.

The primary risk is that 3 people is an exceptionally small team for a company that has been operating since 2022 and is now 3+ years into its journey. Either the company has deliberately stayed small (capital-efficient, narrow focus), or growth has been slower than expected.

---

## 6. Customer Profile

**Primary:** Small to mid-sized property management companies managing 200-2,000 units. These companies have enough volume to generate meaningful maintenance request volume but are not large enough to have dedicated technology teams or custom software builds. They rely on off-the-shelf property management software and third-party services.

**Secondary:** Larger property management companies (2,000+ units) where the ROI of AI coordination is clearest -- high call volume, multiple coordinators, after-hours coverage costs. These require more enterprise sales motion.

**Tertiary:** Individual landlords or small investors (5-50 units) who self-manage their properties and cannot justify a full-time coordinator. Haven may be too sophisticated for this segment, but there is a market.

**Geographic concentration:** NYC location suggests initial focus on urban markets with high rental density -- NYC, Chicago, LA, SF -- where the tenant population is large and property management companies are more sophisticated.

---

## 7. Business Model and Pricing

No public pricing is available. Likely models include:

- **Per-unit-per-month SaaS:** Charge based on the number of units under management. Common in proptech SaaS. At $3-$8 per unit per month, a PMC managing 500 units pays $1,500-$4,000 per month. This is easy to sell because it is benchmarked against the cost of staff time.
- **Per-interaction pricing:** Charge per maintenance request handled by the AI. Aligns price with usage but creates uncertainty for the customer.
- **Flat monthly subscription by tier:** Tiered pricing based on unit count or feature access.

The ROI story is clear: if a PMC eliminates one full-time maintenance coordinator ($50,000/year), Haven can charge $30,000-$40,000/year and still deliver substantial savings -- plus after-hours coverage that the coordinator was not providing. The conversation should be about replacing a $50,000 person, not about software spend.

---

## 8. Competitive Landscape

**Direct competitors:**
- **Latchel** -- maintenance coordination platform for property managers. Has raised funding and built a significant operation. Offers both software and a human-powered services layer. Competes directly with Haven core use case.
- **Eli** -- AI-powered maintenance coordinator for property managers. Direct analog to Haven.
- **Zuma** -- AI leasing agent for apartments. Adjacent use case (AI agent for property management) with a different initial focus.
- **Elise AI** -- AI for multifamily leasing. Similar positioning in the broader property management AI space.

**Adjacent / platform competitors:**
- **AppFolio, Buildium, Yardi** -- property management software incumbents that are adding AI features. Risk that they build maintenance AI natively into their platforms, reducing the need for a standalone solution. AppFolio has invested in AI capabilities.

**The incumbent risk is real.** If AppFolio or Yardi ships a native maintenance coordination AI that is 80% as good as Haven, the distribution advantage of being already-installed in every customer workflow is decisive.

---

## 9. Expansion Path

**Near-term:** Scale the maintenance coordination agent to more PMC customers. Build the integration ecosystem with major property management platforms (AppFolio, Buildium, Yardi, Rent Manager) to reduce friction in customer onboarding. Prove that the AI agent achieves measurable reductions in coordinator labor cost and improvements in tenant satisfaction scores.

**Medium-term:** Launch additional AI workers for adjacent workflows -- leasing (answering prospect inquiries, scheduling tours, qualifying applicants), rent collection (payment reminders, late payment conversations), and lease renewal (proactive outreach to renewing tenants). Each additional worker deepens the relationship with the PMC customer and increases ARPU.

**Long-term:** Haven as the AI workforce operating system for property management -- a platform that manages and coordinates multiple AI agents, with human property managers directing the AI workforce rather than doing the work themselves. The platform could eventually include: AI-generated maintenance reports for owners, predictive maintenance based on request patterns, vendor performance analytics, and market-level benchmarking.

A possible exit path is acquisition by a property management software incumbent (AppFolio, Yardi) or a property management company that wants to productize its internal AI operations.

---

## 10. What Is Missing from Public Data

- **Traction metrics:** No public disclosure of number of PMC customers, units under management covered by Haven, or volume of maintenance requests handled. For a W23 company operating since 2022, this is the most critical missing data.
- **Founder information:** No founders are listed in the public data, which is unusual and raises questions about founding team composition and their relevant experience.
- **Integration depth:** The level of integration with existing property management software platforms is not described. Deep integration is essential for workflow automation -- without it, the AI cannot create work orders, access tenant records, or dispatch vendors.
- **Voice AI quality:** Maintenance calls involve accents, background noise, emotional tenants, and complex technical descriptions. No information on how Haven handles these real-world voice challenges.
- **Team of 3:** A 3-person team 3 years in, in a B2B SaaS company, suggests either very capital-efficient growth or a growth challenge. Understanding which is critical.
- **Revenue and growth rate:** Not public.

---

## 11. Founder Interview Questions

1. Who are the founders, and what is their relevant experience in property management, AI, or enterprise software? (Note: no founder information is publicly listed, which makes this question especially important.)

2. How many property management companies are currently paying customers, and how many units do they collectively manage? What is the average monthly revenue per PMC customer?

3. Walk me through a specific maintenance call that Haven AI handled from ring to resolution -- what did the tenant say, how did the AI respond, what dispatch decision was made, and how was the outcome verified?

4. Which property management software platforms is Haven integrated with today (AppFolio, Yardi, Buildium, etc.), and what does the integration cover -- read-only access to tenant records, or the ability to create work orders and trigger vendor dispatch?

5. AppFolio, Buildium, and Yardi all have significant resources and existing customer relationships. What happens to Haven if one of them ships a native AI maintenance coordination feature? How does Haven maintain its competitive position against an incumbent that is already installed in every customer workflow?

6. Latchel is a direct competitor that combines software with a human-staffed services layer for maintenance coordination. How do customers evaluate Haven against Latchel, and what has the competitive win/loss rate looked like?

7. Your team is listed as 3 people and the company was founded in 2022. What explains the current team size -- is this deliberate capital efficiency, or has growth been slower than expected? What does the team look like relative to your operational model?

8. Maintenance calls from tenants can be emotional, involve safety emergencies, and occur in multiple languages. How does your voice AI handle a situation where a tenant is upset, reports a potential carbon monoxide situation, or speaks primarily Spanish?

9. After the initial maintenance coordination use case, what is the next AI worker you plan to launch, and why that one? What is the ARPU expansion path as you add workers?

10. What would it take for Haven to reach 100 PMC customers managing a combined 50,000 units? What is the primary bottleneck to growth at that scale -- sales capacity, product maturity, integration coverage, or something else?
