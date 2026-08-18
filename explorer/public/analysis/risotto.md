# Investment Memo: Risotto

**Batch:** YC Winter 2024 (W24)
**Stage:** Seed / Early Series A
**Founded:** 2023
**Team Size:** 3
**Location:** San Francisco, CA
**Website:** tryrisotto.com
**Tagline:** Risotto auto-solves IT support requests using AI
**Certifications:** SOC 2 Type 2, HIPAA

---

## 1. Industry Reality and Underlying Pain

IT teams at mid-market companies -- typically 200 to 5,000 employees -- are caught in a structural trap. They receive the same categories of support requests repeatedly: password resets, software access grants, device provisioning, onboarding, policy questions, tool access, Slack channel creation. These requests are low-complexity but high-volume, and they consume the majority of an IT team's working hours. Meanwhile, the work the IT team actually wants to do -- infrastructure projects, security improvements, automation initiatives, vendor management -- gets deferred because the ticket queue never empties.

The standard response to this problem has been a ticketing system. Jira Service Management, ServiceNow, Zendesk, and Freshservice are all designed to organize inbound requests, route them to the right person, and create a record of resolution. But none of them resolve the ticket. They organize the work of human resolution; they do not substitute for it. An IT team using ServiceNow still processes every request manually -- the ticket is just better tracked while the human answers it.

The second layer of the problem is identity and access management (IAM). Every software access request requires a human approval step: someone must verify that the requester has a legitimate business need, check whether they already have access, route the request to a manager for sign-off, provision the access in the identity provider (Okta, Google Groups, Active Directory), and log the action for audit purposes. At most mid-market companies, this approval workflow is fragmented -- requests arrive by email, Slack message, or ticket, are tracked inconsistently, and create audit gaps that surface painfully during SOC 2 or compliance reviews. The access is often provisioned as "birthright" (everyone gets access to everything by role) rather than "just-in-time" (access is granted only when needed and expires automatically), creating unnecessary security exposure.

The combination of a permanently backlogged ticket queue and a broken access management workflow is the day-to-day reality for most IT leads at mid-market companies.

---

## 2. Why This Problem Deserves a Company Now

**LLM capability has crossed the threshold for practical IT ticket resolution.** Before 2023, chatbot-based IT support automation was limited to FAQ deflection with keyword matching -- if a question did not match a template, the bot failed. LLMs can now understand context, handle multi-step troubleshooting dialogues, resolve requests end-to-end across connected systems, and escalate intelligently when a request exceeds automated resolution capacity. The technology gap that made IT automation impractical has closed.

**Slack and Teams have become the de facto operating layer.** Employees already communicate in Slack. Forcing them to switch to a separate ITSM portal to submit a request is friction that reduces compliance and increases shadow IT workarounds. The ChatOps model -- resolving requests in the same interface where employees already work -- is both more convenient for employees and enables the AI to read the full conversational context of a request rather than processing a stripped-down form submission.

**SOC 2 and compliance requirements are driving demand for audit-ready access logs.** As mid-market companies mature their security posture to pass SOC 2 audits, investor due diligence, or enterprise customer requirements, they discover that their informal access provisioning history is inadequate. The need for structured, logged, time-bounded access management is growing, and an ITSM that embeds IGA (Identity Governance and Administration) into the helpdesk workflow addresses both the operational and compliance needs simultaneously.

---

## 3. What Customers Did Before

Before Risotto, a mid-market IT team managed the ticket queue through a combination of:

- **ITSM platform (Jira, ServiceNow, Freshservice, Zendesk):** Organized tickets and provided SLA tracking, but did not automate resolution. Every ticket still required human response.
- **Slack direct messages:** Employees bypassed the ticketing system and messaged IT directly, creating untracked requests that fell through the cracks and generated no audit trail.
- **Email threads:** Access requests came in via email, were approved informally, and were provisioned with no log of the approval chain -- a compliance nightmare.
- **Manual knowledge base:** Confluence or Notion pages attempted to document common answers, but employees did not search them proactively, and the pages became outdated as software changed.
- **Periodic access reviews:** Manual spreadsheet exercises conducted quarterly or annually to understand who had access to what -- labor-intensive, incomplete, and always out of date.

The result: IT leads spending the majority of their time on repeatable tier 1 work, no audit-ready access records, and knowledge that existed in people's heads rather than structured systems.

---

## 4. Product Mechanics

Risotto is an AI-native ITSM platform built as a ChatOps interface in Slack (with email and Google Workspace support), combining ticket automation, knowledge management, and identity governance in a single system:

**Tier 1 Ticket Automation:** Risotto's AI agent understands the full conversational context of a request, not just keywords. It handles multi-step troubleshooting, queries connected knowledge sources, and resolves requests end-to-end without routing to a human. Up to 60% of tier 1 tickets auto-resolved. Escalates to human IT when the request exceeds automated resolution capacity.

