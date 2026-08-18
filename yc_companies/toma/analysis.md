# Toma â€” VC Investment Memo

**Batch:** W24 (Winter 2024) | **Stage:** Growth / Series A | **Sector:** Conversational AI / Automotive / Vertical SaaS
**Location:** San Francisco, CA | **Team Size:** 20 | **Website:** https://www.toma.com
**Founders:** Monik Pamecha (CEO), Anthony Krivonos (Co-founder)
**Notable Investors:** Andreessen Horowitz (a16z), Y Combinator, Holman (strategic investor)
**Notable Customers:** Lithia Motors, AutoNation, Car Dealership Guy partnership

---

## 1. Industry Reality and Underlying Pain

The US automotive retail industry generates approximately $1.2 trillion in annual sales through roughly 17,000 franchised dealer groups â€” an industry defined by high transaction values, complex multi-party workflows, and an operational model built almost entirely on human labor. A typical mid-size dealer group receives thousands of inbound phone calls per month across service scheduling, parts inquiries, sales, and finance. Those calls are handled by a combination of BDC (Business Development Center) staff, service advisors, and front-desk receptionists â€” roles with high turnover, high cost, and inconsistent quality.

The pain is multidimensional. First, dealers regularly miss calls â€” particularly during high-traffic periods like recall events, end-of-month rushes, and holiday weekends â€” meaning revenue walks out the door unanswered. Second, the lead-to-appointment conversion process is chronically underperforming: studies consistently show that dealers fail to follow up effectively with web leads, phone leads, and service callbacks, and that response times of more than five minutes dramatically reduce conversion probability. Third, the back-office processes in F&I â€” Finance and Insurance â€” including GAP cancellations, warranty claims, collections, and deal structuring are paper-heavy, error-prone, and slow, creating cost and compliance risk.

The automotive dealer group has not meaningfully adopted software automation. DMS vendors like CDK and Reynolds & Reynolds have long-standing but inflexible integrations. CRM tools like VinSolutions are used inconsistently. The call center function is either handled in-house with high turnover or outsourced to BDC vendors who charge significant per-lead fees while providing mediocre quality.

---

## 2. Why This Problem Deserves a Company Now

Automotive is a laggard industry for software adoption, but three factors have converged to make this the right moment. First, voice AI quality has crossed a threshold. Prior to 2023, AI voice agents on the phone were immediately identifiable as bots â€” unnatural pauses, failure to handle interruptions, inability to navigate complex multi-turn conversations. Modern voice AI (including infrastructure Toma built in-house) now handles the full complexity of a dealership inbound call: vehicle-specific questions, appointment scheduling systems, and objections with natural responses.

Second, dealer economics are under pressure. Post-COVID inventory normalization has compressed dealer margins. The era of 2021-2022 where dealers sold every car above sticker with zero marketing investment is over. Dealers are actively looking for ways to capture more of their existing inbound demand efficiently.

Third, consolidation in the dealer group industry means that enterprise-style software sales are increasingly viable. Lithia Motors (600+ rooftops), AutoNation (300+ rooftops), and similar publicly traded dealer groups have centralized procurement, can make enterprise software decisions, and have the operational discipline to deploy a new system at scale.


---

## 3. What Customers Did Before

Dealer groups handled their communications and workflows through a combination of in-house or outsourced BDC staff handling inbound and outbound calls â€” high turnover (often 50%+ annually), high training cost, inconsistent quality, and inability to scale during peak periods. Manual lead follow-up through CRM tools like VinSolutions required humans to work leads through sequences; in practice, most dealers followed up 1-2 times before abandoning a lead, and industry data shows the average dealer contacts fewer than 30% of web leads within one hour. Service advisors answered phones while managing in-person customers, degrading both. Traditional IVR systems provided binary decision trees with high abandonment rates. F&I back office clerks manually processed paperwork, phone calls to lenders and warranty companies, and data entry into DMS systems. The status quo was expensive, inconsistent, and unable to scale â€” a perfect target for AI automation.

---

## 4. Product Mechanics

Toma positions its product as an "AI Coworker Platform" for automotive enterprises â€” not a chatbot, but a system handling the full operational workflow.

Full Inbound Automation: Every phone call, SMS, and email is handled by an AI agent that resolves questions, books appointments, or routes to the appropriate human. The agent integrates directly with the dealer's DMS, CRM, and scheduling system â€” when it books a service appointment, the booking appears in the DMS, not in a separate system requiring re-entry.

