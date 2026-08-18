# Avoca — VC Analyst Investment Memo

**YC Batch:** W23 (Winter 2023) | **Location:** New York City, NY | **Category:** AI Voice Agents / SMB Operations / Service Industry Tech
**Team:** 85 | **Founded:** 2022 | **Website:** avoca.ai
**Data Confidence:** High — website fully crawled with detailed product descriptions, customer quotes, and a named PE-backed customer case study (Granite Comfort); specific performance metrics provided

---

## Industry Reality and Underlying Pain

Service businesses — HVAC companies, plumbing contractors, auto repair shops, energy delivery companies — operate with a fundamental staffing mismatch that destroys revenue and customer satisfaction simultaneously. The business model of a service contractor is built around dispatching technicians to customer locations, which means the highest-leverage business activity (getting more jobs booked and dispatched) is constrained by the ability to answer the phone. A customer who calls to book a same-day HVAC repair and gets voicemail does not leave a message and wait — they call the next contractor on the list.

The scale of this miss is quantifiable. One customer quote on the Avoca website is explicit: "I can run a $100M business with 9 CSRs because Avoca handles 70% of our entire call volume — all while booking at a higher rate than ever before." This implies that before Avoca, that business required significantly more CSRs to handle the same call volume — or was missing a meaningful portion of calls entirely. Another quote is more direct: "We used live answering for the first two-thirds of the month and booked 5 calls. We used Avoca for the last third of the month and booked 43 calls." The 8.6x booking ratio in that comparison is almost unbelievably strong, suggesting either the human answering was exceptionally poor or the Avoca AI was benefiting from off-hours call capture that the human answering service was missing.

After-hours calls are the most valuable missed revenue opportunity in service businesses. Homeowners who discover their HVAC is not working at 9pm need service the next morning and will call whoever picks up. A live answering service that closes at 8pm or routes calls to a generic voicemail is permanently losing those calls. Avoca, by operating 24/7 without additional cost, captures this call volume entirely. The Granite Comfort case study makes this concrete: after deploying Avoca, nine separate after-hours answering vendors became zero — all replaced by a single AI system.

## Why This Problem Deserves a Company Now

The service business communication problem has existed for decades. What has changed is the quality of AI voice agents — specifically, the ability to have a natural, multi-turn conversation about scheduling, pricing, service specifics, and geographic availability without sounding like an IVR and frustrating the customer into hanging up. The quote from a customer ("Before Avoca our customers were waiting 4-5 minutes, and sometimes they weren't getting answered at all. Now if we don't answer it, it's going straight to Avoca") describes the previous reality as not even bad AI — it was no coverage at all.

The timing is also driven by the consolidation wave in the home services industry. Private equity firms have been rolling up HVAC, plumbing, and electrical contractors into large regional platforms (the Granite Comfort model). These platforms need technology that can scale communications across multiple brands and multiple geographies without proportionally scaling CSR headcount. AI voice is a natural fit for this use case — it is brand-agnostic, scales instantly, and maintains consistent script and booking behavior across all brands simultaneously.

The founders' backgrounds are directly relevant: both Apurva Shrivastava and Tyson Chen grew up with parents who ran service businesses — an acupuncture practice and a BCG-era awareness of small business operations, respectively. Apurva's engineering work at Apple, Sunshine, and Retool informs the technical execution. The combination of personal understanding of the customer's daily reality with strong engineering execution is unusual in this market.

## What Customers Did Before

Service businesses handled inbound call volume through a combination of in-house customer service representatives and live answering services. CSRs are expensive (fully loaded cost of $40,000 to $60,000 per year) and are available only during business hours. Live answering services (Pat Live, Moneypenny, AnswerConnect) provide 24/7 coverage at a per-minute or per-call rate, typically $1 to $3 per minute, but with inconsistent quality and no ability to book directly into the service company's dispatch software.

