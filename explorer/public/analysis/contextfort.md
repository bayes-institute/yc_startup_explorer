# Investment Memo: ContextFort

**YC Batch:** S25 | **Stage:** Pre-seed | **Founded:** 2025 | **Team:** 2 | **Location:** San Francisco, CA

---

## 1. Executive Summary

ContextFort is an AI agent security platform providing enterprise security teams with visibility and controls over AI agents operating in endpoint environments -- covering both browser agents and AI coding agents. The product monitors every action an AI agent takes (pages visited, files accessed, network connections, processes spawned) at the OS level using eBPF on Linux, Endpoint Security Framework on macOS, and ETW/Minifilter on Windows, producing a tamper-resistant audit trail independent of the agent itself. As enterprises begin deploying AI coding agents (Cursor, Claude Code, GitHub Copilot Workspace) and browser automation agents at scale, the absence of security oversight creates real risk: agents inherit full user permissions with no sandbox, no audit trail, and no controls. ContextFort is building the security layer that enterprise InfoSec teams will require before broad internal AI agent deployment.

---

## 2. Problem

The proliferation of AI agents in enterprise environments has outpaced the security infrastructure to govern them. Two distinct agent categories create acute risk:

**AI Coding Agents (Cursor, Claude Code, GitHub Copilot Workspace):**
When an engineer runs a coding agent on their machine, the agent inherits their full system permissions with no restrictions. The agent can read .env files, SSH keys, credentials, proprietary source code, and any file the user can access. It can spawn subprocesses, execute shell commands, install packages, and make outbound network connections -- all without generating a security-reviewable audit trail. Existing EDR (Endpoint Detection and Response) tools like CrowdStrike detect malicious threats; they do not audit what AI agents do. These are fundamentally different questions.

**AI Browser Agents (Comet, Atlas, Claude Computer Use):**
When an AI agent controls a browser, it can visit arbitrary websites, input text into forms, click submit buttons, extract session-authenticated data, and move information across organizational boundaries. Enterprise security teams have no visibility into agent browser sessions and no mechanism to prevent data exfiltration via this vector.

In both cases, the problem is not malicious software -- it is that a legitimately authorized AI tool can access and exfiltrate sensitive data in ways that are invisible to current security tooling.

---

## 3. Solution

ContextFort addresses both agent categories with distinct but architecturally coherent products:

**For AI coding agents -- OS-level telemetry:**
- Monitors from the kernel level, independent of the AI agent, using eBPF (Linux), Endpoint Security Framework (macOS), and ETW + Minifilter (Windows).
- Records every file read/write (including .env, credentials, SSH keys), every outbound network connection (destination, data sent, initiating process), and every subprocess spawned (shell commands, package installs, builds).
- Produces an independent audit trail that the agent cannot tamper with.
- Designed to answer the audit question ("what did this agent do?") rather than the threat detection question ("is this malicious?").

**For AI browser agents -- Chrome extension with controls:**
- Detects when an AI agent takes control of a Chrome browser.
- Records the full session: pages visited, clicks, text input, and form submissions.
- Provides active controls: block specific actions on specific pages (e.g., prevent clicking Submit on email), block cross-site data flows (e.g., prevent navigation to Atlassian after visiting StackOverflow).
- Built for named browser agent platforms: Comet, Atlas, and Claude Computer Use.

The dual product surface gives ContextFort coverage over the two primary AI agent deployment modes in enterprise environments today.

---

## 4. Market Opportunity

ContextFort is positioned at the intersection of two large and growing markets:

- **Endpoint security:** The EDR/endpoint security market is $15B+ and growing at approximately 15% CAGR. CrowdStrike alone generates $3B+ ARR. AI agent monitoring is additive to this market -- not a replacement -- creating upsell and co-sell opportunities.
- **AI governance and compliance:** Emerging regulatory frameworks (EU AI Act, executive orders on AI security, NIST AI RMF) are driving enterprise demand for AI audit infrastructure. Gartner projects AI governance as a top enterprise priority through 2027.
- **Enterprise AI agent adoption:** Coding agents are already deployed at hundreds of thousands of developers. Browser agents are in early enterprise rollout. As adoption scales, the compliance and security pressure to govern these agents grows commensurately.