Lead Outreach and Conversion: Toma responds to inbound leads (web forms, trade-in requests) the moment they arrive and maintains follow-up across the full customer lifecycle â€” email, SMS, and phone â€” until conversion. Some customers have doubled their lead-to-appointment booking rates.

Deal Desking: AI structures deals, pre-qualifies customers, and presents options before the salesperson sits down â€” compressing the in-store time that is traditionally the most friction-filled part of the car buying experience.

Fleet and Inventory Management: Real-time tracking of vehicle availability and parts inventory with instant answer capability for customer availability questions.

F&I Back Office: GAP cancellations, collections, and follow-up paperwork handled by AI agents â€” a particularly high-value area given the regulatory complexity and volume of manual work involved.

Reporting and Analytics: Live dashboard of all interactions, leads, and deals, with data pipeline integration to the dealer's existing BI and data lake infrastructure. The deployment model emphasizes measurable baseline-setting before rollout, phased activation of one workflow at a time, and ongoing optimization based on conversation data.

---

## 5. Key Wedge and Differentiation

Toma's initial wedge was voice AI infrastructure â€” specifically, building a phone AI capable of handling the real-world complexity of dealer inbound calls. A dealer call is not a simple FAQ exchange: a caller might ask about a specific trim level, whether their extended warranty covers a transmission issue, and what the earliest service appointment is â€” in a single call. The integration layer (DMS + CRM + scheduler) is uniquely complex in automotive where legacy system fragmentation is severe.

Key differentiations: (1) Automotive-domain depth â€” generic AI voice tools (Bland.ai, Retell, etc.) require significant customization; Toma has built automotive-specific training data, DMS integrations, and workflow logic. (2) Full workflow breadth â€” by covering inbound calls, lead follow-up, deal desking, inventory management, and F&I back office, Toma is a platform replacement rather than a point tool, creating stickier contracts and higher ACV. (3) Enterprise relationships â€” backing from a16z, partnership with Car Dealership Guy (a major media figure in automotive retail), and customer logos at publicly-traded dealer group level create social proof difficult for early-stage competitors to replicate. (4) Founder-built infrastructure â€” Toma describes itself as its own biggest customer of its voice AI infrastructure, meaning the product has been stress-tested against real-world automotive call volume before being sold externally.


---

## 6. Customer Profile

Primary buyer: VP of Operations, COO, or Director of BDC at mid-to-large dealer groups (10+ rooftops). At enterprise dealer groups (100+ rooftops), the buyer may be a CTO or SVP of Technology.

Ideal initial customer: A dealer group with an active BDC currently spending $1M+ per year on BDC labor, with documented missed call and lead follow-up problems. Groups running 20-100 rooftops in geographies with labor shortages (common in the Sun Belt and Mountain West) are particularly motivated buyers.

Enterprise customer profile: Publicly-traded dealer groups (Lithia, AutoNation, Penske, Sonic, Group 1) with centralized technology procurement, compliance requirements, and the ability to run pilots at scale before full deployment.

User vs. buyer: The economic buyer is senior operations or technology leadership. The day-to-day users are BDC managers, service advisors, F&I managers, and GM-level staff who interact with the output of the AI agents.

---

## 7. Business Model and Pricing

Based on the a16z-led round reported by TechCrunch (June 2025: approximately $17M raised), Toma is in early growth stage. Pricing specifics are not publicly disclosed but the model is likely per-rooftop SaaS subscription with pricing tiers based on workflow modules activated (inbound, outbound, F&I, etc.), potentially with a usage-based component reflecting call minutes or agent interactions, and enterprise contracts at the dealer group level with volume discounts.

For context: a mid-size dealer group with 30 rooftops currently spending $30K/month on BDC labor and lead management tools is a plausible $20-50K/year ACV Toma customer if the product displaces even a fraction of that spend. The gross margin structure for the voice AI infrastructure component is important to understand â€” voice AI has meaningful infrastructure cost (Twilio, LLM API calls, STT/TTS), and the margin profile at scale matters significantly.

---

## 8. Competitive Landscape

Automotive-specific AI voice: Impel (formerly SpinCar) has added AI communication features but is primarily an inventory marketing tool. Activix, Contact At Once â€” legacy automotive communication tools, not AI-native.

Horizontal AI voice platforms: Bland.ai, Retell.ai, Vapi â€” general-purpose voice AI infrastructure. Technically cheaper and more flexible but require significant domain-specific customization for automotive. These companies could become a threat if they build automotive verticals or partners/suppliers if integrated.

