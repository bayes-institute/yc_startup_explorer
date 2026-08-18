# Investment Memo: Cyberdesk

**Batch:** YC S25 | **Stage:** Pre-Seed / Seed | **Location:** San Francisco, CA | **Date:** August 2026

---

## 1. Executive Summary

Cyberdesk is building the first self-learning computer use agent for developers, enabling programmatic automation of desktop workflows on legacy and modern Windows applications. The company's novel trajectory caching approach delivers 5-10x faster execution on repeated workflows while maintaining adaptive intelligence for unexpected UI changes. With production deployments already live in healthcare (EHR appointment booking) and a strong enterprise security posture (HIPAA, SOC 2 in progress), Cyberdesk is attacking a genuinely hard technical problem with a real customer base just weeks after launch. At $6T in enterprise knowledge work as the addressable market, and with an exceptional technical founding team, this is a high-conviction early-stage bet on the agentic automation wave.

**Recommendation: Strong Pass to Investment Committee for Seed consideration.**

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Cyberdesk |
| Website | https://www.cyberdesk.io |
| Founded | 2025 |
| Team Size | 2 (founders only) |
| YC Batch | Summer 2025 |
| Industries | AI, Developer Tools, RPA, Workflow Automation, Enterprise Software |

Cyberdesk provides an SDK and cloud platform (TypeScript and Python) that allows developers to automate desktop GUI workflows using AI-powered computer use agents. The core product is Cyberdriver, a daemon installed on target machines, combined with a cloud-based orchestration layer that plans, executes, and learns from automation tasks.

---

## 3. Problem

Legacy enterprise software runs on Windows desktop applications that predate the web era. EHR systems (Epic, Cerner), ERPs (SAP GUI, Oracle Forms), government portals, and manufacturing software have no APIs, no webhooks, and no programmatic interface. The current solutions are:

1. **Traditional RPA (UiPath, Automation Anywhere):** Brittle, selector-based automation that breaks on minor UI changes, requires expensive professional services, and cannot handle dynamic or unexpected states.
2. **Human workers:** Teams of people manually clicking through forms. Expensive, slow, and error-prone. Cyberdesk's first customer is replacing an entire team doing manual EHR data entry.
3. **First-generation computer use APIs (Anthropic, OpenAI):** Powerful but prohibitively slow and expensive for production workloads, with no memory or learning capability.

The result: companies are paying billions annually for knowledge workers to perform repetitive GUI-based tasks that should be automated but cannot be reliably automated with existing tools.

---

## 4. Solution and Product

Cyberdesk's core innovation is the **Trajectory system** -- a caching and memory mechanism that records successful automation paths and replays them at 5-10x speed, while maintaining an adaptive fallback to full LLM reasoning when unexpected UI states are encountered. Experienced humans use familiar applications faster than novices while still handling exceptions -- Cyberdesk applies the same principle to software agents.

**Key product components:**

- **Cyberdriver:** A lightweight daemon installed on target Windows machines that enables remote automation control and screen capture.
- **TypeScript and Python SDKs:** Developer-first interfaces for defining, triggering, and monitoring automation workflows programmatically.
- **Trajectory caching:** Vision-based workflow recording that converts successful LLM-guided runs into fast, deterministic but adaptable replay paths.
- **Extract Prompt:** Vision-based data extraction with structured output and async processing modes.
- **Focused Action:** Dynamic decision logic that allows cached workflows to handle novel states without full LLM re-planning.
- **Web Dashboard:** No-code workflow creation and run monitoring.
- **Webhooks (Slack, Zapier):** Workflow event notifications and integration with existing toolchains.

The security architecture is notably mature for a two-person team: Basis Theory-backed secret vaulting, zero-data-retention preference with LLM vendors, least-privilege infrastructure access, HIPAA compliance badge, and SOC 2 Type II in progress.

---

## 5. Technology and Differentiation

The central technical bet is that **workflow memory compounds over time**. Every successful run makes future runs faster and cheaper. This creates a natural moat: customers who have accumulated trajectory libraries are deeply embedded and would face significant switching costs.

Key differentiators versus alternatives:

| Dimension | Cyberdesk | Traditional RPA | Raw LLM Computer Use |
|---|---|---|---|
| Setup | SDK + Cyberdriver (minutes) | Professional services (weeks-months) | API integration |
| Speed | 5-10x faster after first run | Fast but brittle | Slow (full inference per action) |
| Adaptability | High (LLM fallback) | Low (breaks on UI changes) | High but expensive |
| Cost at scale | Decreasing (cached paths) | Fixed | Linear with inference |
| Learning | Yes (trajectory accumulation) | No | No |

The vendor-neutral architecture (works with any LLM provider on the backend) reduces concentration risk and gives enterprises flexibility in model selection.

---

## 6. Market Opportunity

- **Total Addressable Market:** $6T in global enterprise knowledge work, with a significant fraction involving repetitive desktop GUI tasks.
- **Robotic Process Automation market:** Approximately $13B in 2024, growing at ~23% CAGR. Traditional RPA is increasingly disrupted by AI-native approaches.
- **Healthcare IT automation:** The US healthcare system spends an estimated $800B+ annually on administrative costs, with a large share driven by manual EHR data entry.

Every enterprise currently running a team of people to click through a legacy application is a potential Cyberdesk customer. The immediate beachhead (healthcare EHR intake, legacy Windows ERPs) is large and underserved, and success there creates a credible expansion path to any industry with legacy desktop software.

---

## 7. Business Model

