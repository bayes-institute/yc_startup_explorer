# Cozmo AI - Investment Memo

**Batch:** YC W22 | **Stage:** Growth/Series A-equivalent | **Location:** San Francisco, CA | **Team:** 5
**YC Partner:** Tom Blomfield | **Website:** hellocozmo.ai

---

## 1. Company Overview

Cozmo AI is an AI workforce platform for the property and casualty (P&C) insurance claims lifecycle. Its autonomous agents handle the full claims workflow -- intake across voice, chat, WhatsApp, and email; crew dispatch; damage documentation; loss estimation; FNOL filing; and policy/coverage decisions -- for insurance carriers, third-party administrators (TPAs), and restoration contractors. The platform has processed 2M+ production calls, integrates natively with Encircle, Dash, Albiware, and ServiceTitan, and is priced on an outcome basis (pay when a claim resolves). Cozmo operates as a genuine operating system layered on top of existing insurance tech stacks, without requiring rip-and-replace. Tom Blomfield (YC partner, founder of Monzo) as group partner reflects the company's ambition to reshape a major financial services vertical.

---

## 2. Problem

Property and casualty claims handling is one of the most operationally intensive workflows in financial services:

- **High labor cost:** Adjusters, intake coordinators, document chasers, and estimate preparers collectively represent 60-70% of claims handling costs.
- **Slow cycle times:** Work that AI could complete in minutes currently takes human teams days to weeks -- damaging policyholder satisfaction, increasing litigation risk, and inflating loss adjustment expenses (LAE).
- **Fragmented systems:** Conversations live in phone systems, documents in email, decisions in core claims platforms (Guidewire, Majesco), and estimates in Xactimate -- requiring humans to manually bridge every system boundary.
- **Inconsistent decisions:** Manual adjudication creates variance in coverage decisions, creating both overpayment risk and litigation exposure.
- **24/7 demand mismatch:** Property losses (water, fire, storm) happen at 2am; human intake teams do not scale to handle off-hours volume without expensive overflow services.

The result is high LAE, poor customer experience, and structurally underperforming combined ratios for carriers in a softening market.

---

## 3. Solution

Cozmo deploys a coordinated AI workforce -- governed by its proprietary APE (Agent Policy Engine) architecture -- across the full claims chain:

**For carriers:**
- Every FNOL answered, logged, and dispatched automatically, 24/7.
- Policy and coverage rules enforced continuously and consistently across all claims.
- Structured loss data written back to core systems automatically.
- Regulatory audit trail on every decision and action.

**For TPAs:**
- Intake and triage from the moment of loss across all channels.
- Automated document chasing until files are complete.
- Carrier-ready estimates prepared and packaged for adjudication.
- Adjusters receive cases with full context attached; they only touch cases requiring human judgment.

**For restoration contractors:**
- 24/7 call answering -- no job goes to the competitor who picked up first.
- Crew dispatch and work authorization via text, immediately.
- Direct integration with ServiceTitan, Encircle, Albiware, and Dash.
- FNOL filed with the carrier the same night.

**APE architecture** (Agent Policy Engine): A deterministic control layer that governs all agents with company-level knowledge, industry-specific logic, and hard guardrails -- making every decision explainable, reproducible, and auditable without relying on prompt engineering.

The "no rip and replace" design -- carrier-grade SIP telephony layered over existing stacks, live in days -- eliminates the primary barrier to enterprise AI adoption in insurance.

---

## 4. Market Size

- **US P&C insurance LAE (loss adjustment expenses):** ~$85B annually -- the direct cost of claims handling. If Cozmo can automate 40-60% of LAE work, the addressable cost pool is $35-50B.
- **Global P&C claims handling market:** ~$200B+ when including international carriers, reinsurers, and TPAs.
- **Restoration contractor market:** ~$210B US annual revenue; Cozmo captures value by helping contractors win more jobs and get paid faster.
- **TPA market:** ~$30B in US fees paid to third-party administrators for managed claims handling.

