# Investment Memo: Ressl AI (YC W26)

**Company:** Ressl AI
**Website:** https://ressl.ai
**Batch:** W26 (Winter 2026)
**Stage:** Pre-seed / Seed (YC funded; no additional public raises)
**Team Size:** 3
**Location:** Bengaluru, India
**Founders:** Arushi Gandhi (ex-Google Scholar, ex-Microsoft), Abhishek E (IIT Bombay)
**Industries:** Artificial Intelligence, B2B, Operations
**YC Partner:** Harshita Arora

---

## 1. Industry Reality and Underlying Pain

The skilled trades -- HVAC, plumbing, electrical, roofing, general contracting -- represent one of the largest and least-digitized sectors of the global economy. In the United States alone, there are approximately 650,000 unfilled skilled trade positions, and the trades workforce is aging rapidly with insufficient replacement. Small trade businesses (the dominant organizational unit in the sector, typically 1-25 employees) operate in an environment of chronic capacity constraint: every missed call is a missed job, every unbooked estimate is lost revenue, and every late invoice delays cash flow.

The administrative burden on trade business owners is disproportionate to their scale. An owner of a 10-person HVAC company spends 3-5 hours daily on tasks unrelated to their core trade expertise: answering inquiry calls, scheduling technicians, writing estimates, following up on unpaid invoices, coordinating parts ordering, and responding to customer complaints. This administrative overhead directly competes with billable service hours and represents a significant tax on business profitability.

Human solutions to this problem are expensive and impractical. A full-time office manager in the US costs $45,000-$60,000 per year -- a material expense for a business with $500,000-$2,000,000 in annual revenue. Virtual assistants require significant training time on trade-specific workflows, have high turnover, and make errors when navigating unfamiliar situations. Field service management software (ServiceTitan, Housecall Pro, Jobber) provides structure for scheduling and invoicing, but these platforms require humans to operate them -- they do not autonomously handle inbound demand or make scheduling decisions.

---

## 2. Why This Problem Deserves a Company Now

**AI agents have crossed the quality threshold for SMB deployment.** In 2023, AI conversational agents were good enough for structured, scripted interactions. In 2025-2026, multi-step autonomous agents can handle the full lifecycle of a service call -- answering the initial inquiry, understanding the customer problem, checking technician availability, quoting a price range, scheduling the appointment, sending confirmations, and following up post-service -- without human intervention.

**The trade sector's pain is uniquely suited to AI automation.** Unlike knowledge work, trade business workflows are highly repetitive and rule-bound: scheduling follows defined geographic constraints and technician certifications; estimates follow pricing matrices with predictable variables; invoicing follows job completion events. Repetitive, rule-bound workflows are the strongest fit for autonomous AI agents.

**Cost of AI deployment has collapsed.** In 2022, building and maintaining an AI agent for a small business would have required $50,000+ in custom development. In 2026, foundation model APIs, voice AI infrastructure, and orchestration frameworks have made it feasible to deploy a capable AI employee for a trade business at a price point ($200-$1,000/month) that delivers clear ROI against the alternative of administrative labor.

**YC W26 timing suggests early-mover advantage.** The AI-for-trades vertical is emerging but not yet dominated by a well-funded incumbent.

---

## 3. What Customers Did Before

Trade business owners have historically addressed the administrative burden through:

**Owner self-handling.** The most common approach -- the owner is the dispatcher, estimator, and collections agent. This caps business growth at the owner's personal capacity and burns out many operators within 5-10 years.

**Family labor.** A spouse, sibling, or adult child handles scheduling and invoicing. Common for businesses of 3-8 employees. Creates operational fragility when personal relationships change.

**Part-time office manager.** $20-$35/hour, typically 20-30 hours/week. Adds $25,000-$55,000 in annual fixed cost. Turnover is high.

**Answering services.** Third-party services answer after-hours calls and take messages. Cost: $100-$300/month. Conversion from answering service leads is notoriously poor because the operator has no authority to schedule, quote, or commit.

**Field service management software.** ServiceTitan, Housecall Pro, Jobber. These platforms structure workflows but do not autonomously handle inbound demand. They are tools that require a human operator.

---

## 4. Product Mechanics

Ressl AI's public-facing product information is minimal. Based on the YC launch title ("AI Employees for the Trades"), the company description ("platform to train, benchmark, and deploy autonomous agents that actually work in real-world business systems"), and the category context, the most coherent interpretation of the product is:

