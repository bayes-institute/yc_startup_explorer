# Investment Memo: Decawork

**YC Batch:** S26 | **Stage:** Pre-seed | **Status:** Active
**Date of Analysis:** August 2026
**Analyst:** VC Research Team

---

## 1. Executive Summary

Decawork is building the agent control plane for enterprise IT teams -- a single platform to deploy, govern, monitor, and retire the AI agents proliferating across corporate environments. The core insight is structural: every prior wave of enterprise technology (cloud, SaaS, the digital workspace) eventually got consolidated under IT governance, and AI agents are next. Decawork positions itself as the infrastructure layer that makes AI agents safe enough for IT to approve rather than block. With SOC 2 certification already achieved (July 2026), a two-person team from NVIDIA and Barclays AI backgrounds, and early enterprise-grade credibility, Decawork is an early-stage bet on an inevitable governance problem. The risk is execution speed in a space where large platform vendors (ServiceNow, Microsoft, Okta) will eventually move.

---

## 2. Company & Product Overview

| Attribute | Detail |
|---|---|
| Product Name | Decawork |
| Founded | 2026 |
| Headquarters | San Francisco, CA |
| Team Size | 2 |
| YC Batch | Summer 2026 |
| Website | decawork.ai |
| YC Partner | Brad Flora |
| SOC 2 | Certified as of July 2026 |

Decawork provides a control plane that sits between enterprise IT and the AI agents employees build internally. The product offers:

- **Identity per agent:** Each agent gets its own identity and scoped credentials, rather than running under a shared service account or individual user credentials
- **IT approval gate:** Before an agent goes live and touches company systems, IT must review and approve its access scope
- **Tool-call interception:** Every action an agent takes is logged. Sensitive actions route through an approval queue
- **Operational monitoring:** Decawork watches every run, alerts IT when credentials or integrations fail, and provides a retirement workflow for unused agents
- **Any-stack compatibility:** Agents built in Claude Code, Codex, or any other framework can be onboarded through one standard operating layer

The SOC 2 certification achieved within the company's first months signals enterprise sales readiness and reflects the founders' familiarity with enterprise compliance requirements.

---

## 3. Problem

The proliferation of AI coding agents -- Claude Code, GitHub Copilot Workspace, Codex, Cursor, and dozens of enterprise-specific tools -- means every team in a company can now build and deploy software agents that interact with real systems and real data. What started as individual productivity experiments has become a governance crisis inside enterprises.

The problem manifests in three ways.

**Agent sprawl.** There is no inventory. IT cannot tell you how many agents are running, what systems they can access, or who built them. By mid-2026, medium-large enterprises have hundreds of internally built agents, most of them undocumented.

**Access control failures.** Agents are built by developers who give themselves (and by extension the agent) whatever permissions they need to test. When those agents go into production, they often run with excessive privileges -- read/write access to production databases, API keys scoped to the full account rather than the minimum necessary.

**Maintenance black holes.** When an agent breaks -- an API changes, a credential rotates, a data schema shifts -- nobody gets an alert. The agent silently fails, or worse, silently produces incorrect outputs until someone notices a business impact.

IT's current response is binary: ignore the problem (accumulating compliance debt) or block agent usage outright (destroying the productivity gains the business just achieved). Decawork provides the third option.

---

## 4. Solution & Technology

Decawork's technical approach mirrors patterns from adjacent, validated markets.

**Identity and credential management per agent** borrows from the service account model in Kubernetes and the machine identity patterns of HashiCorp Vault and AWS IAM roles. Each agent gets a unique identity (e.g., agt_9d20b7) with scoped credentials.

**Approval workflows** are analogous to PAM (Privileged Access Management) tools like CyberArk and BeyondTrust, applied to AI agents rather than human operators. Sensitive tool calls -- file writes, external API calls, database updates -- require IT approval before execution, while read-only or low-risk operations proceed automatically.

**Agent monitoring and alerting** draws from the observability space (Datadog, Grafana) but specialized for the agentic execution model: tracking agent-level telemetry such as which tools were called, what data was accessed, and whether outputs match expected behavior.

**One-click onboarding for existing agents** means Decawork does not ask IT to rebuild agents on a new platform. The agent stays as-built; Decawork wraps it with the governance layer, dramatically lowering adoption friction.

---

## 5. Market Opportunity

The AI governance and agent management market is nascent but growing rapidly. Adjacent market sizing:

- **PAM (Privileged Access Management):** $3.8B in 2025, growing at ~25% CAGR. CyberArk, BeyondTrust, Delinea are leaders. Decawork's agent identity layer is a direct parallel.
- **IT Service Management (ITSM):** $12B+ (ServiceNow generates $20B+ in revenue). Successful agent governance platforms will need deep ITSM integration.
- **AI/ML governance platforms:** $500M-$1B today, projected to reach $5-10B by 2030 as regulatory pressure (EU AI Act, SEC guidance) forces enterprise compliance.