This is a genuinely large market where labor cost reduction compounds with faster cycle times to generate ROI that makes enterprise sales relatively straightforward to justify.

---

## 5. Business Model

- **Outcome-based pricing:** Customers pay when a claim resolves. Claims that do not close generate no charge -- a powerful alignment of incentives that reduces sales friction and makes ROI transparent.
- **Platform fee plus outcome fee structure:** Likely a base SaaS platform fee plus a per-resolved-claim fee, creating both predictable base revenue and upside tied to customer volume.
- **Multi-sided value:** Three customer segments (carriers, TPAs, restoration contractors) create cross-referral network effects -- carriers prefer TPAs and contractors that use Cozmo because it produces clean, structured data.
- **Data compounding:** Every claim Cozmo touches improves the accuracy of future estimates, coverage decisions, and dispatch optimization -- the platform becomes more valuable with scale.

SOC 2 Type I and II certification signals enterprise contract readiness and removes a common procurement barrier.

---

## 6. Traction and Milestones

- **2M+ production calls** -- a meaningful operational milestone that proves the platform works at volume under real-world conditions.
- **SOC 2 Type I and II certified** -- significant for enterprise P&C carriers with strict vendor risk requirements.
- **Integrations live:** Encircle, Dash, Albiware, ServiceTitan, Xactimate/Symbility scope language, carrier portals.
- **110+ languages** across production calls; 80+ countries served via carrier-grade SIP -- unusual for an early-stage company and signals international ambition.
- **4 active job postings** -- growing post-traction.
- **Operational SLA metrics from security page:** 512 tickets completed (exceeding goal of 400-450), 23 leads/day created at 98.1% accuracy, avg handle time 5m41s (under 6min goal), 94% of calls answered under 28 seconds -- real operational metrics, not vanity numbers.
- **Outcome-based pricing in production** -- means customers have deployed Cozmo in production environments where they pay on resolution; this is a strong signal of confidence in performance.

Note: The YC batch listed is W22, but the company profile indicates founded 2025. This likely reflects a significant pivot; news items reference Zywa (a MENA neobank), with Cozmo AI as the current venture.

---

## 7. Competitive Landscape

| Competitor | Focus | Weakness vs. Cozmo |
|---|---|---|
| Tractable | AI damage assessment for carriers | Narrow (photos only); does not handle intake, dispatch, or workflow |
| Snapsheet | Digital claims management for carriers | Not AI-workforce native; less automation depth |
| ServiceBench / Claim Pilot | Field service coordination | Not end-to-end; no LLM-native intake layer |
| Guidewire / Majesco (incumbents) | Core claims platforms | System of record, not system of action; Cozmo sits on top |
| Internal AI teams at large carriers | Custom-built | Expensive to build, hard to maintain; Cozmo is purpose-built |

Cozmo's advantage is the end-to-end scope -- handling the entire workflow from intake call to FNOL filing to estimate -- rather than automating a single point in the process. This makes it a genuine system of work, not a point solution, and creates data continuity that point solutions cannot replicate.

---

## 8. Team Assessment

**Alok Kumar** (Co-founder and CEO) -- strong execution track record evidenced by 2M+ production calls and live integrations with major platforms.

**Nuha Hashem** (Co-founder and CTO) -- technical depth evidenced by the APE architecture, multi-modal telephony stack, and 110+ language support at a 5-person company.

**Tom Blomfield** (YC partner) -- founder of Monzo (UK challenger bank, ~$5B valuation), with deep experience in building regulated financial infrastructure at scale. His selection of Cozmo as a portfolio company carries meaningful signal weight in the insurtech/fintech space.

The prior company context (Zywa, a W22 YC neobank for MENA) suggests the founders have YC-scale startup experience and have successfully navigated a pivot from fintech to insurtech AI -- a non-trivial execution capability.

---

