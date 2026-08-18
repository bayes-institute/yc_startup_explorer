# Investment Memo: TectoAI (Tecto)

**Batch:** S25 (Summer 2025) | **Founded:** 2025 | **Status:** Active | **Team:** 2 | **Location:** San Francisco
**YC Group Partner:** Tyler Bosmeny

---

## 1. Industry Reality and Underlying Pain

Enterprises are deploying AI agents at a pace that has outrun their ability to govern them. A company that adopted GitHub Copilot, deployed a customer service chatbot, enabled ChatGPT for employee use, and experimented with an internal document AI now has four distinct AI systems handling sensitive data, interacting with customers, and making consequential decisions -- with no unified visibility into what those systems are doing, whether they are performing as intended, or whether they are compliant with emerging regulations.

The problem has two layers. The first is visibility: most organizations have limited awareness of which AI tools are in use, let alone how they are performing. Employees use consumer AI tools (ChatGPT, Claude, Gemini) for work tasks without authorization, creating "shadow AI" analogous to shadow IT. The second is governance: even when AI tools are officially sanctioned, organizations lack the infrastructure to enforce policies, monitor behavior over time, and demonstrate compliance to regulators or auditors.

Regulated industries face a particularly acute version of this problem. Law firms, financial services, healthcare organizations, and government contractors handle data that is subject to professional secrecy obligations, privacy regulations (HIPAA, GDPR, CCPA), and sector-specific rules (SEC, FINRA). These organizations cannot simply deploy AI tools and assume good outcomes -- they need to verify, document, and demonstrate that their AI deployment is compliant. Tecto's positioning squarely addresses this constituency.

---

## 2. Why This Problem Deserves a Company Now

The governance gap is widening, not narrowing. Three dynamics are converging to make AI governance a critical enterprise need in 2025:

**Regulatory pressure is intensifying.** The EU AI Act took effect in stages through 2024-2025, imposing specific obligations on high-risk AI applications. U.S. federal agencies have issued guidance on AI in financial services, healthcare, and government contracting. State-level AI privacy laws are proliferating. The cost of non-compliance is shifting from theoretical to concrete.

**Agentic AI is qualitatively different from prior AI tools.** Copilot-style autocomplete tools assist humans but do not act autonomously. Agentic AI systems take actions -- sending emails, making purchases, updating records, accessing external systems. An agent that behaves incorrectly does not just produce a wrong answer; it can take a wrong action with real-world consequences. The governance requirements for autonomous action are substantially more demanding than for assistive tools.

**Enterprise procurement is becoming the bottleneck.** As AI adoption accelerates, the constraint is no longer building AI tools -- it is clearing security, privacy, and compliance review to deploy them. Organizations that can accelerate that review process with a governance layer gain a competitive advantage in AI adoption speed. Tecto's framing of "speed defines market leaders" captures this dynamic.

---

## 3. What Customers Did Before

Prior to purpose-built AI governance platforms, organizations addressed this problem through:

- **Manual IT policy enforcement:** Email-based approval processes for new software, periodic audits of tool usage, and trust in employees to self-report. Insufficient for the velocity of AI adoption.
- **DLP (Data Loss Prevention) tools:** Existing DLP solutions from Symantec, Forcepoint, or Microsoft Defender can flag sensitive data leaving the organization but are not designed to understand the semantic context of AI interactions or the behavioral patterns of AI agents.
- **Enterprise browser controls:** Blocking access to consumer AI tools at the network level. Blunt instrument that prevents adoption entirely rather than enabling governed adoption.
- **Vendor compliance questionnaires:** The standard enterprise procurement process of requesting SOC 2 reports and vendor security questionnaires -- useful for point-in-time validation but unable to provide continuous monitoring of agent behavior post-deployment.
- **Internal AI governance committees:** Large organizations stood up internal working groups to review AI deployments. High overhead, slow, and unable to scale with the pace of AI adoption.

None of these approaches provide the continuous, real-time, policy-enforcing governance layer that agentic AI deployment requires.

---

## 4. Product Mechanics

Tecto operates as a platform with several core capabilities:

**Tecto Detector:** Discovery and visibility layer that identifies AI tools in use across the organization -- including unsanctioned "shadow AI" tools that employees are using without approval. This addresses the awareness gap: you cannot govern what you cannot see.

**Policy Enforcement:** The ability to define and enforce policies on AI tool usage -- which tools are approved, which data categories can be processed by which tools, what actions agents are permitted to take. This is the governance layer that translates organizational policy into technical controls.

**Continuous Monitoring:** Post-deployment behavioral monitoring of AI agents to detect drift, anomalies, or policy violations. This is qualitatively different from point-in-time vendor audits -- it provides a live feed of agent behavior.