Bottoms-up: every enterprise deploying AI agents internally needs a governance layer. By 2026, this is effectively every enterprise in the Fortune 5000. If Decawork captures $50K ARR per customer across 1,000 enterprise customers, that is $50M ARR -- a reasonable Series B target. CyberArk's machine identity management products alone generate $200M+ in ARR; Decawork's agent control plane can be the machine identity layer for the AI era, priced accordingly.

---

## 6. Business Model & Monetization

No public pricing is disclosed, but the likely model mirrors enterprise IT security and governance tools:

**Per-agent licensing:** A recurring charge for each active agent under management. Scales naturally with customer adoption of AI agents.

**Platform fee plus usage:** A base platform fee for IT admin access, monitoring, and approvals, plus a per-execution or per-agent fee for usage-based metering.

**Enterprise tier:** Custom contracts with dedicated support, SLA guarantees, compliance reporting (audit logs, access reviews), and on-prem/VPC deployment -- all of which enterprise IT teams will require.

Given the SOC 2 posture and the typical buying profile (enterprise IT, CISO, CTO), average contract values in the $50K-$250K range at maturity are reasonable comparables (Okta, CyberArk, ServiceNow all operate in this ACV range for mid-market and enterprise).

---

## 7. Traction & Metrics

No public revenue or customer metrics disclosed. Key observable signals:

- SOC 2 certified as of July 2026 -- a strong indicator of early enterprise conversations requiring compliance documentation
- Website live with demo booking CTA ("Book a demo"), suggesting active sales pipeline development
- No job postings at time of analysis, consistent with very early stage
- YC partner Brad Flora, who has a strong enterprise infrastructure track record

The S26 batch timing places Decawork at approximately 6-12 months of company existence. SOC 2 in this timeframe suggests either prior enterprise relationships driving urgency, or the founders' Barclays/NVIDIA backgrounds giving them credibility with early enterprise pilots that required compliance certification before engagement.

---

## 8. Competitive Landscape

| Competitor | Category | Relationship to Decawork |
|---|---|---|
| ServiceNow (AI Agent Orchestration) | Enterprise ITSM / workflow | Platform risk; could build agent governance natively |
| Microsoft (Copilot Studio + Azure AI Foundry) | Enterprise AI platform | Could offer agent monitoring within M365 ecosystem |
| Okta (Machine-to-Machine Identity) | Identity provider | Solves the credential layer but not agent governance holistically |
| Temporal / Prefect | Workflow orchestration for agents | Developer tools, not IT governance oriented |
| Torq / Tines | Security automation | SOAR-adjacent, not agent governance |
| Internal IT tools | Homegrown solutions | The status quo Decawork replaces |

Decawork's clearest risk is platform encroachment from Microsoft (which controls the desktop and cloud infrastructure where most agents run) and ServiceNow (which already owns IT workflows in large enterprises). The "neutral control plane" positioning -- any agent, any stack -- is Decawork's primary defense against being absorbed into a single platform's ecosystem.

The genuine whitespace is the multi-vendor, any-stack governance layer. Microsoft will govern Microsoft agents well; it will never be the best governance layer for Claude Code agents or open-source frameworks. Decawork wins by being the Switzerland of agent governance.

---

## 9. Team Assessment

**Sarthak Aggarwal -- Founder**
Deployed AI systems at NVIDIA that ran at OpenAI and Meta -- real, production-scale enterprise AI infrastructure experience. Worked on enterprise AI at Ema (which counts Microsoft and Hitachi as customers), giving him direct exposure to enterprise sales and IT security requirements. Led Conquest, Asia's largest student-run accelerator. Google Code-In Global Winner. BITS Pilani.

**Aman Raj -- Founder**
Built AI compliance tooling at Barclays used by 240+ internal teams globally -- directly relevant experience. He has built and operated exactly the kind of governance infrastructure Decawork is commercializing. Also founded a fintech company (52K families, $1.5M in scale) and built a consumer AI app to 100K+ MAU (Google Play Best App 2024). IIT Kharagpur.

**Assessment:** This is a strong founding team for this specific problem. Aman's Barclays experience building AI compliance tooling for 240+ teams is a credibility moat -- he has built the internal version of what Decawork is selling externally. Sarthak's enterprise AI deployment experience at NVIDIA provides the technical depth to understand what enterprise engineering teams actually build. The combination of enterprise IT insider knowledge (Aman) and enterprise AI deployment expertise (Sarthak) is well-matched to the product and buyer.

---

## 10. Risks & Mitigants

**Risk 1: Platform encroachment by Microsoft or ServiceNow**
These companies control enterprise IT budgets and have the distribution to offer "good enough" agent governance as part of their existing platforms.
*Mitigant:* Neither can credibly govern agents that run on their competitors' infrastructure. Decawork's multi-stack neutrality is a structural advantage that platform vendors cannot replicate without undermining their own commercial interests.