## 9. Risks and Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| Enterprise sales cycle length in insurance (12-18 months) | High | Outcome-based pricing lowers barrier; restoration contractor segment closes faster |
| Regulatory complexity (insurance is state-regulated in US) | High | SOC 2 certification; deterministic guardrails; audit trail by design |
| AI errors in coverage decisions creating carrier liability | High | APE deterministic guardrails; decisions traceable to rules; human escalation path |
| Dependency on telephony/SIP infrastructure partners | Medium | Carrier-grade SIP is mature infrastructure; multiple vendors available |
| Small team (5 people) running 2M+ calls | Medium | Automation-first design means operations do not scale linearly with headcount |
| Carrier consolidation reducing TPA market | Low | Cozmo serves carriers directly in addition to TPAs |
| Prior company pivot raises persistence questions | Medium | 2M+ production calls in current business is strong counter-evidence |

---

## 10. Investment Thesis

P&C insurance claims handling is an $85B+ annual labor market that AI can systematically replace -- not assist, but replace -- for the routine 70-80% of claim handling work. Cozmo has built the only end-to-end AI workforce that covers the complete claims loop (intake to dispatch to documentation to estimation to filing), integrates without rip-and-replace, prices on outcomes, and is backed by a deterministic governance architecture that satisfies enterprise risk requirements. The 2M+ production calls metric is the most important signal: this is not a demo product. The multi-sided market structure (carriers, TPAs, restoration contractors) creates a network flywheel where each segment's data improves accuracy for all others. Tom Blomfield's backing adds insurtech credibility. This is a company that has found product-market fit in a very large, structurally underserved market.

---

## 11. Recommendation

**Strong Buy.** Cozmo has moved past proof-of-concept into production-scale operations (2M+ calls, SOC 2, live integrations with major platforms). The combination of outcome-based pricing (customer pays only on success), end-to-end workflow coverage, and no-rip-and-replace deployment is the exact trifecta that enterprises require for AI adoption. The main question is the pace of enterprise expansion -- the team of 5 will need capital to build out the GTM function for carrier-level deals. Recommended action: lead or co-lead the next round; prioritize understanding the ARR trajectory and net revenue retention before finalizing valuation.

---

## Founder Due Diligence Questions

1. **Production metrics depth:** Of the 2M+ production calls, what percentage resulted in a fully resolved claim without human escalation? What is the escalation rate by claim type (water, fire, storm), and how has it trended over the past 12 months?

2. **Revenue and pricing:** Walk us through a specific customer's unit economics -- what does a carrier or TPA pay per resolved claim, and what is the gross margin after telephony, compute, and integration costs?

3. **APE architecture:** How does APE handle a situation where a policyholder's description of a loss conflicts with what the field photos show? What is the decision process, and who carries liability if the AI makes a coverage error?

4. **Carrier vs. TPA vs. restoration mix:** What percentage of your revenue comes from each of the three customer segments, and which has the shortest sales cycle and highest NRR?

5. **Pivot from Zywa:** Help us understand the transition from the MENA neobank (Zywa) to P&C insurance AI. What did you learn from Zywa that informed how you built Cozmo, and what did you deliberately not carry over?

6. **Guidewire/Majesco relationship:** Your platform sits on top of core claims systems. Have the core system vendors approached you about partnership, acquisition, or competitive replication? How do you think about that dynamic?

7. **110 languages / 80 countries:** Are you actively selling outside the United States today? If so, which markets are most developed, and how does the regulatory environment affect your expansion strategy?

8. **Enterprise procurement process:** What does your sales process look like from first call to signed contract? What is the average sales cycle length for a carrier vs. a TPA vs. a restoration contractor?

9. **Outcome-based pricing sustainability:** At scale, if your resolution rate is very high, customers pay a lot. Have you seen any customer push back on outcome-based pricing as their claim volume grows? Do you have a cap or alternative pricing tier?

10. **Team scaling:** With 5 people and 2M+ production calls, what breaks first as you 10x volume? Where do you need to add headcount before the next inflection point, and how does this round support that?