**Compliance and Audit Trail:** Documentation generation for regulators, auditors, and internal governance processes. For regulated industries, the ability to demonstrate that AI deployment is compliant is as important as the compliance itself.

**Data Privacy and Local Control:** Tecto emphasizes local data processing and privacy controls, with commitments not to use customer data for model training. For regulated industries, data residency and local processing requirements often make cloud-first governance tools non-starters -- Tecto's local control positioning addresses this.

The "HR system for AI agents" framing from the YC launch is evocative: just as an HR system governs the lifecycle of human employees (hiring, onboarding, performance management, compliance), Tecto governs the lifecycle of AI agents (discovery, onboarding, monitoring, compliance).

---

## 5. Key Wedge and Differentiation

**Regulated industry focus as a beachhead.** Most AI governance tools are designed for general enterprise use. Tecto's specific focus on regulated industries -- law firms, financial services, healthcare, government -- is a deliberate narrowing that creates sharper product-market fit. These buyers have explicit regulatory obligations and clear consequences for non-compliance. They are willing to pay for governance infrastructure that general enterprises treat as optional.

**The shadow AI discovery problem.** Most governance conversations assume the organization knows what AI is in use. Tecto's Detector module addresses the prior problem: discovering what tools employees are actually using before governance can even begin. This is the entry point for customer conversations -- "you probably don't know what AI your people are using" -- and it creates immediate, visible value before the longer-term governance value accrues.

**Founder background in regulated AI deployment.** CEO Niosha Afsharikia has 10+ years deploying AI in highly regulated environments, including U.S. government contexts. This is not common in AI governance -- most founders come from either pure engineering or compliance backgrounds, rarely both. The CTO, Roksana Baleshzar, spent 6+ years at Google deploying ML at scale in Gmail, with specific experience in data sensitivity and edge-case failure modes. Together, they have a credibility profile that matters in enterprise sales to regulated industries.

**Clearing-grade security claims.** The Tecto website references "Clearing-Grade Security for AI Governance" -- suggesting the product is designed to meet the stringent security standards of clearing organizations (financial industry back-office infrastructure). This is a very specific technical and compliance claim that, if substantiated, positions Tecto for highly regulated financial services accounts.

---

## 6. Customer Profile

**Primary customer:** Compliance, risk, or legal function at a regulated enterprise -- specifically:
- Law firms (50+ attorneys) adopting AI tools and facing bar association guidance on client confidentiality
- Financial services firms (asset managers, broker-dealers, banks) navigating SEC/FINRA guidance on AI use
- Healthcare organizations subject to HIPAA deploying AI in clinical or administrative workflows
- Government contractors with data handling obligations under FISMA or CMMC

**Secondary customer:** CIO or CISO at a mid-market company that has had a near-miss with a shadow AI incident and wants proactive governance infrastructure before the next audit.

**Buying trigger:** A regulatory inquiry, an audit finding, or a high-profile AI incident at a peer company typically precipitates the buying conversation. Tecto's sales motion likely involves education about regulatory developments as much as pure product demonstration.

The blog content about "AI Stack for Legal Professionals" confirms law firms as the initial beachhead vertical -- a logical choice given the combination of regulatory pressure (bar ethics rules on confidentiality), high AI adoption interest (efficiency pressure in legal work), and willingness to pay for compliance infrastructure.

---

## 7. Business Model and Pricing

Pricing was not publicly disclosed. For enterprise governance software in regulated industries, pricing typically follows one of two models:

- **Seat-based or agent-based:** Pricing per monitored AI agent or per employee covered by the governance platform
- **Usage-based or data-volume-based:** Pricing tied to the volume of AI interactions monitored or the number of policy enforcement events processed

Given the regulated industry focus, enterprise contract sizes are likely large ($50K-$500K+ ACV) with multi-year terms. The small team size (2 people) and S25 vintage suggest the company is pre-revenue or very early revenue -- the focus is on initial customer validation rather than scale.

---

## 8. Competitive Landscape

**AI governance point solutions:** Credo AI, Monitaur, Arthur AI. These focus on ML model governance (bias, drift, explainability for predictive models) rather than the agentic AI governance problem. The product fit for enterprise AI agents is limited.

**IT security and compliance platforms:** Wiz, Orca Security, Lacework address cloud security and compliance but are not designed for AI-specific governance requirements. They could extend into AI governance but would face the product-specificity disadvantage.

**DLP and data security tools:** Microsoft Purview, Forcepoint, Symantec DLP. These address data exfiltration but not AI behavioral governance. Microsoft's position is ambiguous -- they provide both AI tools (Copilot) and governance infrastructure (Purview), creating potential conflict of interest in governance recommendations.

