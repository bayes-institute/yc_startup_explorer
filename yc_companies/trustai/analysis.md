# TrustAI — Investment Memo

**Batch:** S26 | **Stage:** Pre-seed / YC | **Location:** San Francisco, CA | **Team:** 3 | **Website:** trytrust.ai

---

## 1. Industry Reality and Underlying Pain

As AI agents move from isolated chatbots into autonomous systems with access to sensitive data, financial records, customer databases, healthcare records, and critical business processes, the risk profile changes categorically. A hallucinating chatbot produces an embarrassing response. An agentic system with access to a CRM, ERP, or financial system that hallucinates, misroutes permissions, or is successfully prompt-injected can delete records, exfiltrate data, send fraudulent communications, or take unauthorized financial actions — at machine speed and at scale.

The current state of AI agent testing is inadequate. Most development teams rely on human testers running ad-hoc scenarios, basic prompt testing frameworks designed for static LLM outputs rather than dynamic multi-step agent behavior, and internal security reviews that lack the adversarial sophistication needed to surface agent-specific vulnerabilities. The result is that agents interacting with sensitive systems are being deployed in production without systematic evidence of their behavior under adversarial conditions, edge cases, or at scale.

Regulated industries — financial services, healthcare, insurance, government — face an additional layer of pressure. Emerging AI governance regulations (EU AI Act, SEC AI disclosures, DORA in financial services, evolving HIPAA guidance for AI) require demonstrable evidence that AI systems interacting with sensitive data have been tested, monitored, and validated. Compliance teams are being asked to sign off on AI agents they have no rigorous methodology to evaluate.

The six domains TrustAI evaluates — Data Privacy, Hallucinations, Permission Compliance, Robustness at Scale, Accountability, and Security — map precisely to the failure modes that matter most when agents touch critical systems.

---

## 2. Why This Problem Deserves a Company Now

The convergence of three trends makes this a company-defining moment. First, enterprise AI agent deployment is accelerating in 2025–2026 — every major software vendor is shipping agentic features, and enterprises are embedding agents into workflows that interact with sensitive systems. The agent-on-sensitive-system configuration that creates the risk is becoming the norm, not the exception.

Second, regulatory pressure on AI governance is intensifying globally. The EU AI Act classifies certain AI systems as high-risk and requires conformity assessments before deployment. US financial regulators are scrutinizing AI systems in trading, credit underwriting, and customer communications. Healthcare regulators are beginning to address AI diagnostic and clinical decision support tools. The compliance requirement for demonstrable AI safety testing is not theoretical — it is arriving in regulatory frameworks in real time.

Third, the adversarial AI security category is nascent but growing rapidly. Prompt injection, jailbreaking, data exfiltration via agent tool calls, and permission escalation attacks are well-documented attack vectors with no standardized defense or testing methodology. The first company to build a rigorous, repeatable testing methodology and tool set for AI agents on sensitive systems occupies a strategically important position as this category matures.

---

## 3. What Customers Did Before

Security and compliance teams at organizations deploying AI agents on sensitive systems had no purpose-built tools for AI agent testing. The improvised approaches included:

**Manual red-teaming:** Internal security teams with prompt engineering skills attempting to adversarially probe agent behavior — limited by the creativity of a small team, non-systematic, non-reproducible, and not designed to evaluate the full agentic workflow (multi-step actions, tool invocation, context accumulation).

**Existing application security tools:** SAST/DAST tools, penetration testing frameworks, and web application security scanners that were not designed for LLM-based systems and miss agent-specific attack surfaces entirely.

**Model provider safety filters:** Content moderation and safety guardrails provided by model vendors (OpenAI, Anthropic content policies, RLHF alignment). These address model-level safety but not application-level agent behavior, permission compliance, or adversarial manipulation of the full agent workflow.

**Internal policy checklists:** Governance teams created review checklists that asked qualitative questions about AI system design but lacked the quantitative, adversarial evidence that rigorous compliance requires.

The result: enterprise AI agents were deployed with good-faith belief but without rigorous adversarial evidence of their behavior under stress.

---

## 4. Product Mechanics

TrustAI positions itself around continuous compliance and governance for AI agents, with evaluation across six domains:

**Data Privacy:** Testing whether agents leak, mishandle, or expose personally identifiable information or sensitive data. This includes scenarios where prompt injection or adversarial user input attempts to extract training data or system context.

**Hallucinations:** Systematic evaluation of agent factual accuracy and reliability, particularly in contexts where hallucinated outputs could drive harmful actions — incorrect financial figures, wrong medical information, fabricated legal citations.

**Permission Compliance:** Testing whether agents respect the access controls and permission boundaries they are configured with. Can an agent be manipulated into performing actions outside its authorized scope? Does it correctly refuse unauthorized tool calls?

**Robustness at Scale:** Evaluating agent behavior under high-volume or adversarially crafted loads — whether behavior degrades, becomes inconsistent, or introduces failures when operating at production scale.