**Knowledge Management:** Ingests existing knowledge bases (Notion, Confluence, Google Drive, Slack threads) and makes them queryable in natural language. Automatically converts resolved tickets into knowledge articles, keeping the knowledge base current without manual curation. Can reference third-party documentation (Apple, Google, Microsoft) for device and platform questions.

**Identity and Access Management (IGA Automation):** The differentiating capability. Employees request software access via Slack message. Risotto triggers a configured approval workflow (manager sign-off, conditional rules, time limits), provisions access through the IAM tool (Okta, Google Groups, Active Directory), and logs the full approval chain for audit purposes. Supports RBAC (role-based access control), time-based access (automatic expiration), and fallback flows when approvers are unavailable. Moves companies from birthright access to just-in-time provisioning embedded in the helpdesk.

**Multi-Department Routing:** Extends beyond IT to handle HR (PTO, onboarding, policy questions), Legal (sensitive query routing with tracking), Finance (reimbursements, budget access), Engineering (escalation to on-call teams), and Security (compliance questions, time-bound access enforcement). Routes requests to the right department automatically based on intent, not keywords.

**Runbooks (No-Code Workflow Automation):** Operators define multi-step operational workflows in plain English. Risotto executes the workflow automatically, including MDM integrations for device provisioning.

**Integrations:** Jira, Freshservice, ServiceNow, Zendesk (ticketing); Okta, Google Groups, Active Directory (IAM); Confluence, Notion, Google Drive, Slack (knowledge); MDM platforms.

---

## 5. Key Wedge and Differentiation

The key wedge is the combination of helpdesk ticket automation with embedded IGA -- two capabilities that legacy ITSM vendors have never integrated. Jira Service Management can track access requests as tickets; it cannot provision or log them through Okta. Okta can manage identities; it cannot answer an IT support question or build a knowledge base from resolved tickets. Risotto does both in one ChatOps interface.

This integration matters because access requests are the most frequent category of IT ticket at mid-market companies, and the access management audit trail is the most common compliance gap. Solving both problems in the same product eliminates the need to coordinate between an ITSM tool and a separate IAM governance platform -- a coordination overhead that most companies manage through manual process or do not manage at all.

The Slack-native delivery is also a genuine wedge in the mid-market segment: it eliminates the employee friction of switching to a separate portal, requires no new training, and gives the AI agent access to the full conversational context of the organization rather than stripped-down form submissions.

The SOC 2 Type 2 and HIPAA certifications signal enterprise readiness and de-risk procurement conversations at companies in regulated industries (healthcare, finance). Customers visible in site imagery (Instacart, Superhuman, Docker) suggest real enterprise deployments.

---

## 6. Customer Profile

**Primary customer:** IT leads and IT managers at mid-market companies (200-5,000 employees) that use Slack as their primary communication platform, have an existing ticketing system generating more tickets than the team can handle efficiently, and are feeling compliance pressure from SOC 2, HIPAA, or enterprise customer audits.

**Ideal customer characteristics:**
- IT team of 2-10 people managing support for 200-2,000 employees
- Currently using Slack for team communication
- Ticket volume generating a backlog that delays non-tier-1 projects
- Access management handled informally (email, Slack DMs) with no audit trail
- Approaching a SOC 2 audit or enterprise customer due diligence that requires evidence of access controls

**Secondary buyer:** HR, Legal, Finance, and Security department heads who benefit from the multi-department routing capabilities once Risotto is in production.

Customers like Hazel Health (healthcare IT), Instacart (consumer tech), Superhuman (SaaS), and Docker (developer tools) are emblematic of the profile: mid-market to growth-stage tech companies with enough employees that manual IT is a bottleneck but not yet large enough to have built custom internal tooling.

---

## 7. Business Model and Pricing

Risotto's pricing is not publicly detailed, but the product profile and customer segment suggest a per-seat or per-user SaaS model, likely priced on the number of employees served rather than the number of IT seats. Comparable ITSM tools in this segment (Freshservice, Jira Service Management) price between $20-$100 per agent per month; AI-native ITSM vendors typically price higher per end user given the automation value delivered.

A plausible structure: tiered pricing based on employee count, with add-on pricing for advanced IGA automation (Okta integration, time-based access, RBAC configuration) and enterprise features (HIPAA compliance, dedicated support, SSO). The multi-department expansion capability is a natural upsell once IT is won -- convincing HR, Legal, and Finance to route their support through the same system increases seat count and deepens platform stickiness.

Free 30-day pilots are a low-friction enterprise trial mechanism consistent with the segment -- IT leads can validate automation rates on their actual ticket history before committing.

---

## 8. Competitive Landscape

**Moveworks:** The most well-funded direct competitor ($315M raised). AI-native enterprise IT automation with a similar ChatOps model. Targets larger enterprises (5,000+ employees) and prices accordingly. Does not have Risotto's focus on IGA/access management. Moveworks's scale and market position are a risk if they move down-market aggressively.

**Aisera:** AI service management platform with broad ITSM and HR automation capabilities. Competes in mid-market and enterprise. Less focused on the Slack-native / ChatOps delivery model.

