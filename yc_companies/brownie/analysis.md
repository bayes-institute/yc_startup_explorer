# IncidentFox -- VC Analyst Investment Memo

**YC Batch:** W26 | **Location:** San Francisco, CA | **Category:** AIOps / Developer Tools / AI
**Team:** 2 founders | **Founded:** 2025 | **Website:** incidentfox.ai
**Data Confidence:** Low -- the website was largely inaccessible at crawl time. Only a single homepage sentence was captured, leaving product mechanics, pricing, customer traction, and most feature detail unknown from public sources. Founder backgrounds from the YC profile provide the most usable signal.

---

## Industry Reality and Underlying Pain

Every software company that runs production infrastructure experiences incidents -- service degradations, outages, elevated error rates -- at a frequency that scales with system complexity and traffic volume. The standard response is the PagerDuty-style on-call rotation: an alert fires, an on-call engineer is paged, the engineer investigates across logs, metrics, traces, and recent deploys to find root cause, coordinates a fix, communicates status to stakeholders, and writes a post-mortem. This loop typically takes 30-120 minutes for a competent engineer with full context, and significantly longer when the on-call engineer is junior, newly rotated onto an unfamiliar service, or woken at 3am.

The pain compounds at scale: high-traffic platforms can generate dozens of alerts per shift, post-mortems rarely lead to durable fixes, context about a system's quirks is tribal knowledge held by a small number of senior engineers, and mean time to resolution (MTTR) directly translates to lost revenue. A one-hour outage at a $1B ARR SaaS company can cost $115K+ in direct revenue impact before customer trust damage is counted. At Roblox scale (where both founders worked), infrastructure incidents affect tens of millions of concurrent users.

## Why This Problem Deserves a Company Now

The convergence of (1) agentic AI systems capable of multi-step tool use over APIs, (2) the consolidation of observability data into unified platforms (Datadog, New Relic, Grafana), and (3) LLMs that can reason across logs, code, and documentation simultaneously makes automated incident investigation tractable for the first time. Prior automation attempts -- runbooks, alert deduplication, AIOps platforms -- could aggregate and filter signals but could not actually reason about cause-and-effect relationships across distributed systems or propose a fix. Current LLM-powered agents can read a stack trace, query the relevant metric dashboard, check the most recent deploy, look at similar past incidents, and synthesize a probable root cause -- tasks that previously required a senior SRE's pattern-matching intuition.

The AI SRE category is forming in 2025-2026. Moving early establishes the customer relationships and proprietary incident data corpus that will be the long-term competitive moat.

## What Customers Did Before

Before tools like IncidentFox, the incident response workflow was: (1) PagerDuty or Opsgenie fires an alert, routing to the on-call engineer; (2) engineer manually correlates signals across Datadog, Grafana, Splunk, Sentry, and CloudWatch in multiple browser tabs; (3) engineer digs through Slack or Confluence for the last time a similar issue occurred; (4) engineer writes and executes a remediation script or rolls back a deploy; (5) post-mortem is written 48 hours later, often incompletely, and action items go stale. This process is expensive (senior engineer time), error-prone (context loss during handoffs), and psychologically costly (on-call burnout is one of the top causes of SRE attrition).

## Product Mechanics

IncidentFox describes its core loop as: analyze codebase and past incidents to understand the customer's specific stack, then automatically build the integrations needed to monitor it. When an incident occurs, the agent investigates -- correlating signals across observability tools, code changes, and incident history -- and produces a root cause analysis plus fix scripts before the human engineer wakes up. The human reviews and approves the proposed fix rather than doing the investigation themselves.

The key architectural claim is that the agent learns each customer's system specifically -- it is not a generic playbook but an in-house engineer equivalent that understands the particular quirks of a given codebase and infrastructure. This learning likely involves ingesting past incident postmortems, runbooks, architecture diagrams, deployment histories, and service dependency maps during an onboarding phase.

## Key Wedge and Differentiation

The wedge is the time-to-value proposition: automated root cause identification and remediation scripts delivered before the human is even fully awake. This is qualitatively different from an AIOps tool that reduces alert noise or prioritizes incidents. The differentiation from generic AI coding assistants is domain specificity -- IncidentFox is building a model of each customer's system that a general-purpose AI agent cannot replicate without the same onboarding investment. The claim to never drop context (from the YC launch title) points to persistent memory across incidents as a durable advantage: every incident teaches the agent more about the system, creating a flywheel where the agent gets more useful over time while a human on-call engineer resets their context every shift.

