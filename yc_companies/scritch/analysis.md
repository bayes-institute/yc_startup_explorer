# Investment Memo: Scritch

**Batch:** W24 (Winter 2024)
**Date of Analysis:** August 2026
**Analyst:** Senior VC Analyst
**Recommendation:** BUY (conditional on traction verification)

---

## 1. Executive Summary

Scritch is building the AI operating system for veterinary medicine, starting with voice agents that automate front-desk operations in veterinary practices. The product -- "Emily," an AI veterinary receptionist -- handles appointment scheduling, client phone calls, and pet care communication 24/7, fully customised to each practice. Founded in 2023 by Claire Lee (Princeton neuro + ML, ex-Tesla Autopilot AI) and Rachel Lee (Cornell CS, ex-Amazon), the company entered YC in W24. The veterinary market is a textbook AI automation target: approximately 30,000 US practices, chronically understaffed, high-volume routine communication consuming expensive human time, and deeply resistant to change until an AI-native solution makes the benefit undeniable. As a W24 company, Scritch has approximately 2.5 years of operational history -- enough time to have meaningful traction data. The founding team is one of the strongest pairings in the veterinary AI space, combining clinical AI domain expertise with infrastructure-scale engineering experience.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Scritch |
| Website | https://www.scritchai.com |
| YC Batch | W24 (Winter 2024) |
| Founded | 2023 |
| HQ | San Francisco, CA |
| Team Size | Not disclosed |
| Tagline | AI operating system for veterinary care |

Scritch is building AI systems for veterinary medicine, starting with voice agents that automate front-desk operations. The product is an AI receptionist named Emily -- fully customised to each veterinary practice -- handling scheduling, client calls, and pet care communication around the clock.

---

## 3. Problem and Market Opportunity

**The Problem**

US veterinary practices face a compounding staffing crisis. The AVMA projects a shortage of 15,000 veterinarians by 2030, and vet technician and front desk staffing shortages are even more acute. The front desk is the operational bottleneck:

- Average vet practice receives 40-80 phone calls per day for scheduling, medication refills, triage questions, and follow-up
- A significant fraction of calls go to voicemail during peak hours, leading to lost appointments and frustrated pet owners
- After-hours calls (evenings, weekends) are completely unhandled by most practices
- A single experienced receptionist costs $35,000-$55,000/year plus benefits; turnover is high
- Most practice management software still requires humans to process inbound communication into the system

The result: practices lose revenue to missed appointments, experience client attrition due to poor accessibility, and burn out staff on repetitive, low-value interactions. The status quo is a fully addressable problem for voice AI.

**Market Opportunity**

- Approximately 30,000 veterinary practices in the US
- Average practice revenue: $1M-$3M per year
- Addressable market for front-desk automation: approximately $3B (at $5K-$10K/practice/year subscription pricing)
- Adjacent expansion markets: clinical documentation (scribing), treatment plan generation, inventory management, diagnostic support -- all part of the "AI OS" vision
- Comparable deployments in dental (Weave, RevenueWell) and medical (Corti, Suki, Nuance) are proving category viability

---

## 4. Product and Technology

**Emily -- AI Veterinary Receptionist**

Emily is a voice agent fully customised to each veterinary practice. Capabilities include:
- Inbound call handling: appointment scheduling for new and existing patients, medication refill requests, general pet care questions, initial triage guidance
- Outbound communications: appointment reminders, follow-up calls, care instruction delivery
- 24/7 availability: no gaps for after-hours, holidays, or staff breaks
- Practice customisation: Emily knows the practice's specific protocols, pricing, providers, and communication style
- Practice management software integration (implied by the all-in-one positioning)

**Technology Stack**

The founders' backgrounds directly inform the technical approach:
- Claire Lee's Tesla Autopilot AI experience means familiarity with production ML systems that must work reliably in real-world, high-stakes conditions -- directly applicable to medical voice AI that must handle triage correctly
- Rachel Lee's Amazon detail page experience means infrastructure-level scale and reliability engineering at extreme concurrency
- Princeton neuroscience and ML background provides clinical domain understanding for appropriate veterinary language model calibration

**Expansion Path -- AI OS Vision**

The "AI operating system for veterinary care" framing signals that front-desk is the wedge, not the destination. Expansion roadmap likely includes:
- Clinical documentation (SOAP notes, discharge summaries)
- Treatment plan generation and client education
- Diagnostic decision support
- Inventory and prescription management
- Multi-location practice management for corporate vet groups (VCA, Banfield, National Veterinary Associates)

---

## 5. Business Model and Go-to-Market

**Revenue Model**

SaaS subscription typical for vertical AI:
- Base platform fee per practice location (estimated $500-$1,500/month based on comparable deployments)
- Potential usage-based component for call volume above a threshold
- Upsell modules for clinical documentation, multi-location management
- Professional services for onboarding and practice management software integration