ServiceTitan — the dominant field service management platform for home service contractors — has a CSR training and performance management feature set, but no native AI voice capability at the time of Avoca's founding. The Avoca website prominently identifies itself as a "ServiceTitan Certified App," meaning it integrates directly with ServiceTitan to book jobs into the dispatch board automatically during an AI-handled call. This integration depth is critical: an AI that can talk to a customer but cannot actually book the appointment delivers only partial value.

The coaching and quality assurance problem is a parallel pain point that Avoca's Coach product addresses. Before AI-assisted call scoring, service businesses would manually review a sample of call recordings — perhaps 5 to 10 percent of calls — to evaluate CSR performance and identify coaching opportunities. This process was time-consuming, inconsistent, and missed 90 to 95 percent of calls. The quote: "Ever since we started using Avoca in our call center, call quality is up from 40% to 95%, booking percentage sits comfortably at 85% and we're averaging 400 calls WEEKLY" describes a transformation in quality assurance that is as significant as the booking rate improvement.

## Product Mechanics

Avoca's platform has three primary product components: Responder, Coach, and Human-in-the-Loop.

Responder is the AI voice and text agent that answers inbound calls, texts, and chat 24/7, books jobs directly into the dispatch board, and captures lead information for follow-up. The agent operates with knowledge of the specific service business's offerings, pricing, geographic coverage, and availability. The Granite Comfort case study describes deployment across nine brands — each brand presumably with its own script, geographic coverage, and service menu — which is a significant operational complexity that Avoca has successfully managed.

Coach is the call quality scoring and manager reporting product. It scores every call, surfaces missed opportunities (calls where a booking should have happened but did not, calls where upsell opportunities were missed), and gives managers real-time visibility into their CSR team's performance. This product does not replace the human CSR — it makes the human CSR better. The improvement from 40% to 95% call quality in the customer quote suggests Coach is identifying specific coaching opportunities that were previously invisible.

Human-in-the-Loop is described as a hybrid capability — AI handles the initial call, and a human steps in for escalations, complex situations, or customer preferences for human interaction. This addresses the primary objection to fully automated AI handling ("what if the customer gets upset and needs a human?") without requiring a full staffed call center.

The multi-channel capability spans voice, text, and chat — important because service business customers increasingly prefer text communication, and a business that can only handle inbound calls is missing a growing share of lead volume.

## Key Wedge and Differentiation

The key wedge is the ServiceTitan integration depth combined with the quality of the voice AI at service-business-specific conversations. Booking a service appointment requires understanding geography (are you in our service area?), scheduling (we have availability on Thursday between 8am and noon), pricing (the diagnostic fee is $89), and service description (is this a gas furnace or electric?). A generic voice AI platform can handle generic scheduling but will fail on the service-specific questions that determine whether the booking actually closes.

The Granite Comfort case study is strong evidence of commercial scale. Granite Comfort is described as a PE-backed HVAC and plumbing platform operating in six states across nine brands with revenue sufficient to have nine separate call center operations and nine after-hours vendors. Deploying Avoca across all nine brands in a single implementation is a meaningful operational achievement and a credible reference for other PE-backed home services platforms evaluating similar consolidation.

The team size of 85 people at a W23 company is significant — it confirms commercial traction substantial enough to require a large team and suggests the company is investing heavily in sales, customer success, and product development simultaneously.

## Customer Profile

The buyer is the COO or VP of Operations at a home service contractor — either an owner-operated company with $5M to $30M in revenue, or a PE-backed platform with $50M to $500M in revenue across multiple operating brands. The PE-backed segment is strategically important because individual PE portfolio companies buy as part of the platform, which means one sale covers multiple brands and substantially higher ACV.

The user is the CSR team whose work is augmented by Avoca (for booking and overflow), the dispatch manager who sees the board fill more predictably, and the operations leader who reviews Coach reports to manage team performance.

The ServiceTitan installed base — which reportedly includes 100,000+ contractors — is the natural target customer population for Avoca.