**Risk 2: "Too early" risk -- enterprise IT does not yet have budget for agent governance**
IT organizations may acknowledge the problem but defer budget until agent sprawl causes a material incident.
*Mitigant:* SOC 2 and agent identity management align with existing security budget categories (PAM, IAM, access governance). The pitch is "this is your existing PAM spending for the AI era," not a new budget line.

**Risk 3: Developer adoption friction**
Developers who built agents may resist IT oversight, creating internal political friction that slows Decawork's deployment.
*Mitigant:* Decawork's framing is "Teams build. Decawork operates. IT sets the boundaries" -- positioning IT as the governance authority while developers retain the building experience. The product does not block development; it wraps production.

**Risk 4: Rapid evolution of AI agent frameworks**
The agent tooling landscape (Claude Code, Codex, LangChain, AutoGPT derivatives) is changing fast. If a dominant agent framework emerges and builds its own governance layer, Decawork's value proposition narrows.
*Mitigant:* Framework-agnostic architecture is a core design principle. The analogy is Datadog: it monitors apps built in any language because it operates at the infrastructure layer, not the application layer.

**Risk 5: Two-person team in an enterprise sales motion**
Enterprise IT deals require multiple stakeholders (CISO, CTO, procurement), long cycles, and intensive relationship management that a 2-person team cannot sustain.
*Mitigant:* First hires should include an enterprise sales profile. YC network provides early warm introductions. SOC 2 certification compresses some of the compliance diligence cycle.

---

## 11. Investment Thesis

Decawork is building infrastructure for an inevitable governance problem. Every enterprise deploying AI agents internally -- which is effectively every enterprise in 2026 -- will eventually need IT to take ownership of those agents. The companies that win this market will be the ones who get to IT before the incident that forces emergency action.

The team has direct, lived experience with the problem from both the enterprise AI side (NVIDIA, Ema) and the internal IT compliance side (Barclays). The SOC 2 certification in the company's first months signals a seriousness about enterprise readiness that most S26 companies will not demonstrate for 18-24 more months.

**Recommendation:** INVEST at seed with a conviction position. The problem is real and growing, the team is uniquely credentialed, the SOC 2 provides an early-mover enterprise signal, and the structural whitespace (neutral, multi-stack agent governance) is defensible against platform incumbents. The primary risk is timing -- whether enterprise IT is ready to budget for this -- but the Barclays founder's background suggests he knows exactly how to frame the ROI case for CISOs and CIOs.

**Target check:** $500K-$1.5M at seed, targeting a first enterprise reference customer within 6 months and $1M ARR within 18 months post-close.

**Bull case:** Decawork becomes the CyberArk of AI agent identity -- a $500M+ ARR platform that every enterprise IT team uses to govern its AI agent estate. Acquisition target for Okta, CyberArk, or ServiceNow at $2-5B.

**Bear case:** Microsoft or ServiceNow builds an adequate agent governance layer as a free add-on to existing enterprise contracts, removing budget and motivation for a standalone tool.

---

## 10 Questions for the Founders

1. **Early customers:** Have you signed any paying enterprise customers yet, even at a pilot rate? What was their primary driver for engaging -- a security incident, compliance requirement, or proactive governance initiative?

2. **IT buyer vs. developer buyer:** Who actually initiates the conversation -- IT/security teams reacting to agent sprawl, or engineering leaders proactively seeking governance? How does this change your sales motion?

3. **Barclays experience:** Aman, you built AI compliance tooling at Barclays for 240+ internal teams. What would you have built differently with Decawork's product had it existed? And what did you learn about the internal political dynamics of getting developers to accept governance tooling?

4. **Competitive displacement:** Have you encountered ServiceNow or Microsoft in a deal? How did you position against them, and who won?

5. **Framework integration depth:** Which agent frameworks are you integrated with today (Claude Code, Codex, LangChain, etc.)? What does adding a new framework integration take?

6. **Pricing model:** What is your pricing structure -- per agent, per seat, platform fee, or usage-based? Have you validated willingness to pay with any enterprise prospects?

7. **SOC 2 process:** You achieved SOC 2 in record time for an S26 company. Was this driven by a specific customer requirement? What was the engineering investment required?

8. **Shadow IT discovery:** How do you discover agents that IT does not know about? Does Decawork have any passive discovery capability, or does every agent need to be actively enrolled?

9. **Regulatory tailwinds:** The EU AI Act requires documentation and oversight of high-risk AI systems. Do you see regulatory compliance as a near-term sales driver, particularly in European enterprises?

10. **Five-year product vision:** Is Decawork ultimately an agent governance layer that IT purchases, or do you see a path to becoming the agent operating system -- where developers also choose Decawork to build and ship agents? How does the product evolve as agents become more autonomous?