Enterprise automotive software: CDK Global, Reynolds & Reynolds (DMS vendors) â€” deeply embedded but slow-moving legacy providers. A threat if they build AI-native products; an opportunity if Toma integrates deeply enough to become essential middleware. VinSolutions (Cox Automotive) is the CRM leader in automotive and could compete in AI but has historically been slow to innovate.

Toma's clearest near-term competitive risk: a well-funded horizontal AI voice platform deciding to go deep on automotive as a vertical. The moat against that scenario is Toma's DMS integration depth and automotive-specific training data.

---

## 9. Expansion Path

Phase 1 (current): Land-and-expand at dealer groups, starting with inbound call automation and lead follow-up. Prove measurable lift in conversion rates and cost reduction. Build reference customers at enterprise dealer group level. Phase 2: Expand within existing dealer group customers by activating additional modules (F&I, inventory, back office). Grow ACV per customer substantially as the platform becomes the operating layer for more workflows. Phase 3: Expand to adjacent "underserved industries" â€” the company's stated long-term mission. The operational patterns at auto dealers (high inbound volume, complex multi-step transactions, fragmented legacy software) recur in RV and powersports, heavy equipment dealers, and specialty retail. Phase 4: International expansion â€” automotive retail is a global industry. Japan, Europe, and Southeast Asia have large dealer networks with similar operational structures.

OEM relationships represent the ultimate distribution channel: building direct relationships with OEMs (Ford, GM, Toyota) could open manufacturer-mandated tool adoption across franchised dealer networks.

---

## 10. What Is Missing from Public Data

Exact ARR, MRR, or customer count is not disclosed publicly. Churn rate and net revenue retention are unknown â€” critical for understanding whether the product is sticky once deployed. DMS integration depth is unspecified â€” which DMS vendors are fully supported, and what full integration means in practice (read-only vs. read-write). Voice AI call quality metrics are unavailable from public sources â€” what percentage of calls are handled without human escalation, and what does the customer experience feedback look like? Competitive win/loss data is unknown. The gross margin structure for the voice AI infrastructure component is unknown and matters significantly for understanding the business model at scale.


---

## 11. Founder Interview Questions

1. You describe Toma as an AI coworker platform for "underserved industries" starting with automotive â€” what specifically does your roadmap for the next industry look like, and what criteria define which industry you enter next: RV/powersports, heavy equipment, or something else?

2. Automotive DMS integrations (CDK, Reynolds & Reynolds, DealerSocket, Tekion) are notoriously fragmented and politically complex â€” CDK in particular has historically blocked or priced third-party integrations aggressively. How have you navigated that, and what is the actual depth and reliability of your current DMS integrations?

3. Your press coverage mentions Holman as both a customer and an investor. Can you describe how that relationship developed and what it means for your go-to-market at other large fleet and dealer group customers?

4. The automotive BDC labor market has high turnover and relatively low wages â€” making the cost-displacement math seemingly straightforward. But dealers are also notoriously conservative buyers who rely on relationships and vendor credibility. How long is your average sales cycle, and what objections do you most frequently encounter from dealers skeptical of AI voice for customer interactions?

5. What is the actual call deflection rate across your deployed customer base â€” what percentage of inbound calls are fully resolved by the AI agent without any human handoff â€” and how does that number differ across workflow types (service scheduling vs. sales vs. parts)?

6. Voice AI at scale has real infrastructure costs â€” STT, TTS, LLM inference, telephony. What is your gross margin on the voice AI product, and how does it improve as you scale? Do you use off-the-shelf providers or have you built proprietary infrastructure for any of these layers?

7. You mentioned the automotive industry is a "sleeping giant" â€” but it also has some of the most established incumbents in enterprise software (CDK with massive market share, Reynolds & Reynolds with deep regulatory moat). What is your strategy for coexisting or competing with a DMS vendor that decides to build AI voice natively into their platform?

8. Toma's product covers a remarkably broad set of use cases â€” inbound calls, lead follow-up, deal desking, F&I back office, inventory management. How do you prioritize product development across these areas, and which module is driving the most revenue and fastest adoption today?

9. What does a failed Toma deployment look like â€” what are the common failure modes when a dealer group onboards and the product does not work as expected, and how have you built safeguards against those failure modes?

10. A16z's investment suggests you have access to a significant enterprise GTM network. How are you deploying that network specifically â€” are you getting warm introductions to auto OEMs, or is the focus primarily on dealer group procurement officers?
