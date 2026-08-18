# Investment Memo: Corelayer
**YC Batch:** W26 | **Stage:** Pre-Seed / Seed | **Sector:** Developer Tools / AI SRE / Enterprise Software | **Location:** San Francisco, CA

---

## 1. Executive Summary

Corelayer is an AI-native production support platform that functions as an autonomous Site Reliability Engineer (SRE) for regulated industries -- primarily financial services and healthcare. The platform continuously monitors alerts, logs, infrastructure, and data systems; uses AI agents to root-cause incidents; and delivers guided fix recommendations directly into engineering workflows. Founded in 2025 by two ex-Goldman Sachs software and data infrastructure engineers, Corelayer is purpose-built for the compliance-sensitive environments that general AIOps tools cannot serve due to data residency, model control, and auditability requirements. This is a very early company (W26, founded 2025) but with a highly credentialed founding team, a well-scoped technical problem, and a strong go-to-market wedge in regulated verticals. The primary risk is the speed of commercial traction given the enterprise sales cycle and the competitive intensity of the AIOps space.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2025 |
| YC Batch | W26 (Winter 2026) |
| Team Size | 3 |
| HQ | San Francisco, CA |
| Website | corelayer.com |
| Business Model | B2B SaaS / enterprise (likely seat-based or usage-based) |
| Status | Active |

Corelayer positions itself as production on autopilot -- the AI layer that replaces the reactive, manual on-call engineering loop with proactive, agent-driven incident detection and resolution. The system ingests noisy alert streams, filters false positives, builds a rich context graph of the production environment, and surfaces only the issues that genuinely matter -- with recommended or automated remediation steps.

---

## 3. Problem and Market Opportunity

**The Problem:** Production engineering at regulated financial and healthcare institutions is extraordinarily expensive and error-prone:
- Engineers spend 30-50% of their time on reactive on-call work, alert triage, and incident postmortems
- Alert fatigue leads to critical issues being missed amid thousands of noisy signals
- Regulated environments (fintech, banking, healthcare) have strict data handling, PII masking, and auditability requirements that prevent adoption of public-cloud AI tools
- Hiring experienced SRE talent is costly ($200K+ fully loaded) and supply-constrained
- Production incidents at financial institutions can mean regulatory reporting obligations, direct financial loss, and reputational damage

**The Market:**
- The global AIOps market is projected to reach $40B+ by 2030
- The regulated enterprise segment (financial services, healthcare, utilities) represents a premium-priced subset systematically underserved by general AIOps vendors
- Goldman Sachs, JPMorgan, and similar institutions spend billions annually on technology operations infrastructure
- Growth-stage fintechs are scaling fast and cannot yet afford full SRE teams but face the same production complexity

**Why Now:** The convergence of capable LLM agents and production observability tooling (OpenTelemetry, Prometheus, Datadog) creates the technical foundation for AI that can genuinely reason over production systems. The BYOC (bring your own cloud) and on-prem deployment model is now feasible for small teams to build, removing the historic barrier to serving regulated environments.

---

## 4. Product and Technology

**Core Capabilities:**
- **Proactive Monitoring:** Ingests alerts, exceptions, and anomalies across the full stack; sub-agents filter noise and false positives before escalation
- **Context Graph:** Corelayer builds and maintains a rich causal understanding of the production environment -- mapping failure patterns, system dependencies, and learned organizational knowledge
- **Intelligent Escalation:** Applies the customer's own definition of business-critical to group related issues, summarize impact and blast radius, and surface only what genuinely matters
- **Multi-Channel Integration:** Works via CLI, MCP (Model Context Protocol), Browser UI, Slack, and Teams -- meeting engineers in their existing workflow

**Regulated Industry Design:**
- **Deploy Anywhere:** BYOC (Bring Your Own Cloud) or on-premises deployment; data never leaves the customer environment
- **Data and Model Control:** Zero data retention by default; BYOK (Bring Your Own Key); custom gateway support for model inference
- **Enterprise Security:** SSO, RBAC, SCIM provisioning, audit logs, dedicated support

