# Investment Memo: Denki

**Batch:** F25 | **Status:** Active | **Location:** London, United Kingdom | **Team Size:** 3
**Website:** https://denki.ai | **YC Profile:** https://www.ycombinator.com/companies/denki
**YC Group Partner:** Tom Blomfield (Monzo founder)

---

## 1. Executive Summary

Denki is building the full-stack AI financial audit firm -- a platform that automates internal auditing workflows (planning, control testing, evidence collection, documentation) for public companies and fintechs that must comply with SOX, SEC rules, and equivalent financial regulations. The company operates a 99% software / 1% services model, integrating with existing audit management systems (AuditBoard, Workiva) and ERPs rather than displacing them. Founded in 2025 by two siblings with backgrounds at McKinsey, Imperial College London, UCL (Explainable AI PhD), and MacroHive (acquired by BGC), Denki carries notable institutional credibility signals: YC F25 acceptance, Tom Blomfield (Monzo founder) as group partner, SOC2 badge, and advisory relationships with MIT, PwC, and McKinsey. The internal audit and SOX compliance market is underserved by software and heavily consultant-dependent, making it a high-value target for AI-driven disruption. At three people, Denki is at maximum early stage, but the problem is real, regulatory tailwinds are strong, and the founding team's depth in explainable AI is directly relevant to the compliance-critical nature of audit automation.

---

## 2. Company Overview

Denki automates the internal audit process for organizations subject to financial regulations. Internal audit teams at public companies must periodically test financial controls -- gathering evidence, running walkthroughs with process owners, documenting findings, and producing workpapers that demonstrate regulatory compliance to external auditors and regulators. This process is predominantly manual, consultant-heavy, and time-consuming despite being highly repetitive and structured.

Denki's AI agent layer performs the core audit work: collecting evidence from connected systems, running walkthrough interviews (structured conversations with control owners), executing control tests, and generating workpapers with full audit traces. The platform integrates with existing systems rather than replacing them, working inside AuditBoard, Workiva, and ERP environments where internal audit teams already operate.

The company focuses specifically on SOX (Sarbanes-Oxley) programs and related SEC regulations, with a stated focus on fintechs as the initial beachhead market.

---

## 3. Problem

Internal audit at public companies is one of the most expensive, time-consuming, and paradoxically under-digitized functions in finance:

**Evidence collection bottleneck:** Auditors must gather evidence (transaction records, approval logs, screenshots, email confirmations) from dozens of systems for each control test. A single SOX audit can require evidence collection across 200-500 controls, involving repeated manual requests to process owners.

**Repetitive and structured work:** Despite requiring expert judgment for exceptions, the majority of control tests follow identical patterns quarter after quarter -- the same walkthroughs, the same evidence requests, the same documentation templates. This structured repetition is precisely what AI automation handles well.

**Workpaper documentation is labor-intensive:** Auditors spend significant time writing workpapers that document their procedures, evidence reviewed, and conclusions -- primarily templated writing with structured inputs and high AI automation potential.

**Consultant dependency:** Most mid-size public companies use Big Four or regional accounting firm consultants for portions of their SOX program, at costs of 00K-M+ annually, yet a significant portion of the work is documentation and evidence collection that does not require senior audit judgment.

**Traceability requirements:** Every audit conclusion must be traceable to specific evidence. Maintaining this traceability manually is error-prone and creates regulatory risk.

---

## 4. Solution

Denki deploys AI agents that execute internal audit work with full traceability: (1) AI agents collect evidence automatically from connected systems (ERPs, approval workflows, email, HRIS), eliminating manual evidence request cycles; (2) AI conducts structured walkthrough interviews with control owners to document process narratives; (3) AI executes predefined test procedures against collected evidence and flags exceptions for human review; (4) every step is automatically documented with a full audit trail -- who did what, what evidence was reviewed, what conclusion was reached -- in the workpaper format required by relevant auditing standards; (5) all of this works within AuditBoard, Workiva, and ERPs, avoiding the system replacement that slows enterprise adoption. The "99% software, 1% services" positioning signals a scalable platform, not a technology-enabled consulting firm masquerading as SaaS.

---

## 5. Market Opportunity

**SOX compliance market:** Approximately 6,000 US-listed public companies are subject to SOX requirements. Annual SOX compliance cost averages -5M for companies with market caps under B and 0-50M+ for large enterprises. Total US SOX compliance spend is estimated at 5-25B annually.

**Global financial audit and compliance:** Equivalent regulations (UK ICOFR, EU requirements, ASEAN financial regulations) extend the TAM globally. PwC, Deloitte, KPMG, and EY collectively generate hundreds of billions in audit-adjacent services, a significant portion of which is documentation, evidence collection, and control testing that Denki targets.

