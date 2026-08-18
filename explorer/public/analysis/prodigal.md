# Prodigal -- VC Investment Memo

**Batch:** S18 | **Stage:** Growth (Series A+) | **Team Size:** 65 | **Location:** San Francisco
**Tagline:** Lending Intelligence Software -- AI agents for loan servicing and debt collections

---

## 1. Industry Reality and Underlying Pain

Debt collections and loan servicing is a $15B+ industry in the US alone, characterized by high
labor intensity, tight regulatory constraints, and thin operating margins. Collections agencies
and loan servicers employ armies of human agents who spend their days making outbound calls,
sending templated letters and SMS messages, and managing promised payment arrangements --
repetitive, scripted work with enormous compliance exposure.

The economics are brutal: collectors earn $35,000-$50,000/year, turnover rates often exceed 100%
annually, and the manual nature of every interaction creates significant compliance risk under
FDCPA, TCPA, and state-specific regulations. A collections operation that is 1% out of compliance
faces regulatory fines and class-action exposure that can eliminate an entire quarter's revenue.

The core pain is simultaneously operational (too many accounts, not enough agents) and strategic
(which accounts to prioritize, which channel to use, which message to send). Traditional
approaches rely on static dialer lists, generic email templates, and supervisor-led QA on a
fraction of calls. The result: most accounts never get worked, most worked accounts get
suboptimal treatment, and supervisors catch compliance violations only after the fact.

---

## 2. Why This Problem Deserves a Company Now

Prodigal was founded in 2018, putting them 6-7 years ahead of the current AI wave, but the
problem they identified has compounded in urgency:

**Consumer lending volumes have surged.** BNPL, subprime auto, and personal loan originations
have grown significantly post-COVID, creating larger delinquency pools for servicers to work.

**Regulatory pressure has intensified.** CFPB Regulation F (effective 2021) modernized FDCPA
for digital channels, permitting email and SMS but with strict content and opt-out requirements.
This created both permission and compliance burden for digital collections.

**Human capacity is the binding constraint.** Servicers cannot hire fast enough at current
attrition rates; automation is not optional. The collections industry has been structurally
under-automated for decades, making the AI moment transformative rather than incremental.

**Prodigal's moat: half a billion interactions.** Seven years of ingesting call recordings,
transcripts, and payment outcomes from consumer finance clients has produced a training dataset
that no new entrant can replicate quickly. The models that understand what language correlates
with a promise-to-pay are trained on real consumer finance data -- not generic customer service
corpora.

---

## 3. What Customers Did Before

Before AI-native platforms like Prodigal, loan servicers and collections agencies relied on:

- **Manual dialer lists:** Static lists prioritized by days-past-due, using basic scoring from
  credit bureaus. No dynamic re-scoring based on contact behavior.
- **Human QA on a small sample:** Supervisors manually reviewed 3-5% of calls. The remaining
  95-97% of agent interactions had no quality oversight, creating systematic compliance blind
  spots.
- **Generic CRM add-ons:** Most collections shops ran on legacy platforms like Latitude, CUBS,
  or DAKCS -- built for workflow management, not intelligence.
- **Static email/SMS templates:** Digital channels used the same message to every consumer
  regardless of financial situation, language preference, or engagement history.
- **Manual after-call work:** Agents spent significant time post-call on disposition codes,
  notes, and follow-up scheduling -- non-revenue-generating work that inflated cost per contact.

The net result: most portfolio dollars were worked with the same blunt instrument, leaving
significant recoverable revenue on the table.

---

## 4. Product Mechanics

Prodigal has evolved from its initial call analytics product to a multi-product platform:

**proScore -- Dynamic Propensity Scoring:**
Scores each consumer account using 1,000+ features, including call history, channel affinity,
payment behavior, and census/economic data. Scores update dynamically as new data arrives,
enabling continuous portfolio re-prioritization to replace static DPD-based prioritization.

**proEngage -- Omnichannel Orchestration:**
Determines the right channel (voice, SMS, email) and timing for each consumer based on
engagement history and intent-to-pay scores. Manages deliverability to ensure messages reach
inboxes, not spam folders.

**proContent -- Personalized Outreach:**
Generates personalized message content using 1,000+ consumer-specific parameters. Moves beyond
generic templates to contextually relevant outreach.

**proCollect -- Tailored Payment Plans:**
Uses consumer profiles and intent signals to offer flexible payment arrangements calibrated to
what a given consumer is likely to accept and fulfill.

**proAgent -- Natural Language AI Agent:**
Fully automated AI agent that handles consumer interactions across phone, SMS, and email without
human involvement -- the autonomous collections agent that works accounts at scale.

**Agent Co-Pilot and Speech Analytics:**
Real-time guidance for human agents, call scoring, compliance monitoring, and training.

**proPay -- Payment Portal:**
Frictionless self-serve payment interface that integrates with servicer systems and adapts
payment plan options based on proCollect intelligence.

---

## 5. Key Wedge and Differentiation

**Proprietary training data from consumer finance specifically.** Half a billion consumer finance
interactions is the core technical moat. Consumer finance language is distinct: the word
"arrangement" means something specific, payment promise language follows patterns, and compliance
risk phrases differ from any other customer service domain.

**Outcome alignment.** Every product module is explicitly tied to payment recovery -- Prodigal's
business incentives align with the servicer's business incentives. This differs from general
call analytics platforms that optimize for agent performance metrics without a direct connection
to revenue recovered.

**Platform breadth.** By 2026, Prodigal covers scoring, channel selection, content
personalization, payment terms, AI agent execution, human agent co-pilot, and payment portal --
the full collections technology stack. This makes displacement harder and switching costs higher.