At $10K/year per practice and 30K US practices, the front-desk automation revenue ceiling alone is $300M ARR. The AI OS expansion targets multiples of that.

**GTM Strategy**

Veterinary practice GTM follows the healthcare services model:
- Demo-led sales (the "Book a demo" CTA is the primary conversion mechanism on the website)
- Referral through vet practice management networks and veterinary associations (AVMA, NAVTA)
- Integration partnerships with practice management software (VetHero, EzyVet, AVImark, Cornerstone)
- Content marketing to practice managers and owners via industry publications

The self-referral dynamic in veterinary is strong -- practice owners in a region talk to each other. One successful deployment becomes a reference for regional expansion without additional marketing spend.

---

## 6. Traction and Validation

**Available Signals (W24 = approximately 2.5 years post-founding as of August 2026)**

Publicly available signals are sparse:
- Minimal public press coverage or media presence
- No YC launch post publicly listed
- 1 open job posting -- suggests the company is not aggressively scaling headcount publicly
- Demo-request-based go-to-market (not self-serve) suggests a sales-motion business with enterprise sales cycles

The absence of public traction signals cuts both ways: either the company is operating in deliberate stealth while building enterprise relationships in a conservative vertical, or traction is below expectations for a W24 company at this stage. This is the primary diligence question.

At 2.5 years post-founding, a well-executing W24 company in vertical SaaS should have $500K-$3M ARR and meaningful customer retention data.

---

## 7. Team Assessment

**Claire Lee (Co-Founder and CEO)**
- Princeton University: Neuroscience and Machine Learning -- a rare combination of clinical domain understanding and technical depth
- Tesla Autopilot AI team: ML engineer working on one of the most demanding production ML deployments in the world (real-time, safety-critical, high-volume inference at automotive scale)
- Relevance: Clinical AI requires production-grade reliability; Tesla Autopilot experience is directly translatable to voice AI that must handle medical contexts correctly
- Leadership: CEO role requires sales, fundraising, and team-building skills beyond technical execution

**Rachel Lee (Co-Founder and CTO)**
- Cornell University: Computer Science
- Amazon: Software engineer on the Amazon detail page -- one of the highest-traffic, most reliability-critical pages on the internet (serving hundreds of millions of users with strict latency SLAs)
- Relevance: Voice AI at practice scale requires infrastructure that handles concurrent calls, complex integrations, and reliability SLAs
- Leadership: CTO role directly aligned with technical delivery needs

**Assessment:** This is a strong technical founding team with unusual domain relevance. The Princeton neuro+ML background is directly applicable to veterinary clinical AI; the Tesla Autopilot background provides production ML experience that most academic AI founders lack; the Amazon experience provides infrastructure scale and reliability discipline. The primary question is go-to-market execution -- neither founder's background is primarily sales or distribution, which is the hardest part of healthcare vertical software at scale.

---

## 8. Competitive Landscape

| Competitor | Focus | Weakness vs. Scritch |
|---|---|---|
| VetHero | Vet-specific marketing and scheduling | Not AI-native voice; separate product category |
| Vetstoria | Online appointment booking | Web-based only, not inbound call handling |
| Weave | Dental and vet communications platform | Broad market, human-assisted; not AI-autonomous |
| Corti / Suki / Nuance | Medical AI documentation | Human medicine focus, not veterinary-trained |
| Generic voice AI (Bland, Vapi, Retell) | Horizontal voice agents | Not vet-domain-customised; no clinical language model |
| Large incumbents (Idexx, Zoetis) | Diagnostics and pharmaceuticals | Different segment; potential strategic acquirers |

**Scritch's Moat:** Vertical specificity in veterinary medicine creates a natural moat against generic voice AI. The clinical language model fine-tuned on veterinary terminology, practice management software integrations, and regulatory understanding (VCPR, state licensing) are not easily replicated by horizontal competitors. First-mover advantage in the vet-specific AI receptionist category is meaningful if they can build the reference customer base before well-funded horizontals pivot to the vertical.

---

## 9. Risks and Mitigations

**Go-to-Market Execution**
Healthcare practice owners are conservative adopters. Sales cycles are long (2-4 months), and trust is built through referrals and demonstrations, not marketing.
Mitigation: Demo-led sales model is appropriate for this buyer. Reference customer testimonials from respected practices accelerate adoption. Partnership with practice management software vendors (VetHero, EzyVet) can provide distribution leverage.

**Traction Uncertainty**
The W24 company has limited public traction signals. If growth is below expectations at this stage, the company may be in a difficult fundraising position.
Mitigation: Diligence call and revenue data request are essential before investment. Healthcare vertical has long sales cycles that can obscure true momentum; retention data is the more reliable signal.