**Preflight Feature:** Corelayer preflight gives coding agents (e.g., Claude Code, Cursor) rich production context -- learned system patterns and known failure modes -- before code is deployed, enabling pre-production issue detection. This is a forward-looking integration with the agentic coding paradigm that significantly expands the product surface area.

**Technical Moat:** The context graph -- an accumulated map of production system behavior, failure patterns, and organizational runbooks -- becomes more valuable over time and is genuinely difficult to replicate once built for a specific environment. This is the company's primary flywheel.

---

## 5. Business Model

- **Target Customer:** SRE teams, production engineering leads, and on-call engineers at regulated growth-stage fintechs and Fortune 500 financial institutions
- **Sales Motion:** Initially bottoms-up via developer adoption (CLI/MCP), then enterprise contract expansion
- **Pricing:** Not publicly disclosed; likely seat-based for small teams, platform-fee plus usage for enterprise
- **Expansion:** Land with incident monitoring, expand to full SRE automation, then expand with preflight/coding agent integrations
- **Competitive Moat:** Regulated-environment compliance posture (BYOC, zero data retention, audit logs) creates a category distinction from general AIOps tools

---

## 6. Traction and Metrics

As a W26 company founded in 2025, Corelayer is at the earliest stage of commercial development. Key observable signals:

- **YC Launch:** Corelayer: AI on-call engineer for regulated industries -- the YC launch framing is precise and well-targeted
- **YC Partner:** Diana Hu -- indicative of YC's confidence in the team
- **Trust Signal:** Website states Trusted by engineering teams from the growth stage to the enterprise -- implies some early customer deployments
- **Demo-Driven:** Website calls to action are Request a Demo -- pre-revenue or very early revenue stage typical for enterprise infrastructure products

No ARR, customer count, or usage metrics are publicly available. This is expected for a company that is months old.

---

## 7. Team

| Name | Role | Background |
|---|---|---|
| Mitch Radhuber | Co-Founder and CEO | Software and data infrastructure at Goldman Sachs; CS, University of Michigan; astrophysics research, Princeton |
| Shipra Jha | Co-Founder and CTO | Software and data infrastructure at Goldman Sachs; cloud infrastructure at Oracle; CS, Carnegie Mellon University |

**Why This Team:** This is a remarkably well-matched founding team for this specific product:

- Both founders spent years building and maintaining production data infrastructure at Goldman Sachs -- one of the world's most complex and compliance-sensitive engineering environments. They have lived the problem Corelayer is solving from the inside.
- Shipra's Oracle cloud infrastructure background adds enterprise cloud deployment expertise critical to BYOC architecture.
- The combination of Princeton/Michigan/CMU academic credentials with Goldman Sachs practical experience is unusually strong for a 3-person early-stage company.
- The founders are solving a problem they know intimately, in an environment they have directly experienced -- this is the highest-conviction founding scenario.

**Concern:** No disclosed third founder/team member beyond CEO and CTO. At 3 people total, the company is likely CEO + CTO + one early engineer. The team will need to scale quickly to pursue enterprise sales alongside product development.

---

## 8. Competitive Landscape

| Competitor | Positioning vs. Corelayer |
|---|---|
| PagerDuty | Incident management incumbent; not AI-native; no regulated-env BYOC |
| Datadog | Observability platform; building AI features but cloud-native only |
| New Relic | Observability; cloud-native; no BYOC |
| Grafana + OpenTelemetry | Open-source observability; no AI agent layer |
| Incident.io | Incident management; not AI-native for root cause |
| FireHydrant | Incident management; no AI agents |
| Shoreline.io | Automated remediation; no regulated-env posture |

**Key Insight:** No established AIOps/SRE automation vendor offers the combination of (a) true AI agent-driven root cause analysis, (b) BYOC/on-prem deployment, and (c) zero data retention with full audit trails. This is Corelayer's differentiated position and the one segment of the market the incumbents cannot easily serve without major architectural changes.

---

## 9. Risk Factors