---

## 6. Customer Profile

**Primary buyers:** VPs of Operations, Chief Revenue Officers, and COOs at:
- Collections agencies (third-party collectors, debt buyers)
- Consumer loan servicers (auto, personal, BNPL, medical debt)
- Healthcare revenue cycle management companies
- Specialty finance companies with in-house servicing

**Named customers (from case studies):** RevCycle, FFAM, Annuity Health, Bill Gosling
Outsourcing, Consumer Portfolio Services. 100+ businesses per public claims.

**Geographic focus:** US-centric given FDCPA regulatory framework, though global team language
suggests potential international expansion.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed, but the model almost certainly follows enterprise SaaS
patterns:

- **Platform fee:** Annual contract for access to the intelligence platform.
- **Usage-based components:** Per-interaction pricing for AI agent calls/messages.
- **Professional services:** Onboarding and strategy work with managed service elements.

Revenue signals: $12M Series A led by Menlo Ventures (2021), 65-person team, 7+ years of
operation -- ARR likely in the $10-30M range based on team size benchmarks (speculative). G2
rating of 4.9/5 suggests genuine customer satisfaction and likely low churn.

Outcome metrics from public case studies:
- FFAM: 15% increase in payments collected
- BNPL lender: 11% reduction in roll rate
- Collections dialer case: 66% improvement in collections efficiency
- Annuity Health: Increased productivity without headcount increase

---

## 8. Competitive Landscape

| Competitor | Positioning | Gap vs. Prodigal |
|---|---|---|
| Interactions LLC | Enterprise AI for CX | Horizontal; not consumer finance-specific |
| CallMiner | Speech analytics | Analytics only; not action/orchestration layer |
| Skit.ai | Collections AI agent | Newer; less proprietary training data |
| Alorica / TeleTech | BPO with AI tools | Labor-first model; AI is supplementary |
| Finvi | Collections workflow platform | Older platform; partnered with Prodigal |
| Lexop | Digital self-serve payments | Point solution; not full intelligence platform |

The Finvi partnership is strategically interesting -- Prodigal acts as an intelligence layer on
top of existing workflow platforms, reducing implementation friction and accelerating distribution.

---

## 9. Expansion Path

**Near term:**
- Deepen proAgent autonomous collections to handle complex situations (dispute resolution,
  hardship accommodations, regulatory-specific dialogues).
- Expand compliance coverage -- automatic generation of call documentation, FDCPA-compliant
  disclosures, and audit trails is a major upsell in a regulated industry.

**Medium term:**
- Expand internationally -- UK, Australia, and Canada have large consumer lending markets.
- Move upstream into loan origination and underwriting -- consumer behavioral data and intent
  modeling built for collections has significant relevance to credit risk.
- Launch a data/benchmarking product -- anonymized portfolio performance data across 100+
  servicers creates benchmarking intelligence valuable to investors, regulators, and operators.

**Long term:**
- The agentic vision -- if proAgent handles 40%+ of accounts autonomously, the servicer's labor
  cost structure changes fundamentally, making Prodigal mission-critical infrastructure.

---

## 10. What Is Missing from Public Data

- **ARR and growth rate:** No public revenue figures. The 2021 Series A was $12M; no subsequent
  funding rounds are publicly disclosed.
- **AI agent performance benchmarks:** What percentage of consumer interactions does proAgent
  handle end-to-end without human escalation?
- **Regulatory track record:** Any CFPB or FDCPA enforcement action against a Prodigal customer
  due to AI-generated content would be severely damaging. Has there been regulatory scrutiny?
- **Churn and expansion revenue:** G2 rating is 4.9/5 but actual NRR is unknown.
- **Upmarket competition:** Large servicers like Synchrony, Ally, or Capital One invest heavily
  in internal collections AI -- whether Prodigal can move upmarket is unclear.

---

## 11. Founder Interview Questions

1. You trained on half a billion consumer finance interactions -- what is the composition of
   that dataset across loan types (auto, personal, medical, BNPL), and how does model performance
   differ across those segments?

2. When proAgent handles a consumer call fully autonomously, what compliance guardrails exist to
   prevent FDCPA violations -- and have you had any regulatory incidents where AI-generated
   language created compliance exposure?

3. Your case studies show impressive payment lift (15% for FFAM, 66% dialer efficiency) -- are
   these measured against a randomized holdout control group or against prior-period baselines,
   and what is the typical ramp time before a new customer sees these results?

4. You raised a $12M Series A in 2021 -- have you raised additional capital since, and if not,
   what does the path to profitability or the next round look like?

5. The Finvi partnership is interesting -- are you primarily positioned as an intelligence layer
   that enhances existing workflow platforms, or are you seeking to replace them?

6. What percentage of consumer interactions on your platform are now handled entirely by proAgent
   with no human involvement, and what is the payment recovery rate versus human-agent-worked
   accounts?

7. As generalist AI platforms (Microsoft, Salesforce, ServiceNow) add collections-specific AI
   features to their existing servicer relationships, how do you maintain your moat beyond
   proprietary training data?

8. The collections industry has significant ethical controversy around AI-driven consumer contact
   -- how do you position on the consumer welfare dimension, and does that affect your sales
   cycles or create regulatory tailwinds/headwinds?

9. What is your net revenue retention -- are your best customers expanding their usage over
   time, and what does that expansion typically look like?

10. Given that you have been operating since 2018 -- what inflection point in 2024-2026 is
    driving renewed growth and what does the competitive landscape look like compared to when
    you first started?
