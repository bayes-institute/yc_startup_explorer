# Relvy AI -- Investment Memo

**Batch:** F24 | **Stage:** Early / Seed | **Location:** San Francisco, CA
**Tagline:** AI powered debugging notebooks for incident response
**Website:** https://www.relvy.ai

---

## 1. Industry Reality and Underlying Pain

Modern software engineering teams are drowning in alerts. As distributed systems grow more complex
-- microservices, Kubernetes, multi-cloud deployments, event-driven architectures -- the volume of
production incidents has exploded while time to resolve them has improved only marginally. On-call
engineers spend an average of 30-60 minutes per incident performing repetitive triage: checking
dashboards, correlating logs against metrics, reading runbooks, forming a hypothesis about root
cause -- before they have written a single line of fix.

This work happens at 2am, frequently to engineers who did not write the system they are debugging,
under the pressure of a live production outage affecting customers. Mean Time to Resolution (MTTR)
is one of the most tracked engineering metrics at high-growth companies. The cost of poor MTTR is
substantial: downtime at enterprise companies costs $100K-$500K per hour, on-call burnout is a
leading cause of senior engineer attrition, and paging engineers outside their domain creates
cascading human errors and decision fatigue. The problem is not that engineers cannot eventually
solve incidents -- it is that the first 30-45 minutes of every investigation is a rote mechanical
process of gathering evidence that should not require human expertise.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge in late 2024 to make this tractable at scale:

**LLM reasoning maturity.** GPT-4-class and comparable models can parse log data, correlate
signals across multiple observability data sources, and reason through causal chains in distributed
systems with enough reliability to be trusted for autonomous first-pass investigation -- not just
as a search interface, but as an active reasoning agent.

**Agentic scaffolding.** The tooling to give AI models real-time access to multiple observability
APIs (Datadog, CloudWatch, PagerDuty, Grafana, Loki) and to take structured investigation steps
has matured enough to build production-grade integrations without building from scratch.

**SRE capacity crisis.** The ratio of on-call engineers to system complexity is worsening at
virtually every scaling software company. Organizations cannot hire their way out of this -- SRE
and infrastructure engineering talent is scarce and expensive, and adding headcount does not scale
with the compounding complexity of distributed systems.

The 70% automatic root cause identification claim -- if validated -- represents a step-change in
incident management capability. For a team running a 24/7 on-call rotation, reducing human
engagement to 30% of alerts is a qualitative shift in on-call burden.

---

## 3. What Customers Did Before

Before Relvy, on-call engineers followed runbooks manually -- documented steps in Confluence,
Notion, or PagerDuty runbook integrations, combined with tribal knowledge. Runbooks are chronically
out of date, assume familiarity with the system being debugged, and do not adapt to novel failure
modes. The tribal knowledge required to fill in the gaps lives in senior engineers who are the most
expensive and least available people to page at 3am.

The alternative was an all-hands triage call -- pulling in the team that built the system to debug
in real-time, burning senior engineering hours on what is often a well-understood problem class.
Teams using tools like Blameless, Rootly, or Incident.io had coordination workflow support
(incident room, stakeholder communications, timeline logging) but no AI investigation capability.
Some teams built internal runbook automation scripts for known failure modes -- but these are
brittle, require constant maintenance, and cannot generalize to novel incidents.

---

## 4. Product Mechanics

Relvy functions as an AI on-call engineer: it integrates with a customer's existing observability
and alerting stack, listens for incoming alerts, and autonomously investigates them. When an alert
fires, Relvy creates a "debugging notebook" -- an auditable, structured, step-by-step record of
its investigation: which metrics it queried, which logs it inspected, which hypotheses it formed
and discarded, and what root cause it identified.

This notebook is presented to the on-call engineer, who can either accept the finding and proceed
directly to remediation or -- critically -- correct and guide the investigation when the AI
hypothesis is wrong. The correction mechanism is important: it means the product degrades
gracefully when the AI is wrong, rather than blocking the engineer. The notebook format creates a
transparent, reviewable audit trail that builds engineer trust over time, and provides a
post-incident record without the overhead of manual documentation.

The YC launch framing -- "discovers and debugs production issues" -- implies the product operates
proactively (active monitoring for anomalies) as well as reactively (investigation triggered by a
human-set alert). This suggests ambient monitoring capability beyond pure alert response.

---

## 5. Key Wedge and Differentiation

Two differentiators create the core sales argument:

**The 70% automatic resolution rate** is the quantified hook that drives the sales conversation.
If validated on a customer's actual incident types, it means on-call engineers only need to
personally engage with roughly 30% of alerts -- the ones that are genuinely novel or require human
judgment. This is not a marginal efficiency gain; it is a structural reduction in on-call burden
that addresses the retention and burnout problem directly.

**Notebook-based explainability** addresses the key objection to AI incident response: "how do I
know it got it right?" By making every investigation step auditable and correctable, Relvy enables
engineers to trust and verify AI outputs rather than treating them as a black box verdict. This is
also a compounding quality mechanism -- every engineer correction is signal that improves future
investigations.

The positioning as a "specialized AI agent" rather than a general AI assistant is correct product
instinct: trust in autonomous incident response requires demonstrable specialization.

---

## 6. Customer Profile