**Accountability:** Testing whether agents produce adequate audit trails, attribution, and explainability for the actions they take — the evidentiary chain required for governance and incident response.

**Security:** Adversarial penetration testing specific to AI agent surfaces — prompt injection attacks, jailbreak attempts, tool call manipulation, context poisoning, and indirect prompt injection via external data sources.

The delivery model combines automated testing infrastructure with comprehensive pentests — suggesting a managed service component where TrustAI's team actively probes agents, identifies vulnerabilities, suggests mitigations, and produces a cost-vs-time efficiency analysis.

The adversarial evidence for every agent tagline suggests the output is structured, documentable evidence — the kind that compliance teams need to sign off on AI system deployments and that audit trails require.

The continuous framing is important: unlike a one-time penetration test, TrustAI implies ongoing monitoring that catches behavior drift as agents are updated, retrained, or as the systems they interact with change.

---

## 5. Key Wedge and Differentiation

The primary wedge is compliance-driven urgency. Regulated industry customers — banks, insurance companies, healthcare providers, government contractors — face externally imposed deadlines to demonstrate AI governance capability. TrustAI enters not as a nice-to-have security tool but as a compliance requirement enabler. This regulatory wedge creates urgency and willingness to pay that discretionary security tools often lack.

Differentiation from generic security tools: No existing security testing framework is designed for the specific attack surface of AI agents — multi-step action sequences, tool invocations, context accumulation, model-level vs. application-level behavior. TrustAI's six-domain framework represents an AI-agent-specific methodology that generic penetration testing or SAST/DAST tools cannot replicate.

Differentiation from model-level safety testing (Anthropic Red Team, OpenAI safety evaluations): These focus on the underlying model, not the deployed agent application. A model that passes all safety benchmarks can still be manipulated by an adversarial workflow at the application level. TrustAI tests the deployed system, not the model.

The continuous vs. one-time pentest model, if successfully delivered, creates recurring revenue and ongoing operational integration rather than a point-in-time engagement.

---

## 6. Customer Profile

**Primary Customer:** Enterprise security, compliance, or AI governance teams at organizations deploying AI agents on sensitive systems. Specifically:
- Financial services (banks, insurance, wealth management) with agents accessing financial data, customer records, or executing transactions
- Healthcare organizations with agents accessing patient data, clinical systems, or making diagnostic recommendations
- Government contractors deploying AI in regulated environments
- Enterprise SaaS companies deploying AI agents in their products that handle customer data

**Buyer:** Chief Information Security Officer (CISO), Chief Compliance Officer (CCO), AI Governance Lead, or VP of Engineering/Product for AI. In highly regulated environments, the regulatory compliance driver can elevate the purchase to C-suite or board level attention.

**Sales Motion:** Enterprise sales with compliance urgency as the primary driver. Likely involves security and compliance teams, legal counsel, and procurement. Sales cycles could be long in large enterprises but compressed by regulatory deadlines.

---

## 7. Business Model and Pricing

TrustAI's business model likely combines:

**SaaS Platform Subscription:** Ongoing access to the automated testing and monitoring platform — continuous evaluation of deployed agents against the six domains. Priced by number of agents monitored, API call volume, or seat-based for security/compliance teams.

**Managed Pentest Engagements:** Project-based fees for comprehensive adversarial assessments — analogous to traditional penetration testing engagements but specifically designed for AI agents. These likely serve as the land-and-prove motion, with platform subscriptions as the expand.

**Compliance Reporting / Certification:** Premium deliverables — structured compliance reports, audit-ready documentation, or alignment with specific regulatory frameworks (EU AI Act, SOC 2 AI extension, NIST AI RMF) — that compliance teams need to satisfy governance requirements.

The business model has high ACV potential: enterprise security and compliance budgets are substantial, regulated industry buyers understand the cost of a compliance failure, and the combination of continuous monitoring plus point-in-time assessments enables both recurring and project revenue.

---

## 8. Competitive Landscape

**AI Red-Teaming Services:** A handful of specialist consulting firms offer adversarial AI testing services — primarily boutiques and some larger cybersecurity consulting firms that have added AI red-teaming practices. These are typically manual, project-based, and not designed for continuous monitoring.

**Garak / NVIDIA NeMo Guardrails / LLM Guard:** Open-source and vendor tools for LLM evaluation and output filtering. Primarily focused on model-level safety (bias, toxicity, factuality) rather than deployed agent behavior and adversarial workflow testing.

**Lakera / Prompt Security / Rebuff:** AI application security startups focused on prompt injection detection and real-time guardrails. Complementary to TrustAI's evaluation-and-governance focus, but positioned more as runtime protection than as testing and compliance evidence generation.

**HiddenLayer:** AI model security company focusing on adversarial attacks on model weights and inference. Different attack surface — model security vs. agent behavior security.

