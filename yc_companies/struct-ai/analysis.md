# Struct -- Investment Memo

**Batch:** F24 | **Status:** Active | **Team:** 3 | **HQ:** San Francisco, CA
**Founded:** 2025 | **Compliance:** SOC 2, HIPAA

---

## 1. Industry Reality and Underlying Pain

On-call engineering is one of the most expensive and least automated workflows in software operations. When an alert fires at 2 AM, a senior engineer must wake up, context-switch from sleep to crisis, log into multiple observability dashboards (Datadog, Sentry, CloudWatch), correlate logs with recent code changes in GitHub, check Slack for related reports, query databases, and -- if lucky -- find the root cause within an hour. The average major incident consumes 4-8 hours of engineering time across multiple responders before resolution. Engineering teams routinely cite on-call as a top driver of burnout, voluntary attrition, and difficulty retaining senior talent.

The deeper structural problem is knowledge concentration. Root cause investigation requires intimate familiarity with the specific system -- which services depend on which, what changed recently, what similar failures looked like in the past. This knowledge lives primarily in the heads of the engineers who built the system. When they leave or when incidents occur outside business hours, the tribal knowledge gap is acutely painful. Runbooks -- documented procedures for handling known failure modes -- are perpetually out of date, incomplete, and hard to discover under pressure.

---

## 2. Why This Problem Deserves a Company Now

The convergence of three developments creates the window. First, LLMs can now read and reason across heterogeneous data sources -- logs, code, metrics, traces, tickets -- in ways that were not possible before 2023, enabling genuine cross-context correlation rather than rule-based alerting. Second, the rise of agentic software patterns means engineering organizations are deploying more autonomous code faster than ever, creating more complex dependency graphs and more novel failure modes that no runbook covers. Third, the proliferation of observability tools (Datadog, New Relic, Sentry, Honeycomb, OpenTelemetry) has created more raw signal than human on-call engineers can process in real time -- the bottleneck is not data collection but synthesis. An AI agent that reads all of it simultaneously and produces a structured root cause hypothesis is now technically feasible.

---

## 3. What Customers Did Before

Before AI-assisted on-call tools, engineering teams relied on: manually navigating multiple observability dashboards simultaneously in separate browser tabs; Slack channels that quickly became noisy as multiple alerts fired and multiple engineers responded with overlapping investigations; runbooks stored in Notion, Confluence, or internal wikis that were outdated because updating them competed with feature work; and senior engineers who operated as institutional knowledge holders -- on call 24/7 by informal expectation regardless of rotation. Post-incident, teams held retrospectives and wrote postmortems, but insights rarely fed back into runbooks consistently. PagerDuty, Opsgenie, and similar tools managed alert routing and escalation effectively but did not help with investigation -- they told you who to wake up, not what was wrong.

---

## 4. Product Mechanics

Struct integrates with the full observability and operations stack through a five-minute onboarding flow. Connections include leading observability and alerting platforms (Sentry, Datadog), cloud log providers, and work coordination tools (Slack, Linear, Asana, GitHub). As alerts fire, Struct automatically investigates them -- pulling logs, correlating traces and metrics, reviewing recent code changes in the affected services, and surfacing related historical incidents. The output is a structured root cause and customer impact analysis delivered in minutes, typically in the Slack channel where the team manages on-call communication.

Struct deduplicates related alerts -- a common source of noise during incidents where a single root cause triggers cascading downstream alerts -- and packages the investigation results in a format that enables either human review or handoff to a coding agent for automated remediation. The system builds on-call intelligence over time: as it processes more investigations, it improves understanding of the specific system and generates runbooks automatically from patterns observed in resolved incidents. The PR creation feature generates pull requests for known remediation paths. The platform is SOC 2 and HIPAA compliant.

---

## 5. Key Wedge and Differentiation

The primary wedge is automatic investigation (not just alert routing) combined with system-specific learning. Most competitors in the incident management space are routers and aggregators that get better data to the right human faster. The bet of Struct is that the investigation itself -- hours of cross-referencing that currently requires expert human judgment -- can be automated for the majority of alert types. The second differentiator is the runbook generation flywheel: as Struct investigates incidents, it accumulates system-specific knowledge enabling automatic runbook generation and maintenance, solving the cold-start problem that keeps most documentation efforts perpetually incomplete.

The cross-source synthesis is the structural defense: Struct reads Sentry and Datadog and GitHub and Slack simultaneously in ways that single-vendor tools cannot do by design.

---

## 6. Customer Profile