**Primary customer:** Software engineering teams at growth-stage to mid-market companies
(50-2,000 engineers) with meaningful production infrastructure, active on-call rotations, and
existing observability tooling. Companies running high-traffic consumer applications, financial
services infrastructure, healthcare technology, and developer-facing SaaS platforms represent
the highest-value targets.

**Ideal customer characteristics:** Has an on-call rotation of at least 5-10 engineers, uses at
least one major observability platform (Datadog, CloudWatch, Grafana), experiences meaningful
alert volume (20+ alerts per week requiring human investigation), and has had measurable incidents
affecting customers or SLA commitments.

**Buyer:** VP of Engineering, Director of SRE, or a principal engineer with budget influence.
The champion is typically the most burned-out senior engineer on the on-call rotation -- the
person most motivated to reduce the cognitive burden of being paged.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The most likely models in this category:

**Per-seat subscription:** Pricing based on the number of engineers in the on-call rotation or
the number of engineers with access to notebooks. This model scales naturally with team size.

**Per-service or per-alert pricing:** Pricing based on the number of monitored services or the
volume of alerts processed. More usage-based, potentially harder to predict and budget.

**Platform fee plus usage:** A flat platform fee covering integration setup and a base tier, with
usage-based pricing for alert volume or investigation count above a threshold.

Given the team size of 3 and 0 open job postings, Relvy is likely in the design-partner or early
customer stage. Garry Tan as YC partner signals strategic priority within the YC portfolio.

---

## 8. Competitive Landscape

**Incident management coordination tools:** FireHydrant, Blameless, Rootly, Incident.io -- these
manage the human workflow around an incident but do not perform autonomous AI investigation. They
are potential integration partners or, if they add AI investigation features, competitors.

**Observability platform AI features:** Datadog AI (Bits AI), Dynatrace Davis AI, New Relic AI
-- these platforms are adding AI-assisted investigation features within their existing products.
Relvy's defense is that it is stack-agnostic and produces a structured notebook output, not just
a conversational chat interface within one platform.

**AI-native incident response:** Resolve AI, Torq (SOAR-adjacent, enterprise security focus),
Hiphops -- newer entrants with similar autonomous investigation positioning.

**Key competitive question:** Will Datadog, PagerDuty, or another observability incumbent build
this capability in-house with sufficient depth to displace a dedicated tool? The category is
early enough that Relvy has time to accumulate customer trust and integration depth.

---

## 9. Expansion Path

**Near-term:** Deepen integrations across more observability stacks and alert sources. Establish
the 70% claim as a documented, customer-verifiable benchmark across multiple incident types.

**Medium-term:** Expand from investigation-only to automated remediation -- not just identifying
the root cause but executing the fix (restarting a service, scaling a Kubernetes pod, rolling back
a deployment) with human approval. This moves Relvy from a decision-support tool to an active
participant in resolution, dramatically increasing the value captured per incident.

**Long-term:** The investigation notebook data becomes a proprietary training corpus -- a record
of real incidents, investigation steps, and outcomes that compounding incumbents cannot easily
replicate. Post-incident analysis automation, runbook generation from notebook patterns, and SRE
team performance analytics are natural adjacent products. The goal is to become the system of
record for production operations knowledge.

---

## 10. What Is Missing from Public Data

- Actual customer count and ARR at the F24 stage -- the company is nearly a year in from batch
  graduation; what is the revenue trajectory?
- Which specific observability and alerting stacks are currently integrated -- this defines the
  addressable market for immediate sales
- How the 70% root cause identification rate was measured: on what incident types, over what time
  period, and with what definition of "automatic" vs. "guided" resolution
- Pricing model and ACV -- design-partner pricing vs. production pricing
- Whether the product handles automated remediation or is strictly investigation and identification
- What the handoff experience looks like for the 30% of incidents where Relvy does not identify
  root cause automatically -- does the notebook still provide value, or is it noise?

---

## 11. Founder Interview Questions

1. How do you define the 70% automatic root cause identification rate -- what incident types
does it apply to, over what time period, and how do you measure "automatic" vs. "guided" resolution?

2. What observability and alerting stacks are you currently integrated with, and what does a new
customer integration look like in terms of setup time and effort?

3. What is your current ARR and customer count, and what is your typical deal size and sales cycle
from first contact to signed contract?

4. How does Relvy behave when it gets the root cause wrong -- is there risk of directing engineer
attention to the wrong place and worsening MTTR, and how do you mitigate that?

5. Are you in the investigation-only business today, or are you actively building toward automated
remediation -- actually executing fixes with or without human approval?

6. What is your moat against Datadog, PagerDuty, or Dynatrace building this investigation
capability natively inside their platforms, where they have distribution to hundreds of thousands
of existing customers?

7. How do engineers actually engage with the notebooks in practice -- do they read them in full,
or do they skip to the conclusion, and how does that affect the trust-building value of the
explainability model?

8. Walk me through how Relvy handles a multi-service cascading failure (e.g., a database
connection pool exhaustion causing cascading timeouts across six services) versus a simple
single-service CPU spike -- what does the investigation look like in each case?

9. What is your go-to-market motion -- product-led growth, direct enterprise sales, or channel
partnerships with observability vendors?

10. Garry Tan is your YC group partner -- what has he been most focused on in your working
sessions: product direction, go-to-market strategy, or fundraising positioning?