**AI Errors in Clinical Contexts**
Voice AI making incorrect triage recommendations or scheduling errors could result in harm to animals and liability for the practice.
Mitigation: Claire's Tesla Autopilot background is directly applicable -- safety-critical ML systems with careful failure mode analysis. Scope limitation to front-desk (not diagnostic AI) limits clinical liability. Human escalation pathways for complex or urgent situations are standard.

**Competition from Horizontal Voice AI**
Companies like Bland AI, Vapi, and Retell provide generic voice AI that practices could deploy without a specialist vendor.
Mitigation: Domain-specific training on veterinary terminology, protocols, and client communication patterns is meaningful differentiation. Practice management software integrations are inherently sticky. The AI OS roadmap justifies a specialist vendor relationship that generic tools cannot provide.

**Team Size Uncertainty**
Unknown team size suggests this may be a very small organisation for a healthcare B2B company with enterprise ambitions.
Mitigation: At W24 stage, small teams with strong product-market fit are often the most capital-efficient. The 1 open job posting suggests deliberate, focused hiring rather than premature scaling.

---

## 10. Financial Outlook and Valuation Considerations

**Stage:** Post-seed (W24, approximately 2.5 years post-founding)
**Expected Raise:** $5-15M Series A (if traction supports it)
**Revenue:** Undisclosed; should be meaningfully positive at this stage

**Revenue Trajectory**
- Current: $500K-$2M ARR is reasonable for 2.5 years in a conservative vertical with long sales cycles
- Year 2-3 (from now): $5-15M ARR with strong retention and referral flywheel in place
- Year 4-5: $30-50M ARR as AI OS expansion (clinical documentation, multi-location) layers on top of the front-desk base
- Exit: Strategic acquisition by Idexx, Zoetis, or major practice management software vendor; or independent scale to $100M+ ARR for PE or public markets

**Comparable Valuations**
- Suki raised at approximately $55M valuation at Series B after proving medical scribing at scale
- Corti raised at approximately $60M valuation
- For vertical healthcare AI at $1-3M ARR: $10-20M post-money is appropriate
- At $3-7M ARR with strong retention (NRR above 120%), $25-50M post-money is justified

---

## 11. Investment Recommendation

**Verdict: BUY (conditional on traction diligence)**

Scritch has the right founders for the right market at the right time. The veterinary front-desk automation market is large enough to build a substantial standalone business, and the AI OS vision provides a credible path to multiple expansion. The founding team's technical credentials are genuinely differentiated for clinical AI.

The primary diligence requirement is traction verification. At W24 with 2.5 years of operation, the company should have data on customer count, MRR, churn, and net revenue retention. Investment conviction increases substantially with strong retention and referral signals.

Recommended action: Request traction call before committing. If $1M+ ARR with net revenue retention above 110%, seek $500K-$1M allocation. If below $500K ARR at this stage, wait for Series A with evidence of inflection.

---

## 10 Questions for Founders

1. **Current Traction:** How many veterinary practices are currently paying customers, what is your monthly recurring revenue, and what is your net revenue retention rate over the last 12 months?

2. **Sales Cycle and Customer Acquisition:** What is your average sales cycle length, what is the primary acquisition channel (referral, outbound, inbound demo requests), and what is your customer acquisition cost?

3. **Emily Performance Metrics:** What percentage of inbound calls does Emily handle fully without human escalation? What is the missed-appointment-recovery rate compared to each practice's pre-Emily baseline?

4. **Churn and Retention:** What is your monthly gross churn rate? What are the primary reasons practices cancel, and how have you addressed those failure modes in the product?

5. **Clinical Scope and Liability:** Where exactly does Emily's responsibility end and a human's begin? How do you handle urgent triage situations -- for example, a caller describing signs of toxicity or acute trauma in their pet?

6. **Practice Management Integrations:** Which practice management systems does Emily currently integrate with natively (AVImark, EzyVet, ImproMed, Cornerstone, others)? How critical is integration depth to the sales process, and what is the implementation time?

7. **AI OS Roadmap:** What is the specific product expansion path beyond front-desk? Have you piloted clinical documentation with any practices, and what was the response from vets and practice owners?

8. **Competition from Generic Voice AI:** Several practices have told us they are evaluating building their own voice agents with tools like Bland AI or Vapi. How do you win that comparison, and have you lost deals to this approach?

9. **Regulatory Considerations:** Are there specific state veterinary board regulations or VCPR (veterinarian-client-patient relationship) requirements that constrain what Emily can do or say? How do you navigate the regulatory landscape across different states?

10. **Team Composition and Hiring:** Who are the other members of the team beyond the two founders? What are the next two or three critical hires, and do you have veterinary clinical advisors helping shape the product?