The primary buyer is an engineering manager or VP of Engineering at a software company with an active on-call rotation -- typically 20-500 engineers, shipping frequently enough that on-call burden is a meaningful operational and retention problem. Secondary buyers include SRE and platform engineering leads who own the incident response process. The trigger event for purchase is usually a major incident that caused significant customer impact and required multiple engineers to investigate overnight, followed by a retrospective where someone asks why this keeps happening. The five-minute onboarding means the trial experience is self-serve and low-commitment.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The standard model for developer tools at this stage is per-seat SaaS -- likely priced per engineer in the on-call rotation or per alert/incident volume. A usage-based model (per investigation completed) would align incentives with value but complicates forecasting for customers. Given the enterprise compliance story (SOC 2, HIPAA) and the enterprise positioning ("Trusted by dev teams big & small"), the likely path is a base platform fee plus per-seat pricing, with enterprise contracts for larger organizations. A free trial drives self-serve adoption, consistent with a PLG-to-enterprise motion.

---

## 8. Competitive Landscape

The incident management space is crowded at the routing and aggregation layer (PagerDuty, Opsgenie, FireHydrant, Incident.io) but thin at the AI-powered investigation layer. Direct competitors include Blameless (incident management with AI features), Shoreline.io (automated remediation playbooks), and a growing cohort of AI-native entrants including Rootly AI, Resolve, and offerings from Datadog and Dynatrace who are adding AI investigation features into their existing platforms. The embedded risk is most significant: if Datadog or Sentry build good-enough AI root cause analysis natively, customers may not purchase a separate point solution. The defense is that native tools optimize for their own data source, while the value of Struct is precisely the cross-source synthesis.

---

## 9. Expansion Path

The natural expansion is from investigation to remediation. Phase 1 (current): automated investigation and root cause analysis delivered in Slack. Phase 2: automated PR generation and remediation for known failure patterns. Phase 3: proactive anomaly detection -- identifying patterns that suggest an impending incident before the alert fires. Phase 4: full incident command automation -- Struct manages the incident channel, coordinates the response, drafts the postmortem, and updates the runbook without human orchestration. Beyond incident management, the system-knowledge graph Struct builds over time has potential value as a general-purpose codebase and architecture documentation tool, opening a separate market in engineering onboarding and knowledge management.

---

## 10. What Is Missing from Public Data

Revenue, customer count, and growth rate are not public. Struct is an extremely early company (founded 2025, F24 batch) with a team of 3, and the product appears to be in early traction phase. The quality and accuracy of AI-generated root cause analyses under real production conditions -- specifically false positive rate and handling of novel failure modes -- are critical to adoption and retention but not disclosed. The YC company data shows two additional launches under the same founder accounts (Edgedive, Bramble) that appear unrelated to Struct -- these may be prior companies or experiments and should be clarified.

---

## 11. Founder Interview Questions

1. The YC company page shows launches for three different products (Edgedive, Bramble, and Struct) under the founder accounts. Can you walk me through the history -- are those prior companies, and what did you learn from them that informs Struct's product and go-to-market approach?

2. Nimesh reduced messaging support volume by over 80% at LinkedIn through reliability and observability improvements, and Deepan launched AI-powered messaging features driving tens of millions in ARR. How directly does that domain experience transfer to the Struct product, and are LinkedIn-adjacent enterprise deals part of your early pipeline?

3. What is the false positive rate in your root cause analyses today -- when Struct generates a root cause hypothesis, what percentage of the time does the on-call engineer confirm it as correct, and how has that number changed since launch?

4. Datadog recently launched AI-powered investigation features natively. How do you win against them in a customer that is already paying for Datadog, and what is your evidence that cross-source synthesis provides meaningfully better results than single-platform AI investigation?

5. You describe a five-minute onboarding. What is the typical activation metric -- how quickly does a newly onboarded team see Struct successfully investigate its first real incident, and what is the time-to-value from signup to first confirmed root cause?

6. Your PR generation feature creates pull requests that always build cleanly. What is the technical mechanism behind that guarantee, and what is the scope of fixes Struct can currently generate automatically versus what still requires human implementation?

7. What is your current ARR and growth rate, and what is the average contract value for teams that convert from free trial to paid?

8. The on-call investigation market has a natural ceiling at mid-market companies -- very large enterprises often have dedicated SRE teams with custom internal tooling, and very small teams have infrequent enough incidents that automation is not compelling. Where in the market size distribution do you see the best unit economics?

9. Struct builds system-specific intelligence over time -- how do you handle customer churn and the associated data questions (does the intelligence go with the customer, is it deleted, does it inform a cross-customer model)?

10. You are a team of three. What are the two or three hires you would make with a seed round, and how do you think about the balance between engineering depth and go-to-market capacity?