**Vertical AI employees deployed as autonomous agents** specifically trained and benchmarked for trades workflows. The "platform" framing suggests Ressl AI is building both the deployed agent product (what trade businesses buy) and the underlying infrastructure to train, evaluate, and improve those agents.

Hypothesized product components:
- **Scheduling agent:** Handles inbound calls and texts, understands the customer's service request, checks technician availability, books the appointment, and sends confirmations
- **Estimating agent:** Takes job parameters from field technician notes and produces a structured quote using the business's pricing rules
- **Collections/follow-up agent:** Monitors unpaid invoices and initiates outreach sequences via SMS and email at configurable intervals
- **Customer communication agent:** Handles appointment reminders, post-job satisfaction surveys, and review requests

The "train, benchmark, deploy" framing suggests a structured process for: (a) training agents on the specific trade business's workflows and pricing, (b) evaluating agent performance against defined success criteria before deployment, and (c) monitoring and improving agent performance in production.

The critical unknown is whether the primary go-to-market is direct to trade businesses (a vertical SaaS play) or through a platform that enables other developers to build agents for the trades (a developer platform play).

---

## 5. Key Wedge and Differentiation

**Vertical specificity.** General-purpose AI agents (built on vanilla GPT-4 with generic prompting) underperform for trades workflows because they lack domain knowledge: trade terminology, equipment models and their failure modes, local licensing requirements, parts sourcing relationships, and the judgment patterns of experienced dispatchers. An AI employee trained specifically on HVAC or plumbing workflows should materially outperform a generic agent on the same tasks.

**Training data moat (if executed).** As Ressl AI's agents handle more trade business workflows, the company accumulates proprietary training data on trades-specific conversations, scheduling patterns, pricing norms, and job outcomes. This data is difficult to replicate and creates an improving product advantage over time.

**Benchmarking infrastructure.** The emphasis on benchmarking before deployment is a meaningful differentiator in the SMB market, where the bar for "it just works" is extremely high. Trade business owners are not technologists -- they will not debug a failing AI agent or tune prompts.

---

## 6. Customer Profile

**Primary target:** Small to medium trade businesses (1-25 employees) in sectors with high call volume and repetitive scheduling requirements: HVAC, plumbing, electrical, roofing, pest control, landscaping.

**Buyer profile:** The owner-operator is the economic buyer and the primary user. These buyers are non-technical, extremely busy, highly skeptical of new software, and motivated primarily by financial impact -- time saved or revenue added.

**Secondary target:** Regional franchise operators or enterprise field service companies with larger fleets and more structured workflows, where AI agents can operate at scale across hundreds of technicians.

**Geographic concentration:** Initially US market. Bengaluru-based team building for US customers requires systematic customer discovery and US market presence.

---

## 7. Business Model and Pricing

Not publicly disclosed. Likely approaches given the customer profile:

**Per-agent subscription.** Each AI employee (scheduling agent, estimating agent, collections agent) is priced as a monthly subscription. A trade business deploying all three agents might pay $300-$1,500/month.

**Per-minute or per-action usage-based component.** For the scheduling agent handling inbound calls, pricing may include a per-minute charge for call handling, analogous to existing answering service pricing models that SMB buyers already understand.

**Setup and onboarding fee.** Given the need to configure agents to each business's workflows, pricing rules, and service area, a one-time setup fee ($500-$2,000) could be appropriate.

SMB buyers in the trades are extremely price-sensitive. The price-to-value equation must be immediately obvious: if the agent saves 2 hours of owner time per day at an implied value of $75/hour, the breakeven is $4,500/month in owner time savings -- justifying a subscription price well above $500/month while still delivering clear ROI.

---

## 8. Competitive Landscape

The AI-for-trades space is emerging but several players are positioning in adjacent areas:

| Competitor | Stage | Positioning |
|---|---|---|
| Fieldwork AI | Early | AI tools for home services businesses |
| Rilla | Series A (~$10M) | AI sales coaching for field sales and trades |
| Siro | Seed | AI coaching for field sales -- similar to Rilla |
| Jobber Copilot | Product feature | AI features within Jobber FSM platform |
| ServiceTitan AI | Product feature | AI features within ServiceTitan FSM platform |
| Voice AI infra (Bland, Retell, VAPI) | Various | Infrastructure for voice agents; not vertical-specific products |