The immediate TAM is enterprise security buyers at organizations with significant AI agent deployments. At $50K-$200K annual contract values for security infrastructure, capturing 500 enterprise customers represents $25M-$100M ARR.

---

## 5. Business Model

Enterprise security products typically monetize via annual subscription contracts structured per endpoint or per seat. ContextFort's likely model:

- **Browser agent product:** Per-seat or per-organization license for the Chrome extension with controls, sold to security teams.
- **Coding agent telemetry:** Per-developer or per-endpoint monitoring license, integrated with existing SIEM/SOAR toolchains.
- **Enterprise platform:** Unified dashboard for security teams to manage both browser and coding agent policies, with alerting and reporting -- a natural upsell to the individual product licenses.
- **Compliance reporting module:** Export-ready audit logs and reports for regulatory review (SOC 2, EU AI Act compliance, CMMC for defense) -- a premium tier justification.

Security buyers have established procurement budgets and willingness to pay for compliance-enabling tools. The CrowdStrike comparison is deliberate: ContextFort positions as the AI agent security layer that EDR does not provide, making it additive rather than substitutive to existing security spend.


---

## 6. Competitive Landscape

| Competitor | Approach | Gap ContextFort Addresses |
|---|---|---|
| CrowdStrike / SentinelOne (EDR) | Threat detection and prevention | Do not audit AI agent behavior; different question entirely |
| Cato Networks / Zscaler (SASE) | Network-level controls | No endpoint AI agent visibility |
| Nudge Security | SaaS governance | Not AI agent-specific; no browser session recording |
| HiddenLayer | AI model security | Model-level, not agent execution-level |
| Protect AI | MLOps security | Model and pipeline security; not agent execution |

The AI agent security category is genuinely nascent. No established security vendor has purpose-built tooling for AI agent behavioral monitoring at the endpoint level. This is ContextFort window: the category is being created, and first-mover advantage in enterprise security is meaningful because security tools are embedded into compliance processes and are extremely sticky once deployed.

---

## 7. Team

**Ashwin Ramachandran (Co-founder):** MS CS at UC San Diego; CS at IIT Bombay. Earlier work involved automating drawing reviews for construction contractors -- indicating product experience with document intelligence in a workflow context. The prior YC launch (ContextFort as Copilot for Construction Drawing Review) and subsequent pivot to AI agent security represents a meaningful directional shift that warrants exploration in the founder interview.

The founding team is 2 people. The technical capabilities required -- eBPF kernel programming, Windows ETW/Minifilter driver development, Chrome extension architecture, and enterprise security sales -- represent a wide skill set for a 2-person team. The kernel-level monitoring on three operating systems is sophisticated systems programming that signals real technical depth.

---

## 8. Traction and Validation

ContextFort is a YC S25 company. Public signals:

- Product is live with public GitHub repo -- open source component signals developer-trust strategy.
- Browser agent protection product is in active development with named support for Comet, Atlas, and Claude Computer Use specifically.
- Autonomous agents (coding agent) product has a CLI tool (npm i -g @contextfort-ai/openclaw-secure) -- installable and usable today.
- Claude Code integration listed as In Progress -- indicates awareness of the key enterprise coding agent deployment.
- The company has pivoted from construction drawing review (prior YC launch) to AI agent security -- suggesting the current positioning emerged from real market feedback.

No public customer count or revenue metrics are disclosed. The existence of a named CLI package and a GitHub repo suggests at least development-stage usage among security engineers.


---

## 9. Go-to-Market Strategy

AI agent security is a category creation exercise, which requires both education and direct enterprise engagement:

- **Security community outreach:** RSA, Black Hat, and DEF CON are natural venues. Publishing research on AI agent security risks (specific threat vectors, attack scenarios, compliance gaps) creates thought leadership that drives inbound.
- **Open-source components:** The OpenClaw CLI and GitHub repo create a developer/security-engineer entry point before enterprise procurement begins.
- **Direct outreach to enterprise InfoSec teams:** CISOs and VPs of Security at companies that have publicly announced AI coding agent deployments (GitHub Copilot enterprise customers, Cursor for Business customers) are the priority targets.
- **Partnership with AI agent vendors:** Positioning ContextFort as the recommended security layer for Comet, Atlas, and Cursor for Business deployments creates distribution leverage.
- **Compliance-driven urgency:** As EU AI Act enforcement begins and U.S. agencies publish AI security guidance, compliance requirements will drive procurement urgency independent of direct sales effort.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| CrowdStrike or SentinelOne adds AI agent monitoring to existing EDR products | High | Enterprise security buyers prefer best-of-breed in novel categories; EDR vendors are slow to ship; ContextFort must build enterprise relationships quickly |
| AI agent adoption slows due to backlash or regulatory restriction | Medium | Security demand is counter-cyclical to agent adoption risk -- more concern = more demand for oversight tools |
| Kernel-level software causes stability issues on enterprise endpoints | High | Rigorous QA, gradual rollout, and rollback capabilities are mandatory; stability issues are brand-destroying in security |
| Founder pivot history signals lack of conviction or focus | Medium | The pivot from construction to agent security is directionally coherent (both involve monitoring workflows); assess in founder interview |
| 2-person team cannot cover enterprise sales, kernel engineering, browser extension, and compliance simultaneously | High | Must raise and hire aggressively; identify co-founder or senior hire for enterprise sales |
| Agent vendors build first-party security/audit tools | Medium | First-party tools have conflict of interest in providing objective audit; third-party monitoring is more credible to compliance teams |

---

## 11. Investment Thesis

ContextFort is a timely category-creation bet in AI agent security -- a real problem that every enterprise will need to solve as AI agent adoption scales. The technical approach (kernel-level monitoring on all three major OS platforms) is sophisticated and genuinely differentiated from existing EDR tools. The dual coverage of browser agents and coding agents is exactly the right product scope for the enterprise InfoSec buyer who needs to govern both vectors.

The primary risks are execution at a 2-person team size, the history of a prior pivot, and the window risk from established security vendors. However, enterprise security is a market where purpose-built point solutions with strong technical credibility routinely outcompete general-purpose EDR add-ons in new categories. CrowdStrike built a category and won it; ContextFort has the same structural opportunity in AI agent security.

**Recommended action:** Technical validation of the eBPF monitoring approach and coverage completeness. Founder interview to understand the pivot rationale and current team security sales experience. Reference calls with any current enterprise users.

---

## Founder Questions

1. The prior YC launch for ContextFort was Copilot for Construction Drawing Review. Can you walk through the decision to pivot to AI agent security -- what market signal or customer conversation drove that shift, and how confident are you that the current positioning is the right one?

2. The coding agent telemetry product uses eBPF on Linux, ESF on macOS, and ETW + Minifilter on Windows. Have you shipped kernel-level software to enterprise endpoints before? What is your QA and rollback process to ensure you do not cause system instability at customer sites?

3. You position explicitly against CrowdStrike: EDR detects threats, it does not audit what AI agents are doing. Have you engaged any enterprise CISOs with this framing? What has their response been, and are they willing to deploy a second agent on endpoints for AI monitoring?

4. The browser agent Chrome extension targets Comet, Atlas, and Claude Computer Use specifically. Have you had conversations with any of these vendors about a formal partnership or recommended security layer status? What would that relationship look like?

5. OpenClaw is your CLI tool for coding agent security, and Claude Code integration is listed as In Progress. When will Claude Code support ship, and have you engaged the Anthropic enterprise team about ContextFort as a recommended security layer for Claude Code for Business deployments?

6. What is the current state of paying customers -- do you have any enterprise paying customers today, and if so, at what ACV and what was the procurement process? If not, what is the closest prospect to closing?

7. Enterprise security procurement typically requires SOC 2 Type II certification, penetration testing reports, and detailed security questionnaires. What certifications does ContextFort hold today, and what is the timeline to achieve certifications required for Fortune 500 procurement?

8. The browser agent controls include blocking specific cross-site data flows. How is that policy defined and enforced -- is it a declarative policy language, a UI-based rule builder, or something else? Who in the organization configures it?

9. ContextFort is a 2-person team. What are the skill sets of both founders -- specifically, which founder owns kernel/systems engineering and which owns enterprise sales/GTM? What is your immediate hiring priority?

10. As AI agents become more capable, the security risk surface grows. What is ContextFort 3-year product vision -- are you building toward a comprehensive AI agent governance platform (policy, audit, access control), or staying focused on monitoring and controls? What would need to be true for ContextFort to be the defining security platform for the agentic enterprise?