1. **Enterprise Sales Cycle:** Financial institutions have 6-18 month procurement cycles; a 3-person team may struggle to navigate multiple concurrent enterprise sales processes.
2. **Competitive Response:** Datadog and PagerDuty have large distribution advantages; if they build regulated-env BYOC offerings, the differentiation narrows.
3. **AI Agent Reliability:** In regulated environments, an AI that takes automated remediation actions on production systems must have near-zero false positive rates; a single bad action could be catastrophic.
4. **Team Scale:** Three people building a complex AI agent platform for enterprise regulated environments will hit execution limits quickly.
5. **Early Stage Risk:** No proven revenue; the product is well-conceived but commercial validation is entirely ahead.
6. **Integration Complexity:** Production environments at large financial institutions are heterogeneous and proprietary; integration depth will be a significant engineering challenge.

---

## 10. Investment Thesis

**Bull Case:** Corelayer has the right team (Goldman Sachs production infra veterans), the right problem (regulated enterprise AIOps is genuinely underserved), and the right product architecture (BYOC, zero data retention, context graph). If the founders can land 2-3 beachhead financial institution customers and demonstrate measurable reduction in on-call burden, the company has the makings of a dominant vertical SaaS platform with high switching costs and expanding scope. The preflight integration with coding agents is a visionary feature that positions Corelayer ahead of the agentic engineering wave.

**Bear Case:** Enterprise sales at regulated institutions is brutally hard and slow. Without significant commercial traction, a larger observability vendor could build similar functionality or the founders could be outcompeted by a larger team with more enterprise sales capacity. The AI agent reliability bar in production is extremely high, and a reputational failure early could be company-ending.

**Overall:** This is a high-conviction seed-stage bet on an exceptional founding team solving a well-defined problem in a premium-priced vertical. The risk is standard early-stage execution risk, not thesis risk. Strong candidate for a $2-4M seed round.

---

## 11. Recommendation and Next Steps

**Recommendation:** Invest at seed stage. The founding team's direct domain expertise, regulated-environment product architecture, and precise go-to-market framing are the clearest signals of a team likely to execute. Request financial terms and early customer reference calls.

**Diligence Priorities:**
- Early customer or pilot deployments -- who has deployed, what environment, what results?
- Technical architecture review: how does the context graph handle multi-cloud, multi-system environments?
- Revenue model and pricing validation: what are regulated enterprise customers willing to pay for SRE automation?
- Competitive displacement story: what do customers say they were using before?
- Team expansion plan: who are the first 3-5 hires?

---

## Founder Questions

1. **Customer zero:** Who is your first paying customer, what environment are they running, and what specific outcome has Corelayer delivered for them so far?

2. **Goldman Sachs context:** What was the specific production incident or operational pain you experienced at Goldman Sachs that convinced you this problem was worth founding a company around? Can you describe a concrete example?

3. **Context graph architecture:** How does the context graph work technically? How long does it take to build meaningful context in a new customer environment, and what is the minimum data footprint needed to be useful?

4. **AI reliability bar:** In a regulated production environment, what happens when Corelayer takes an automated remediation action that turns out to be wrong? How do you think about the liability architecture, and what controls exist?

5. **BYOC complexity:** How difficult has it been to support BYOC deployments in practice? What are the most common failure modes in regulated customer environments?

6. **Sales motion:** Financial institution sales cycles are long. How are you prioritizing growth-stage fintechs versus Fortune 500 banks, and what does your current pipeline look like?

7. **Preflight feature:** The preflight integration with coding agents is a forward-looking feature. Is this already built and have any customers used it? What was the outcome?

8. **Pricing model:** What do you charge, or plan to charge? How did you arrive at that pricing, and what is the willingness-to-pay evidence from conversations with regulated enterprise buyers?

9. **Competitive differentiation:** If Datadog announced a BYOC, on-prem deployment option with zero data retention next quarter, how would you respond? What part of your value proposition would remain differentiated?

10. **12-month milestones:** What specific milestones -- in terms of customer count, ARR, or product capability -- define success for Corelayer at the end of 2026, and what are the two or three things most likely to prevent you from hitting them?