The business model details are not publicly disclosed at this pre-revenue stage, but the natural model for developer-platform RPA is:

- **Usage-based pricing** on workflow runs (per-execution or per-minute of automation)
- **Trajectory storage** as a platform stickiness driver (customers pay for accumulated learning)
- **Enterprise contracts** with volume commitments for production-grade deployments

The HIPAA compliance and enterprise security posture suggest targeting mid-market and enterprise healthcare and financial services customers, where ACV can range from $50K to $500K+ per account.

---

## 8. Traction and Milestones

- Launched mid-July 2025 (weeks before this analysis)
- Live production deployments in healthcare EHR workflows
- Creating appointments in electronic health record applications
- Processing files in legacy ERP systems
- Public GitHub repository (open-source Cyberdriver component)
- HIPAA badge achieved; SOC 2 Type II in progress
- Waitlist model for self-serve onboarding

For a two-person team weeks post-launch, having live production deployments in healthcare -- one of the most demanding compliance environments -- is a meaningful signal of both product readiness and founder execution speed.

---

## 9. Team

**Mahmoud Al-Madi -- CEO/Co-Founder**
- Rice University, Electrical Engineering
- Built AI and ML solutions at Baylor College of Medicine (Neuroscience) and Texas Children's Hospital
- Co-published research at the Rice Networks Group
- Built RPA solutions impacting 20,000+ employees at a Fortune 100 company -- direct domain expertise and personal insight into the problem

**Alan Duong -- CTO/Co-Founder**
- Software engineer at NASA's Launch Control Center
- Rice CS (dropped out to found companies)
- First founding engineer at a PearX-backed AI startup ($2M seed)
- Built and scaled a consumer AI app to thousands of paying users (second-time founder)
- Building in the computer use space since Anthropic's first computer use release in October 2024

**Assessment:** This is an unusually strong technical founding team for a pre-seed company. Mahmoud brings direct enterprise RPA domain expertise -- he lived the problem at a Fortune 100. Alan brings infrastructure-grade engineering credibility (NASA) and prior startup scaling experience. Both have been building in the computer use space since its earliest days.

---

## 10. Competitive Landscape

| Competitor | Approach | Weakness vs. Cyberdesk |
|---|---|---|
| UiPath / Automation Anywhere | Selector-based RPA | Brittle, expensive services, no AI adaptation |
| Anthropic Computer Use API | Raw LLM vision | Slow, expensive, no memory or learning |
| OpenAI Operator | Consumer/web focused | Not designed for enterprise legacy desktop |
| Induced AI | Browser automation | Browser-only, not legacy desktop apps |
| Skyvern | Browser automation | Browser-only focus |
| Microsoft Power Automate | Desktop flows | Requires structured APIs, no vision-based intelligence |

Cyberdesk's most direct competition comes from other AI-native desktop automation startups, but the trajectory-caching moat and healthcare production deployments represent a meaningful technical and commercial lead.

---

## 11. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| LLM provider (Anthropic/OpenAI) launches competing product | High | Trajectory system creates proprietary layer above any LLM; vendor-neutral architecture |
| Enterprise security/compliance hurdles slow sales cycles | Medium | HIPAA badge and SOC 2 in progress; Basis Theory vaulting |
| Team size (2 people) limits execution bandwidth | High | YC network and capital; focused beachhead strategy in healthcare |
| Trajectory caching fails on highly dynamic UIs | Medium | LLM fallback ensures graceful degradation; not a binary failure |
| Traditional RPA vendors add AI vision capabilities | Medium | Incumbents have organizational debt on legacy selectors; high switching costs |
| Customer concentration risk | High | Mitigated as customer base grows; appropriate risk for current stage |

---

## 10 Founder Questions

1. **Trajectory durability:** What percentage of cached trajectories break when the target application updates? How do you detect and repair broken trajectories automatically, and what is the customer experience during that window?

2. **Pricing and unit economics:** What is your current pricing model? What is the cost per workflow run (LLM inference plus infrastructure) versus what you charge, and how does that margin evolve as trajectories accumulate?

3. **Go-to-market motion:** Is the end buyer a developer, a CTO, or an operations buyer? How are you reaching them, and what is your current sales cycle length and CAC?

4. **Healthcare beachhead defensibility:** How did you land your first healthcare customer? Is the buying process through IT procurement, clinical operations, or a developer at the hospital? What does the champion profile look like?

5. **Cyberdriver installation model:** Cyberdriver requires installation on target machines. Enterprise endpoint security policies often block unapproved software. How are you navigating IT approval processes, and is there a cloud-hosted desktop (VDI) path?

6. **Competitive moat timeline:** At what point does the trajectory library become a genuine switching cost? How many successful runs per workflow are needed before a customer is practically locked in?

7. **Model provider strategy:** Which LLM providers do you currently support on the backend? If a customer requires on-premise or air-gapped deployment with local models -- common in healthcare and government -- can Cyberdesk support that?

8. **Scope of automation:** Are there classes of desktop workflows you cannot currently automate (e.g., CAPTCHA, biometric authentication, multi-monitor setups)? What is on the technical roadmap to expand coverage?

9. **Team scaling plan:** With YC funding, what are your first three hires, and how do you prioritize between engineering depth, sales, and customer success?

10. **Long-term vision:** Do you see Cyberdesk as a horizontal automation infrastructure (the AWS of desktop automation) or a vertical solution optimized for healthcare/ERP workflows? How does that choice affect your fundraising narrative and competitive positioning?