The most significant competitive threat is from incumbent FSM platforms (ServiceTitan, Jobber, Housecall Pro) adding AI features natively. ServiceTitan has $500M+ in ARR, deep workflow integrations, and existing operator relationships. If ServiceTitan ships an AI scheduling and dispatch feature that is 70% as good as Ressl AI's specialized agent at zero incremental cost to existing customers, the addressable market for a standalone vertical AI tool narrows significantly.

---

## 9. Expansion Path

**Near-term (0-18 months):**
- Establish product-market fit in one trade vertical (most likely HVAC or plumbing)
- Build training data corpus from initial customer deployments
- Define and validate the benchmarking framework that separates Ressl AI agents from generic AI competitors

**Medium-term (1-3 years):**
- Expand trade verticals: electrical, roofing, pest control, landscaping
- Expand agent coverage: move from scheduling-only to full lifecycle (estimating, collections, post-job follow-up, review generation)
- Franchise and multi-location expansion: enterprise field service companies as higher-ACV customers

**Long-term:**
- Platform play: license the training/eval/deploy infrastructure to other developers building vertical AI agents for SMB markets outside the trades
- Data product: aggregated, anonymized benchmarks on trade business workflows, pricing norms, and scheduling patterns

---

## 10. What Is Missing from Public Data

Ressl AI has the least available public information of any company in this batch. Key gaps:

**Product clarity.** The tension between "AI Employees for the Trades" (vertical SMB product) and "platform to train, benchmark, and deploy autonomous agents" (developer infrastructure) suggests either an early pivot or a dual go-to-market that has not been resolved in public messaging.

**Customer and revenue status.** No public case studies, no disclosed customer count, no revenue figures. The company was founded in 2025 and is in YC W26 -- it may be pre-revenue, with early customer pilots underway.

**Founder background in trades.** Neither founder's bio indicates direct experience in the skilled trades industry. The go-to-market challenge of selling software to trade SMB owners -- skeptical, non-technical, peer-referral-driven -- is formidable without industry-insider credibility.

**US market access.** The team is based in Bengaluru, building for US trade businesses. Remote customer discovery for a sector where in-person relationship-building is the primary sales channel creates structural challenges.

**Differentiation from general voice AI infrastructure.** Retell AI, VAPI, and Bland AI enable voice agents for any vertical including trades. Ressl AI's claimed advantage is vertical specificity and benchmarking -- but the gap must be demonstrated in practice.

---

## 11. Founder Interview Questions

1. Your YC launch calls this "AI Employees for the Trades" but your website describes a platform to train, benchmark, and deploy autonomous agents. Which is your primary business today -- selling AI agents directly to trade businesses, or selling a platform to developers building agents for trade businesses? Has there been a pivot between these two models?

2. Do you have any paying customers today, and if so, what is the monthly recurring revenue? Have any of these customers been using the product for more than 90 days?

3. Walk me through a specific end-to-end workflow for a hypothetical 8-person HVAC company: what happens from the moment a customer calls at 7pm with a broken AC unit to the moment the technician is dispatched and the customer receives a confirmation?

4. How are you training the agents to perform specifically for trades workflows? What is your training data strategy -- are you using synthetic data, building from real customer call transcripts, or partnering with trade associations to access historical job data?

5. Neither founder's public bio indicates direct experience in skilled trades. How many US trade business owners have you spoken with directly, and what has been their primary objection to or concern about the product?

6. ServiceTitan has $500M+ in ARR and has announced AI features. What is your core differentiation argument against a prospect who is already paying ServiceTitan and asks why they need a second AI vendor?

7. What does the benchmarking process look like before deployment? Give me a specific example of a benchmark Ressl AI uses to evaluate whether a scheduling agent is ready to handle a live customer call, and what the acceptance criteria are.

8. Your go-to-market for US trade SMBs from a Bengaluru base faces obvious challenges. What is your current sales channel -- cold outreach, trade association sponsorships, partnerships with FSM platforms, or something else?

9. The trades SMB market is notoriously difficult to sell software to -- buyers are skeptical, adoption is slow, and churn is high when the product requires behavior change. What is your hypothesis for how you overcome this structural challenge at scale?

10. If the primary moat is domain-specific training data accumulated from customer deployments, you are essentially in a race to get to scale before a better-funded competitor replicates your vertical-specific training approach. What is your fundraising plan, and on what timeline do you need to reach significant ARR before a capitalized competitor overtakes you?