## Business Model and Pricing

Pricing is not confirmed from the crawled content. Given the per-call economics of the service business (each booked job has a defined revenue value — typically $200 to $2,000 depending on service type), Avoca likely commands a monthly platform fee plus per-call or per-booking usage pricing. For a company processing 400+ calls per week (as described in one customer quote), the platform fee could reasonably be $1,000 to $5,000 per month (inference). The Granite Comfort nine-brand deployment would command a multi-brand enterprise rate substantially higher.

## Competitive Landscape

The service business AI communication space has several emerging competitors. Hatch is an AI text messaging tool for home services. Signpost provides AI communication tools for local service businesses. Lula built AI for home services before pivoting. None of these competitors match Avoca's combination of voice AI, ServiceTitan integration, call coaching, and demonstrated enterprise-scale deployment. The ServiceTitan ecosystem is the key channel — ServiceTitan Marketplace placement gives Avoca distribution access to the entire ServiceTitan contractor base.

The primary competitive risk is from ServiceTitan itself building native AI communication capabilities. ServiceTitan has the customer relationships, the dispatch data, and the financial resources to build a competing product. If ServiceTitan launches native AI answering that is "good enough" for basic call handling, it removes Avoca's ServiceTitan integration advantage and competes for the same budget.

## Expansion Path

The most natural expansion is horizontal — from HVAC and plumbing into other home service categories (electrical, pest control, landscaping, cleaning) and then into adjacent commercial service categories (commercial HVAC, facilities management, medical office scheduling). The AI that can handle an HVAC booking call can handle a pest control booking call with industry-specific retraining.

The PE-backed multi-brand platform segment is the most attractive expansion target in the near term — higher ACV, multi-brand deployment that creates switching costs, and a reference customer (Granite Comfort) that is relevant to other PE firms in the same space. A focused enterprise sales motion targeting PE-backed home services platforms could generate significant revenue concentration in fewer customers.

## What Is Missing from Public Data

Pricing is not confirmed. ARR and growth trajectory are not public. The specific metrics from Granite Comfort (revenue impact of Avoca deployment, booking rate improvement) are described qualitatively but not quantified with hard numbers in the crawled content. The churn rate and customer count breakdown (how many enterprise multi-brand vs. single-location SMB customers) are not available.

## Founder Interview Questions

1. Granite Comfort deployed Avoca across nine brands in six states and grew one brand (Yost and Campbell) revenue by 20% year-over-year. What was the specific attribution methodology for crediting revenue growth to Avoca versus other operational changes the company made?

2. The customer quote claims 70% of call volume is handled by Avoca at a company running a $100M operation. What is the booking rate comparison between Avoca-handled calls and human CSR-handled calls for the same company?

3. ServiceTitan Certified App status is a key differentiator. What does ServiceTitan certification actually entail, and how does this affect your sales motion within the ServiceTitan ecosystem?

4. The Coach product scores every call. What is the methodology — are you using an LLM to evaluate call transcripts against defined criteria, and what is the inter-rater reliability between your AI scoring and human expert scoring of the same calls?

5. PE-backed home services platforms are a concentrated and high-ACV segment. How many PE-backed platforms have you deployed with, and what is the typical implementation timeline for a multi-brand deployment?

6. ServiceTitan has an AI roadmap and deep customer relationships. What would your response be if ServiceTitan launched native AI answering as a bundled feature, and have you had any conversations with ServiceTitan about partnership or competitive positioning?

7. What is your current ARR and month-over-month growth rate?

8. The team is 85 people at a W23 company. How is headcount distributed between engineering, sales, customer success, and operations? What is your current burn rate?

9. Geographic coverage is a key element of service business AI conversations. How does Avoca know whether a caller is in the service area of a specific brand, and how does this work in multi-brand deployments where different brands cover different zip codes?

10. What is your customer churn rate, and what are the most common reasons customers leave Avoca?