Founder backgrounds are directly relevant: both Jimmy Wei and Long Yi have operated at the exact scale this product targets. Jimmy architected a real-time communication feature serving 11.7M+ users at Roblox and built conversational AI infrastructure at Facebook AI Research. Long managed database and search infrastructure at 1.5M queries per second at Roblox. They have personal experience with the on-call pain and the infrastructure patterns that cause incidents at scale -- a meaningful advantage over founders approaching the problem academically.

## Customer Profile

Primary buyer: Head of Engineering, VP Engineering, or Director of SRE at a growth-stage to mid-market SaaS company with complex distributed systems and an on-call rotation. This buyer is motivated by reducing MTTR, reducing on-call burnout, and leveraging a small SRE team across more services. Secondary buyer: platform engineering teams at enterprise companies with legacy infrastructure and high incident frequency. Initial ICP is likely companies running on AWS/GCP/Azure with standard observability stacks (Datadog, PagerDuty, GitHub), as integration surface is well-defined.

## Business Model and Pricing

No pricing is in the public domain. The natural model for an AI SRE agent is a per-seat or per-team annual subscription, likely $30K-$150K/year for mid-market customers, with enterprise tiers priced on services monitored or incidents handled per month. The ROI argument is concrete: a senior SRE costs $200K-$350K fully loaded; if IncidentFox reduces effective MTTR by 50% and handles 30-40% of incidents autonomously, the payback period for a $50K/year subscription is immediate. An alternative model is per-incident pricing, but that creates perverse incentives and is harder to forecast.

## Competitive Landscape

The AI SRE category has multiple entrants. PagerDuty has launched AI assistants built into its existing platform, benefiting from existing workflow ownership. Datadog has added AI Ops features. Startups include: Resolve AI, Rootly AI, FireHydrant (incident management with AI features), Blameless, and several stealth companies. The incumbent risk from PagerDuty and Datadog is significant -- they own the alert routing and observability layers respectively, and adding AI investigation on top of owned data is a natural product extension. IncidentFox's defense must be depth of reasoning (the per-customer learning model) and the quality of autonomous fix generation, which bundled features from incumbents are unlikely to match in the near term.

## Expansion Path

Near-term: land with on-call investigation automation, prove MTTR reduction with measurable data, build customer references. Expand integrations across observability vendors and cloud providers. Medium-term: expand from reactive incident response to proactive anomaly detection and capacity planning -- moving from fix the fire to prevent the fire. Long-term: become the autonomous operations layer for engineering teams, covering incident response, runbook maintenance, post-mortem generation, on-call scheduling optimization, and infrastructure health scoring -- a platform play that makes the SRE function more leverage-efficient.

## What Is Missing from Public Data

- Number of paying customers and ARR
- Specific integrations supported at launch (which observability tools, ticketing systems, cloud providers)
- Technical architecture of the learning system -- how does it ingest and maintain the customer-specific model?
- Autonomous fix execution rate -- what percentage of incidents result in a deployed fix vs. just a diagnosis?
- How the agent handles novel incident types it has not seen before (failure mode for the product)
- Sales motion and pricing structure
- Whether the product requires a lengthy integration and onboarding period and what that looks like operationally
- Competitive displacement -- who are they winning against in deals?

## Founder Interview Questions

1. What is your current customer count and ARR, and what does a typical customer's first 90 days look like in terms of integration, onboarding, and time-to-value?
2. The core claim is that the agent learns each customer's system -- what is the technical mechanism for this? How long does onboarding take, and how do you handle a system that changes rapidly after onboarding?
3. PagerDuty, Datadog, and FireHydrant all have large existing customer bases and are adding AI features -- what specifically does IncidentFox do that they cannot replicate by adding a GPT-4 API call to their existing data pipelines?
4. What percentage of the incidents your agent investigates result in an autonomous fix recommendation, and what percentage of those recommendations are approved and deployed by the human engineer?
5. How do you handle high-stakes situations -- a production database outage at a healthcare or fintech company where a wrong auto-remediation could make things worse? What are the guardrails?
6. Both founders came from Roblox -- does that give you a warm intro as a design partner, and what does a Roblox-scale incident look like for your system?
7. The YC launch tagline is the AI SRE who never drops context -- how do you maintain context across incidents that span multiple shifts, multiple services, and potentially multiple weeks of degraded behavior?
8. What is the integration surface -- which tools do you connect to on day one, and what is the integration engineering burden on the customer's side?
9. On-call automation touches production systems -- what is your liability posture if an autonomous remediation causes additional downtime? Is there an approval gate before any action is taken?
10. How are you thinking about the enterprise sales motion versus a bottoms-up PLG approach? Do on-call engineers discover and advocate for this tool, or does it require a VP-level budget decision?
