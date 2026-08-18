# Investment Memo: PromptArmor

**Batch:** YC W24
**Stage:** Seed / Series A
**Sector:** AI Security, Cybersecurity, Enterprise GRC
**Location:** San Francisco, CA
**Team Size:** Undisclosed (small)
**Website:** https://promptarmor.com

---

## 1. Executive Summary

PromptArmor is an AI security and risk intelligence platform that helps enterprise security teams assess and continuously monitor the AI risk of their vendor portfolios. As AI capabilities (LLM-powered features, agentic tools, coding assistants) proliferate across vendor ecosystems, PromptArmor provides the threat intelligence, assessment framework, and continuous monitoring that security teams need to govern this new attack surface. The company has built a credible research flywheel -- disclosing novel prompt injection and data exfiltration vulnerabilities across Slack, Atlassian, GitHub, IBM, Notion, and others -- that drives organic enterprise demand. Customers include Fortune 50 companies, top law firms, and leading healthcare organizations. Backed by Garry Tan / YC W24.

---

## 2. The Problem

AI capabilities are being embedded in enterprise software at unprecedented speed. Every major SaaS vendor -- from HubSpot and Salesforce to GitHub and Slack -- has deployed LLM-powered features. The problem: these features introduce novel, LLM-specific security risks that traditional vendor risk management (VRM) frameworks are not equipped to assess:

- **Indirect prompt injection:** Malicious content in data sources (emails, documents, web pages) can hijack an AI agent's behavior, causing it to exfiltrate data, execute malware, or take unauthorized actions -- without any user interaction.
- **Data exfiltration via AI:** AI assistants with access to sensitive data can be manipulated to leak that data to external parties.
- **Agentic risk:** AI agents with tool-calling capabilities (read files, send emails, execute code) can be weaponized to take irreversible, harmful actions at scale.
- **Scope creep:** AI features continuously expand their permissions, connectors, and data access -- often without security team visibility.

PromptArmor's research demonstrates that Claude and ChatGPT connectors change every 9 minutes on average. 2 in 5 Claude connectors call external AI services. Microsoft's own security scan misses 99.6% of malicious skills. These are not theoretical risks -- they are active attack surfaces.

---

## 3. The Solution

PromptArmor offers:

- **AI vendor risk assessment:** Systematic assessment of AI applications across 26 risk vectors, mapped to OWASP Top 10 for LLM, NIST AI RMF, and MITRE Atlas. Covers indirect prompt injection, data exfiltration, agentic risk, and more.
- **Continuous monitoring:** Real-time alerting when vendors change AI scope, expand data access, modify permissions, or introduce new vulnerabilities -- things that happen constantly and that traditional point-in-time assessments miss.
- **Threat intelligence:** Original research and vulnerability disclosures that keep security teams ahead of the latest AI attack vectors.
- **Enterprise integration:** API access, native connectors for existing security workflows, RBAC, and SSO.
- **Free tier:** Assess up to 5 AI applications at no cost, with 1 month of continuous monitoring -- a low-friction enterprise trial.

---

## 4. Product and Technology

PromptArmor's core differentiation is its research capability and threat intelligence engine. The team has disclosed major vulnerabilities across:
- Slack AI (data exfiltration via prompt injection -- covered by The Register, SC Media)
- IBM Bob AI (malware download and execution)
- Atlassian Rovo (zero-click data exfiltration)
- GitHub Copilot CLI (malware download and execution)
- Snowflake Cortex (sandbox escape)
- Microsoft Copilot Cowork (file exfiltration)
- Claude and ChatGPT connectors (scope monitoring)
- Notion AI, Superhuman AI, HuggingChat, Ramp Sheets AI, and 30+ others.

This research output does three things simultaneously: (1) establishes PromptArmor as the authoritative technical voice on AI security, (2) generates press coverage that drives enterprise inbound, and (3) produces the threat intelligence that makes the monitoring product valuable.

The platform assesses vendors across 26 risk vectors and provides continuous monitoring against an evolving threat landscape -- not a static checklist.

---

## 5. Market Opportunity