**Enterprise AI platforms with built-in governance:** ServiceNow, SAP, Salesforce all have AI deployment with some governance features built in. For organizations using a single-vendor AI stack, built-in governance may be sufficient -- but most enterprises use multiple AI vendors, creating the need for a neutral governance layer.

**New entrants:** The AI governance category is nascent enough that well-funded new entrants could emerge rapidly. Tecto's first-mover advantage in regulated industries is real but not permanent.

---

## 9. Expansion Path

**Near-term (0-18 months):** Land initial paying customers in law firms. The "AI Stack for Legal Professionals" content suggests active pipeline in this vertical. Law firms are relatively small (compared to banks or hospitals), can make procurement decisions faster, and have clear and specific pain around client confidentiality and bar ethics obligations.

**Medium-term (18-36 months):** Expand within regulated industries -- move from law to financial services to healthcare. Each vertical requires vertical-specific compliance knowledge (bar rules vs. SEC guidance vs. HIPAA), but the core platform is common.

**Long-term:** As the number of AI agents per enterprise grows -- moving from dozens to hundreds to thousands -- the complexity of governance scales nonlinearly. Tecto's platform becomes more valuable, not less, as AI deployment scales. The endgame is becoming the "HRMS for AI agents" -- the system of record for how organizations manage their AI workforce, analogous to how Workday or BambooHR is the system of record for human workforce management.

**Platform expansion:** As AI agents develop the ability to interact with each other (multi-agent systems), governance of agent-to-agent interactions becomes a new problem surface that Tecto is well-positioned to address.

---

## 10. What Is Missing from Public Data

- **Customer traction:** No revenue figures, customer count, or named customers are publicly available. At S25 vintage, the company is likely in early pilot or initial paying customer stage.
- **Technical architecture of the Detector:** How does Tecto detect shadow AI usage? Browser extension? Network-level monitoring? API integration with identity providers? The technical approach has significant implications for deployment friction and coverage.
- **Specific regulatory coverage:** Which specific regulations does Tecto's compliance documentation address? EU AI Act, SEC AI guidance, HIPAA, CCPA? The specificity of coverage determines enterprise buyer confidence.
- **"Clearing-grade security" claim:** This is a specific and meaningful claim for financial services buyers. What does it mean in practice, and has it been independently validated?
- **Competitive differentiation from Microsoft Purview:** For organizations already in the Microsoft ecosystem, Microsoft's governance tools are the default alternative. What is Tecto's specific advantage over Purview for AI governance?
- **Afsharikia's prior AI governance work:** The CEO claims 10+ years in regulated AI deployments including U.S. government work. Understanding the specific prior work and relationships would clarify both the domain credibility and the potential customer pipeline from prior networks.

---

## 11. Founder Interview Questions

1. You are at 2 people with an S25 vintage -- do you have any paying customers yet, and if so, describe the first three: who they are, what they are using Tecto for, and what they are paying?

2. The Tecto Detector identifies shadow AI usage -- technically, how does it work? Is it a browser extension, network-level traffic analysis, identity provider integration, or something else? What is the deployment friction for a customer to get it running?

3. You frame Tecto as "the HR system for AI agents" -- but most enterprises have neither a headcount nor a deployment inventory for AI agents. How do you navigate the governance conversation when the customer's first problem is not governance but discovery of what AI they even have?

4. Niosha, you have spent 10+ years deploying AI in highly regulated environments including U.S. government -- which of those organizations are prospects or early design partners for Tecto, and what have you learned about what regulated organizations actually need from AI governance that is not obvious from the outside?

5. Microsoft is both a major AI vendor (Copilot) and a governance tool vendor (Purview). For organizations in the Microsoft ecosystem, what is your specific argument for Tecto over simply using Purview to govern AI tool usage?

6. Your "clearing-grade security" language suggests positioning for financial services. What does that mean technically -- what certifications, data residency commitments, or audit processes does that entail, and have any clearing organizations or regulated financial firms validated that claim?

7. The EU AI Act, SEC guidance on AI, and state-level AI laws are all moving fast. How does Tecto's compliance framework stay current with regulatory developments? Who on the team tracks regulatory change, and what is your process for updating the platform as rules evolve?

8. Your blog covers agentic software development (IDE integrations vs. CLI agents) -- this is a technical topic unrelated to your core AI governance product. Who is your target reader for that content, and what does it tell us about how you are thinking about your own product and the market?

9. What does your go-to-market motion look like for law firms specifically? Are you going direct, through bar association channels, through legal tech distributors, or through partnerships with practice management software vendors?

10. In 18 months, what does success look like for Tecto -- in terms of customer count, revenue, and the key product milestones you will have hit? What would it take for you to conclude that the AI governance market is real enough to raise a Series A?