**AI disruption potential:** Internal audit is almost entirely unautomated by software. AuditBoard and Workiva provide workflow management and documentation storage but do not automate the actual audit work. This creates a large AI automation opportunity with limited existing software competition.

**Initial fintech focus:** Fintechs are a compelling beachhead -- they are SOX-adjacent (if public or pre-IPO), have modern digital systems easier to integrate with, have technical cultures more receptive to AI tooling, and are growing rapidly into regulatory obligations.

---

## 6. Business Model

Denki's likely revenue model is B2B SaaS targeting internal audit teams at public companies and pre-IPO fintechs: annual subscription per audit program (fee for a complete SOX program supported by Denki agents, priced relative to the consultant hours displaced); per-control or per-test pricing (usage-based, tied to the volume of controls tested, walkthroughs conducted, or workpapers generated); and a platform fee plus implementation services for integration complexity. The economic case is strong: if Denki displaces even 20-30% of the consultant hours in a M SOX engagement, the ROI justification for a 00-300K annual subscription is straightforward. For fintechs approaching IPO that must build their first SOX program from scratch, Denki could serve as an alternative to hiring a large internal audit team.

---

## 7. Traction

Publicly visible signals: YC F25 acceptance with Tom Blomfield (Monzo founder) as group partner -- a partner with direct experience scaling a fintech through the regulatory journey Denki's customers face; SOC2 badge -- notable for a company this young, as SOC2 is a prerequisite for most enterprise security reviews; advisor logos from MIT, YC, PwC, and McKinsey on the website suggest advisory relationships with institutions directly relevant to audit and compliance buyers. The company was founded in 2025 and is in the F25 batch, placing it at the earliest possible stage. Revenue and customer information are not publicly disclosed. The product is likely in pilot or early customer validation.

---

## 8. Team

**Felipe Jin Li (Co-Founder):** Combines McKinsey experience (direct insight into internal audit consulting and financial compliance for large organizations) with a PhD in Explainable AI from University College London, plus prior experience leading design and mobile engineering at a GE-backed startup. The Explainable AI background is directly relevant to the core challenge of audit automation: AI outputs that must be traceable, interpretable, and auditable by external reviewers. In a regulatory context where "why did the AI reach this conclusion?" is a critical question, explainability is not an academic nicety but a product requirement. The McKinsey background provides understanding of how large companies run internal audit programs and the consulting economics being disrupted.

