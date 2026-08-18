# MosaicVoice -- VC Investment Memo

**Batch:** YC W22 | **Founded:** 2020 | **Team:** 4 | **Location:** San Francisco, CA
**Website:** mosaicvoice.ai | **Stage:** Active (post-YC)

---

## 1. Industry Reality and Underlying Pain

Contact centers are among the most compliance-dense, operationally intensive environments in the enterprise. Globally, more than 17 million agents handle regulated conversations daily in healthcare, utilities, financial services, and hospitality, where every call is simultaneously a service interaction and a potential liability event. The standard quality assurance (QA) model has not changed in decades: dedicated QA analysts manually sample 2-5% of recorded calls, score them against rubrics, and surface findings in weekly or monthly reports. The other 95%+ of calls go unreviewed. Compliance violations are discovered after the fact -- if at all -- when the damage is already done. In healthcare, a HIPAA disclosure or a missed patient consent can generate six-figure penalties. In utilities, a misquoted rate triggers regulatory action. The QA function is under-resourced by design: expensive, slow, and structurally incapable of covering the call volume it is supposed to govern.

Agent turnover compounds the problem. Contact center attrition runs 30-45% annually, meaning the workforce is in a state of constant re-training. New agents operate without sufficient contextual guidance during live calls, generating higher defect rates precisely when they are most unsupervised. The cost of a compliance violation and a poor customer experience both spike during the first 90 days of an agent tenure.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces make 2022-2026 the right window for AI-native contact center QA.

First, real-time automatic speech recognition (ASR) has crossed an accuracy threshold -- driven by Whisper-class and proprietary models -- that makes live transcription reliable enough for compliance use cases. Three years ago, transcription error rates were too high to stake a compliance decision on.

Second, cloud telephony APIs (Twilio Voice, Genesys Cloud, Amazon Connect) now expose call audio streams programmatically, eliminating the need for hardware integrations or on-premise recording infrastructure. This makes SaaS deployment tractable at any call center size.

Third, LLMs and rule-based NLP systems can now detect specific compliance triggers -- disclosure language, required phrases, forbidden language -- with precision sufficient to generate low false-positive alert rates, a prerequisite for agent trust. If the system alerts too often, agents ignore it.

The combination unlocks a product category that was previously impossible: real-time, in-call intervention rather than post-call retrospective reporting. This is a categorically different value proposition from prior-generation QA software.

---

## 3. What Customers Did Before

Before MosaicVoice, contact centers managed QA through one of three approaches.

**Manual sampling:** QA analysts listen to a subset of recorded calls, fill out scoring rubrics, and generate performance reports. Labor-intensive, covers a fraction of call volume, and is always backward-looking.

**Post-call analytics platforms:** Tools like NICE CXone, Verint, CallMiner, and Observe.AI process recordings after completion to score calls against compliance criteria. These find violations in the data but cannot prevent them in the moment.

**Agent training and scripting:** Call centers invest heavily in initial agent training and maintain scripts agents must follow. Scripts are static; they cannot adapt to caller objections or unusual conversation flows, and they cannot alert an agent who deviates mid-call.

None of these approaches prevent a violation from happening. They document it, sometimes, after the fact.

---

## 4. Product Mechanics

MosaicVoice connects to existing dialer infrastructure via API or connector, claiming integration with all major dialers. During a live call, the system transcribes audio in real time and runs the transcript against a configured rule set -- compliance disclosures required, prohibited language, sentiment thresholds, and custom triggers. When a violation or guidance condition is detected, the agent receives an on-screen alert with the corrective action. The agent remains in the conversation; the AI acts as a silent supervisor.

Post-call, the system generates automated QA scores, CRM-ready call summaries, and analytics that surface patterns across the call population. Managers access dashboards showing team compliance rates, violation frequency by type, and individual agent coaching needs. The product is described as no-code and ready in minutes, suggesting fast onboarding through configuration rather than custom development.

The offering breaks into four modules: real-time agent guidance, intelligent objection handling, automated QA compliance scoring, and AI-powered analytics. This modular structure allows land-and-expand sales within a customer account.

---

## 5. Key Wedge and Differentiation

The primary wedge is in-call intervention -- the only product category that prevents violations rather than documenting them. This repositions MosaicVoice from a QA reporting tool (cost center) to a live compliance system (risk management). The buyer and the business case change entirely.

The secondary differentiator is deployment speed. Legacy QA platforms require months-long implementation projects. MosaicVoice no-code model -- combined with dialer integrations for the major platforms -- allows procurement-to-production in days. This matters especially for SMB and mid-market call centers that cannot absorb six-month integration cycles.

A third differentiator is vertical depth. The company messaging leads with healthcare, utilities, and hospitality -- three highly regulated sectors with explicit compliance obligations. This vertical focus drives tighter product-market fit, better reference accounts, and defensible positioning against horizontal competitors.

---

## 6. Customer Profile

Current customers are concentrated in regulated verticals: healthcare BPOs, utility customer service operations, and hospitality reservation centers.

Named reference accounts include:

- **RelateCare** -- A fully remote 1,000-person healthcare BPO. The CFO (Tim OByrne) is a public reference, emphasizing consistent quality, patient experience, and faster agent onboarding across complex workflows.
- **Travel Outlook** -- A hospitality contact center. The President (John Smallwood) references maintaining quality across a growing global footprint.

The demo intake form segments by agent count from 1-10 up to 500+. The ideal customer profile likely sits at 50-1,000 agents in healthcare, financial services, utilities, or hospitality -- large enough to have a dedicated compliance function, small enough that a legacy vendor relationship has not yet calcified.

---

## 7. Business Model and Pricing

Pricing is custom and not publicly disclosed. The demo intake captures agent count as the primary sizing variable, indicating per-agent-seat pricing is the likely unit of exchange. Enterprise SaaS with an outbound sales motion is the go-to-market model. There is no indication of a self-serve or trial tier.

The company is SOC 2 Type II certified, a prerequisite for enterprise and healthcare sales. The demo-only sales model and regulated-industry focus suggest ACVs in the range of $30K-$200K for mid-market accounts, with the ceiling much higher for large BPO deployments like RelateCare.

---

## 8. Competitive Landscape

The contact center intelligence market is well-funded and contested.

- **NICE inContact / NICE CXone** -- Enterprise incumbent. Post-call QA, workforce management, omnichannel. Deep integrations, slow deployment, expensive.
- **Verint** -- Similar profile to NICE. Strong in regulated industries. Post-call focus.
- **Observe.AI** -- AI-native competitor. Post-call analysis, coaching, and agent performance. Raised $115M+. Less emphasis on real-time intervention.
- **Balto** -- Most direct real-time competitor. Real-time guidance for sales and compliance calls. Raised ~$52M. High geographic and vertical overlap.
- **Cresta** -- Real-time AI for agent coaching, focused on large enterprise. Raised $151M.
- **Convin** -- Conversation intelligence with real-time nudges. India-based, SMB-positioned.

MosaicVoice differentiation rests on: deployment speed and no-code configuration; vertical depth in healthcare/utilities/hospitality; and a product narrative centered on compliance prevention rather than sales coaching. Against Balto specifically, MosaicVoice must demonstrate clearer differentiation in product capability, customer segment, or unit economics.

---

## 9. Expansion Path

The natural expansion sequence follows the contact center stack from compliance outward.

1. **Current:** Real-time compliance QA and agent guidance within regulated call centers.
2. **Near-term:** Agent coaching, performance analytics, and knowledge management -- becoming the central intelligence layer rather than a compliance point solution.
3. **Medium-term:** Extend to omnichannel (chat, email, messaging) as the same NLP capabilities apply across text-based interactions.
4. **Longer-term:** Become the operating system for contact center workforce management -- integrating QA, scheduling, training, and performance management.

The customer data asset (millions of compliance-graded conversations, by vertical) becomes increasingly valuable as a training and benchmarking moat at scale.

---

## 10. What Is Missing from Public Data

- Annual recurring revenue (ARR) and growth rate
- Verified customer count and average contract value (ACV)
- Churn rate and net revenue retention
- Specific quantified metrics for compliance violation reduction and onboarding speed improvement (referenced qualitatively but not quantified)
- Total capital raised beyond YC and funding history
- Competitive win rates against Balto specifically
- Second founder (Chishun Kwong) background and technical depth
- Product roadmap for agentic or autonomous QA capabilities

---

## 11. Founder Interview Questions

1. Julian, you spent 7 years in investment banking covering call center software -- which company in your coverage universe did you most admire from a business model perspective, and how did that shape MosaicVoice architecture?

2. The real-time guidance market has Balto and Cresta as well-funded direct competitors. Where have you won against Balto, and what does your win rate look like in competitive deals?

3. RelateCare has 1,000 agents -- that is a material reference customer. How did you land that deal, and what does the expansion motion look like within a customer of that size?

4. Your healthcare vertical requires HIPAA compliance, SOC 2 Type II, and likely BAA agreements. Walk me through how those data handling obligations affect your infrastructure architecture and gross margin.

5. The no-code, ready in minutes claim is a strong differentiator if true. What is the actual median time-to-value for a new customer, measured from contract signature to first live agent alert?

6. Agent alert fatigue is a known failure mode in real-time guidance products -- if the system alerts too often, agents start ignoring it. How do you tune detection thresholds, and what is your current false positive rate?

7. With a team of 4, how are you prioritizing product development, sales, and customer success? Which function is most constrained by headcount today?

8. Your vertical focus is healthcare, utilities, and hospitality. What makes those three the right initial markets, and which represents the highest near-term expansion opportunity?

9. The post-call analytics market (NICE, Verint) sells to procurement and IT at large enterprises. Your real-time compliance positioning suggests a different buyer -- who owns the MosaicVoice budget in a typical customer (QA Director, VP Operations, General Counsel)?

10. If a Tier 1 contact center software provider (Genesys, Five9) called tomorrow wanting to acquire you, what would be the fair price, and what would you lose by selling versus staying independent?