- Global cybersecurity market: $300B+ annually, growing ~15% per year.
- Third-party risk management (TPRM) software: $5-8B annually, growing rapidly.
- AI governance and compliance software: nascent but growing fast; no dominant player yet.
- Every Fortune 500 company has a vendor risk program. AI is now the fastest-growing attack surface in every vendor portfolio.

PromptArmor is effectively creating a new category: AI vendor risk management. Traditional TPRM vendors (OneTrust, ProcessUnity, Prevalent) are not equipped to assess LLM-specific risks. Cybersecurity vendors (CrowdStrike, Palo Alto) focus on endpoint and network, not AI application layer risks.

The addressable market is every enterprise security team that uses AI-enabled vendors -- which, by 2026, is effectively every enterprise. At $50K-$500K+ per enterprise customer annually, even 1,000 customers represents $50M-$500M ARR.

---

## 6. Business Model and Monetization

- **Free Trial:** Up to 5 AI applications assessed, 1 month of monitoring. Low-friction entry point for enterprise evaluation.
- **Enterprise:** Custom pricing, covering unlimited applications with API access, SSO, RBAC, dedicated research support, and 24-hour support SLA.

This is a classic enterprise SaaS motion: free tier for evaluation/proof-of-concept, enterprise contract for production deployment across the full vendor portfolio. Gross margins should be 70-85% for a software-first model.

The HubSpot case study is instructive: PromptArmor helped HubSpot achieve an organization-wide Claude deployment faster than expected by resolving the security evaluation bottleneck. This "deployment accelerator" positioning is high-value and differentiates PromptArmor from tools that only block or slow AI adoption.

---

## 7. Traction and Metrics

- **Customers:** Fortune 50 companies, top law firms, leading healthcare organizations (specific names not disclosed except HubSpot).
- **HubSpot case study:** Full published case study documenting PromptArmor's role in accelerating Claude deployment at HubSpot -- a strong enterprise reference.
- **Research output:** 40+ original vulnerability disclosures and threat intelligence reports covering major enterprise AI platforms.
- **Press coverage:** The Register, SC Media, The Information, with ongoing coverage tied to research releases.
- **YC W24 batch** with Garry Tan as group partner -- high-signal endorsement.

Specific ARR and customer count not disclosed -- typical for early-stage enterprise security companies.

---

## 8. Competitive Landscape

| Competitor | Positioning | Weakness vs. PromptArmor |
|---|---|---|
| OneTrust / ProcessUnity | Traditional TPRM | No LLM-specific threat intelligence; questionnaire-based |
| Wiz / Orca | Cloud security posture | Not focused on AI application layer |
| LLM Guard / Lakera | Input/output guardrails for AI apps | Developer-focused, not TPRM/security team workflow |
| Protect AI | ML security | Broader ML scope; less focused on vendor TPRM |
| HiddenLayer | Model security | Model-level, not vendor ecosystem monitoring |

PromptArmor occupies a unique position: it is the only company purpose-built for AI vendor risk management with original threat intelligence research as its primary moat. No competitor has anything close to PromptArmor's published research track record on AI-specific vulnerabilities.

---

## 9. Team

**Shankar Krishnan -- Co-Founder**
AI Security and Compliance background. Previously at Snappr, Observe, Tesla, Accenture. UC Berkeley Data Science and Economics.

**Vikram Jayanthi -- Co-Founder**
Infrastructure and security engineering at Google, Roblox, and Symantec. UC Berkeley Computer Science and Public Policy.

Assessment: A well-matched founding team. Vikram brings deep security engineering credibility (Google-scale infrastructure, Symantec security product experience) while Shankar covers the business, compliance, and GTM side. Both have Berkeley backgrounds that provide network access in the Bay Area enterprise tech ecosystem. The combination of security research output and enterprise GTM execution is critical -- and the case study evidence (HubSpot) suggests the enterprise motion is working.

---

## 10. Risks and Key Concerns

**Market education burden:** AI vendor risk management is a new category. Security teams understand network risk and endpoint risk; most do not yet have a budget line for "AI vendor risk." Creating budget where none exists is expensive and slow.