**Atlassian (Jira Service Management):** The incumbent ITSM for mid-market tech companies. Adding AI features (Atlassian Intelligence) but not natively architected for the ChatOps model. Does not integrate IAM automation. Customers deeply invested in the Atlassian ecosystem may be sticky.

**ServiceNow:** Enterprise ITSM with recent AI investments. Upper market (10,000+ employees). Not competing for Risotto's current customer segment but represents the enterprise ceiling that Risotto could grow into.

**Freshservice:** Mid-market ITSM with AI feature development. Similar customer segment to Risotto. A direct competitive threat in ticketing and knowledge management, but without IGA integration.

**Intercom / Zendesk AI:** Customer support tools adding internal ITSM capabilities. Primary focus is external customer support, not employee IT helpdesk.

The IGA gap is Risotto's clearest moat relative to all of the above -- no incumbent ITSM platform has embedded just-in-time access provisioning into the helpdesk flow in the way Risotto has.

---

## 9. Expansion Path

**Enterprise upmarket:** Larger companies (5,000+ employees) have more acute IT automation needs and higher ACV potential. SOC 2 Type 2 and HIPAA compliance are the required credentials to enter this segment, which Risotto has achieved.

**Multi-department expansion:** The platform already supports HR, Legal, Finance, Engineering, and Security routing. Converting IT-deployed customers into company-wide help desk deployments multiplies seat count and deepens switching costs -- the product becomes the operating layer for all internal support, not just IT.

**IGA depth:** The access management capability is currently focused on provisioning and approval workflows. Expanding to access review automation (continuous monitoring of who has access to what, flagging excessive permissions, automating periodic access review campaigns) would address the full IGA lifecycle and compete more directly with dedicated IGA vendors (SailPoint, Saviynt) at a fraction of the implementation complexity.

**MDM integration depth:** Device provisioning, remote device management, and security policy enforcement are adjacent to IT helpdesk workflows. Deeper MDM integration (JAMF, Intune, Kandji) would allow Risotto to handle device lifecycle requests end-to-end.

**International:** The Slack-native model is platform-portable internationally. Mid-market tech companies in Europe and Canada face identical IT automation challenges with the same Slack infrastructure.

---

## 10. What Is Missing from Public Data

- ARR and revenue growth are not disclosed; the company is early-stage with a 3-person team despite W24 batch timing suggesting 18+ months in market
- Customer count, average ACV, and net revenue retention are unknown; the metrics cited (60% automation, 55% SLA reduction) are product performance metrics, not business metrics
- Whether the 3-person team size reflects a capital-efficient model or a constraint on growth pace is unclear
- The depth and reliability of the IGA automation -- specifically how Risotto handles edge cases in Okta provisioning workflows, group inheritance, and access expiration -- is not detailed publicly
- Competitive win rate against Moveworks and Freshservice in active sales cycles is unknown
- How frequently customers expand Risotto from IT-only to multi-department is not indicated

---

## 11. Founder Interview Questions

1. You claim 60% of tier 1 tickets are auto-resolved. For a customer like Hazel Health or Docker, what does that number look like in practice after three months in production? What are the categories of tickets that auto-resolve most reliably, and what categories still require human intervention?

2. The IGA automation is the most differentiated capability -- embedding just-in-time access provisioning into the helpdesk flow. Walk me through a complete access request: from employee Slack message to manager approval to Okta provisioning to audit log entry. What breaks, and how often does a provisioning action fail or require manual intervention?

3. You are a three-person team at W24, which means you have been in market for 18+ months. What is your current ARR? What has limited growth -- is it sales capacity, product completeness, or customer acquisition friction?

4. Moveworks has raised $315M and targets enterprises. Are you encountering them in your sales cycles? What is your win rate against them, and what does a customer choose Risotto over Moveworks for?

5. Multi-department expansion -- IT, HR, Legal, Finance, Security all in one helpdesk -- is part of the pitch. For customers who have been using Risotto for more than six months, what percentage have actually activated Risotto for a second department? What does that expansion motion look like in practice?

6. The co-founder team has strong pedigree: Alex Confer from HelloSign/Dropbox/Gusto, Chris Paul from HelloSign/Square/interviewing.io. How does the founding team split the work -- who owns product, who owns engineering, who owns customer success and sales?

7. SOC 2 Type 2 and HIPAA compliance are achieved. These open enterprise healthcare customers specifically. Are you actively selling into healthcare IT, and what does a deal in that vertical look like?

8. Access management is increasingly a security product, not just an IT operations product. Are you positioning Risotto to CISOs and security teams, or is the buyer always the IT lead? What happens in your sales cycle when security reviews Risotto?

9. The Runbooks feature allows no-code workflow automation in plain English. How does this compare to what a mid-market company could build in n8n, Zapier, or Workato, and what is the customer's perspective on choosing Risotto Runbooks over a general-purpose automation tool?

10. The business is designed for growth -- free pilots, multi-department expansion, enterprise certifications. What does the path to profitability look like for a 3-person team, and are you optimizing for capital efficiency or for growth rate in the current fundraising environment?