**Pentera / Cobalt / HackerOne:** Traditional automated or crowdsourced penetration testing platforms. Could theoretically add AI agent testing capabilities, but lack the AI-domain-specific methodology and expertise.

**Emerging Competitors:** Expect well-funded entrants from established cybersecurity companies (CrowdStrike, Palo Alto Networks, SentinelOne) as the market grows. These would be formidable competitors if they move into AI agent security with the full weight of their enterprise relationships.

---

## 9. Expansion Path

**Regulatory Framework Alignment:** As AI governance frameworks mature (EU AI Act technical standards, NIST AI RMF, ISO 42001), TrustAI can develop certified alignment programs that serve as authoritative compliance evidence — the SOC 2 for AI agents that regulated industries need.

**Agent Developer Toolchain Integration:** Embedding TrustAI evaluation into CI/CD pipelines for AI agent development — running governance checks as part of the deployment workflow rather than as a separate compliance exercise.

**Vertical Specialization:** Deep domain expertise in a single regulated vertical (financial services, healthcare) creates specialized eval suites, regulatory mapping, and reference customers that drive faster enterprise adoption within that vertical.

**International Expansion:** The EU AI Act creates compliance urgency in European markets that may be even stronger than in the US in the near term. A strong European go-to-market strategy — particularly targeting financial institutions subject to DORA and GDPR — could be a high-value early focus.

**Insurance Market:** As cyber insurance evolves to cover AI-related incidents, insurers may require TrustAI-style governance documentation as a condition of coverage or for premium reduction — creating a powerful third-party mandate for adoption.

**Platform for Agent Developers:** A developer-facing tier that enables AI agent builders to self-certify their agents before deploying to enterprise customers. If enterprise buyers require TrustAI-certified agents, agent developers adopt the platform proactively.

---

## 10. What Is Missing from Public Data

- **Specific evaluation methodology depth:** The six domains are named but the actual testing methodology — what adversarial scenarios are run, how reproducibility is ensured, what the output format looks like — is not detailed in public materials.
- **Revenue and customer traction:** As a brand-new S26 company, there is no public traction data. Whether any paying customers exist or all current engagements are design-partner relationships is unknown.
- **Team technical depth in both AI and security:** The founders (Hannah Chung: MIT CS and Econ, Virtu Financial, World Bank; Medha Venkatapathy: MIT physics and CS) have strong quantitative and engineering credentials but not obviously deep offensive security backgrounds. AI red-teaming requires a rare combination of ML expertise and adversarial security mindset.
- **Regulatory engagement:** Whether TrustAI is actively working with regulators (SEC, OCC, HHS, EU AI Act supervisory bodies) to align their evaluation framework with compliance requirements is unknown but would be a significant moat-building activity.
- **Product vs. service balance:** The current description reads more like a managed security service than a software platform. The ratio of recurring platform revenue to project-based assessment revenue is unknown.
- **Previous pivot context:** One of the YC launch URLs references a previous product around cross-platform automations that is quite different from AI governance. Understanding the pivot story and what was learned is important for assessing founder-market fit and execution conviction.

---

## 11. Founder Interview Questions

1. Walk me through your actual evaluation methodology for one of the six domains — for example, Permission Compliance. What specific test cases do you run, how do you generate adversarial scenarios, and what does the output report look like that a compliance team would use as evidence?

2. Your YC launch history shows a previous product around cross-platform automations that is quite different from AI governance. What did you learn from that product, and what specifically triggered the pivot to AI agent governance?

3. Do you have any paying customers or design partners today, and can you describe the engagement — what type of organization, what AI agent they needed evaluated, and what outcome you delivered?

4. Hannah comes from Virtu Financial (high-frequency trading, deeply regulated) and the World Bank. How does that background specifically inform how you are approaching compliance and regulatory alignment in your product?

5. The most sophisticated attack surface in AI agent security — indirect prompt injection via external data sources — requires deep offensive AI security expertise to test meaningfully. What is your team's actual capability in adversarial AI, and how are you developing that expertise as models and agent architectures evolve rapidly?

6. How are you thinking about the product-versus-service tradeoff? Is the vision a scalable software platform where customers run their own evaluations, or a managed service where your team conducts the assessments? The economics are very different.

7. Established cybersecurity vendors like CrowdStrike, Palo Alto, or Tenable could add AI agent security to their existing enterprise relationships. What is TrustAI's moat if a well-resourced incumbent decides to move into this space?

8. Which specific regulatory frameworks are you aligning to — EU AI Act, NIST AI RMF, ISO 42001, or industry-specific frameworks like DORA or HIPAA guidance — and do you have any formal engagement with regulators or standards bodies?

9. What does your ideal enterprise customer look like in terms of industry, agent complexity, and team structure? And how are you reaching those buyers today — what is your current customer acquisition strategy?

10. Given that you are at 3 people and very early, what does success look like at the end of the YC batch, and what milestones would you need to hit to raise a convincing seed round at the end of the program?