**Research team sustainability:** The research flywheel is PromptArmor's primary moat. Maintaining the pace of novel vulnerability disclosures as the AI surface evolves requires constant effort and competes with product development time.

**Vendor response:** As vendors (Microsoft, Anthropic, OpenAI, Atlassian) patch vulnerabilities, the risk landscape shifts. If vendors successfully eliminate the most critical AI security risks, the urgency of PromptArmor's value proposition may decrease.

**Enterprise sales cycle length:** Enterprise security procurement cycles are 3-12 months. Revenue ramp is slow and requires significant capital to fund the sales effort before deals close.

**AI security commoditization:** Every major TPRM vendor (OneTrust, ServiceNow) will eventually add AI risk assessment modules. PromptArmor needs to establish deep customer relationships and expand product scope before incumbents catch up.

**Team size and scale:** Small team executing on research, product, and enterprise sales simultaneously is a high-effort model. Growth requires careful prioritization.

---

## 11. Investment Thesis

PromptArmor is a well-positioned, credibly-differentiated company in a category that did not exist two years ago and is now urgent for every enterprise security team. The research flywheel is a genuine moat: the team's ability to discover, responsibly disclose, and publish novel AI vulnerability research creates organic inbound demand, press coverage, and market authority that competitors cannot easily replicate.

The HubSpot case study -- where PromptArmor helped accelerate (not block) an enterprise AI deployment -- is a masterful positioning move. In an environment where security teams are perceived as AI adoption blockers, positioning as an accelerator who manages risk without killing velocity is the highest-value proposition possible.

The bull case: PromptArmor becomes the mandatory due diligence layer for every enterprise AI vendor assessment -- the SOC 2 of the AI era. With 500+ Fortune 500 customers at $100K+ ARR each, this is a $50M+ ARR business within 5 years.

The bear case: budget cycles are slow, TPRM incumbents wake up, and the AI vulnerability landscape gets patched faster than new attack surfaces emerge.

**Verdict:** High-conviction seed/Series A investment. The research-driven GTM is differentiated and scalable in a way that most enterprise security startups cannot replicate. The key question is revenue velocity: how fast is enterprise conversion from research inbound, and what is the sales cycle length and deal size?

---

## 10 Questions for the Founders

1. **Revenue metrics:** What is current ARR, number of paying enterprise customers, average contract value, and YoY growth rate? How many of the Fortune 50 / law firm / healthcare customers are paying vs. pilot?

2. **Sales cycle:** What is the typical enterprise sales cycle from first contact to signed contract? How did you land HubSpot -- inbound from research, outbound, or warm introduction?

3. **Research capacity:** How do you allocate team time between vulnerability research, product development, and sales? Is the research team separate from the product team, and how do you sustain the pace of disclosures?

4. **Category creation:** When you speak to a CISO or VP of Security, do they have an existing budget line for AI vendor risk? Or are you creating a new budget category -- and if so, what does that sales conversation look like?

5. **Competitor response:** OneTrust and ServiceNow are actively building AI risk features into their platforms. What is your 18-month head start, and what will you have built by the time they release meaningful AI risk capabilities?

6. **Vendor relationships:** You have disclosed vulnerabilities against Anthropic, Microsoft, OpenAI, IBM, and others. How do these disclosures affect your relationships with those vendors as potential partners or integration targets?

7. **Free tier conversion:** Of the companies that use the free 5-application trial, what percentage convert to an enterprise contract? What does the conversion funnel look like?

8. **Enterprise expansion:** You mention Fortune 50, law firms, and healthcare. Which vertical is converting fastest, and which has the highest ACV? What is the beachhead vertical for the next 12 months?

9. **Product roadmap:** The early access / beta features program suggests a new product line in development. What is coming, and how does it expand the platform beyond vendor TPRM into other AI security use cases?

10. **M&A interest:** Have you had inbound acquisition interest from traditional TPRM vendors (OneTrust, Prevalent), cybersecurity platforms (Palo Alto, CrowdStrike), or GRC vendors (ServiceNow)? How do you think about the build vs. buy dynamic from the acquirer side?