**David Jin Li (Co-Founder):** Computer Science from Imperial College London (one of the UK's top engineering programs) with experience as a financial research engineer at MacroHive (acquired by BGC Partners, a major financial markets firm). Ranked top 13 in the UK Informatics Olympiad as a competitive programmer. The financial markets engineering background provides understanding of financial data systems, and the competitive programming credential signals strong algorithmic problem-solving ability relevant to the structured data extraction and testing logic at the core of the product.

**Assessment:** The founding team is unusually well-credentialed for a 3-person company. The combination of McKinsey audit consulting knowledge (Felipe) and financial systems engineering (David) maps directly to the problem. The Explainable AI PhD is a genuine differentiator in a compliance context where AI interpretability is a regulatory necessity. Being co-founders who are siblings introduces both trust advantages (aligned incentives, no co-founder conflict risk) and concentration risk (limited diversity of perspective). The main gap is depth of enterprise sales experience for a product selling into corporate governance committees, Chief Audit Executives, and CFOs.

---

## 9. Competition

**Existing audit management software:** AuditBoard (~50M ARR+, acquired by Hg Capital, provides workflow and documentation infrastructure but does not automate audit execution -- Denki integrates with rather than competes with AuditBoard); Workiva (Nasdaq-listed, B+ market cap, cloud platform for financial reporting and audit documentation, similar position -- infrastructure, not automation); ServiceNow GRC (enterprise governance, risk, and compliance module, traditional, not AI-native).

**Emerging AI audit startups:** Auditoria.AI (AI for finance and accounts payable automation, some audit-adjacent features, not focused on SOX); Harvey AI (legal AI that could theoretically expand into compliance, different primary market today).

**Accounting firms as incumbents:** The Big Four (PwC, Deloitte, KPMG, EY) are the primary incumbents Denki disrupts. They are also investing in their own AI tools (KPMG's Clara, PwC's Aura) but these are proprietary tools for their own auditors, not external software sold to client companies.

**Differentiation:** Denki's position is unique -- it automates the execution of audit work rather than just managing audit workflows. No other software vendor claims to do this end-to-end with a full audit trace. The integration-first approach reduces friction and positions Denki as an automation layer for existing workflows.

---

## 10. Risks

1. **Regulatory acceptance of AI-generated audit evidence:** The critical question is whether external auditors (PCAOB-registered firms) and regulators (SEC, PCAOB) will accept AI-generated workpapers as satisfying SOX documentation requirements. If substantial human review remains mandatory, efficiency gains narrow and the price ceiling drops.
2. **Enterprise sales complexity:** Selling into corporate audit committees, Chief Audit Executives, and CFOs in regulated industries is one of the longest, most risk-averse procurement processes in enterprise software. A 3-person team will struggle to navigate legal reviews, IT security assessments, and compliance officer sign-offs across multiple prospects simultaneously.
3. **ERP and system integration complexity:** Automating evidence collection requires deep integration with ERP systems (SAP, Oracle, NetSuite), HRIS platforms, and approval workflow tools -- all with inconsistent APIs, access control policies, and data formats.
4. **AI hallucination in audit context:** An AI that fabricates evidence citations, misattributes control test results, or incorrectly concludes a control is effective when it is not could expose customers to regulatory sanction. The reliability bar in compliance contexts is significantly higher than in most AI applications.
5. **Incumbent counterplay:** AuditBoard and Workiva have strong incentives to add AI automation capabilities to their own platforms. If they move quickly, they could neutralize Denki's differentiation before it achieves scale.
6. **Team scale and bandwidth:** Three people building integrations with AuditBoard, Workiva, multiple ERPs, and running AI walkthrough interviews is an enormous scope for the current headcount.

---

## 11. Investment Thesis

**Bull case:** Internal audit is one of the largest, most expensive, and least-digitized functions in enterprise finance. The SOX compliance burden falls on thousands of public companies, generates billions in annual consulting fees, and is almost entirely executable through structured, repetitive procedures that AI handles well. The founders have direct domain knowledge (McKinsey audit consulting, Explainable AI PhD, financial systems engineering) and the technical depth to build reliable, auditable AI workflows. Tom Blomfield's involvement as YC group partner provides both fintech network access and credibility with compliance-sensitive buyers. If Denki can demonstrate that its AI-generated workpapers satisfy external auditor requirements -- the key validation milestone -- the displacement of Big Four consulting hours creates a very large revenue opportunity.

**Bear case:** The company is at maximum early-stage risk: 3 people, founded 2025, targeting the most compliance-sensitive and risk-averse enterprise segment possible. The fundamental validation question -- will external auditors and the PCAOB accept AI-generated audit evidence? -- remains unanswered. This is a long-cycle, high-barrier enterprise sale in a relationship-driven industry where the Big Four have incumbency advantages built over decades.

**Verdict:** Denki is a high-potential, high-risk seed stage bet. The problem is real and large; the founders are credible and domain-matched; the integration-first strategy is sound; Tom Blomfield's backing signals strong YC conviction. The investment depends on seeing evidence that AI-generated workpapers meet regulatory standards even in pilot, and that at least one paying or committed enterprise customer exists. Appropriate for a seed-stage investor with appetite for compliance/fintech AI and a long investment horizon.

---

## 10 Founder Questions

1. **Regulatory acceptance:** Have you had any conversations with external auditors (PCAOB-registered firms) or directly with the SEC/PCAOB about whether AI-generated workpapers can satisfy SOX documentation standards? What were the results of those conversations?

2. **Paying customers:** Do you have any paying customers or signed LOIs? If so, what type of organization (public company, pre-IPO fintech, private equity portfolio company) and what is the nature of the engagement?

3. **Explainability architecture:** You have a PhD in Explainable AI -- how does that specifically manifest in the product? Walk us through what the audit trace looks like for a control test, and how an external auditor would verify the AI's conclusion.

4. **ERP integration scope:** Which ERP and source systems are you integrated with today? For a customer running SAP with Oracle HRIS and Salesforce CRM, how long does the integration take and what access requirements do you need from their IT team?

5. **AuditBoard and Workiva relationship:** Are AuditBoard and Workiva aware of Denki? Do they see you as a partner, a competitive threat, or are you operating below their radar? Would you expect them to build competitive automation features?

6. **Tom Blomfield's involvement:** How specifically is Tom helping -- network introductions to fintech customers, advice on scaling a compliance-heavy fintech product, or something else?

7. **SOX program automation scope:** In a typical customer's SOX program, what percentage of controls do you believe Denki can fully automate today vs. what requires human auditor judgment? What is the roadmap to expanding that percentage?

8. **Big Four relationship:** Do any Big Four firms know about Denki? Given that you are disrupting their SOX consulting fees, how do you expect them to respond -- as potential customers who use Denki to automate their own client work, as potential partners, or as adversaries who steer clients away?

9. **McKinsey experience:** Having worked at McKinsey, you have seen internal audit programs from the consulting side. Walk us through the specific audit workflow you found most painfully manual and most directly automatable, and confirm that your product addresses that exact workflow today.

10. **Revenue model and pricing:** What is your pricing model, and how did you arrive at it? Have customers indicated what they would pay for a fully automated SOX program, and how does that compare to what they currently spend on consulting and internal audit headcount?
