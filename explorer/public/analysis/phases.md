# Phases -- Investment Memo

**Company:** Phases
**Website:** https://phases.ai/
**Batch:** S25 (Summer 2025)
**Stage:** Pre-seed / YC
**Team:** 3 (San Francisco)
**Sector:** Healthcare IT / Clinical Trials AI

---

## 1. Industry Reality and Underlying Pain

Clinical trials are the bottleneck of drug development. The average Phase III trial costs over $300M and takes 6-8 years from initiation to approval, with a substantial fraction of that time and cost attributable not to science but to operational execution: patient recruitment, data management, trial master file (TMF) maintenance, site monitoring, and audit-readiness. The industry employs a massive human infrastructure -- clinical research associates (CRAs), data managers, regulatory affairs specialists -- to execute these tasks, and that infrastructure has not materially changed in efficiency for decades.

The specific pains Phases targets:
- **TMF management**: Maintaining a complete, well-organized TMF throughout the trial requires continuous classification, filing, and quality review of thousands of documents. Most sponsors scramble to remediate TMF gaps before inspection, not proactively.
- **Site monitoring**: CRAs review monitoring visit reports (MVRs), source data, and protocol deviations. Human reviewers miss things, are slow, and are expensive. A typical monitoring visit runs $3,000-8,000.
- **Patient recruitment oversight**: Enrollment is the most common reason trials fail timelines; identifying which sites underperform and why requires synthesizing data across many systems.
- **Audit readiness**: FDA and EMA inspections can occur at any time. Preparing for them is currently a sprint, not a continuous state.

---

## 2. Why This Problem Deserves a Company Now

The case rests on two converging factors. First, LLMs with strong instruction-following capability can now perform multi-step document review, classification, and synthesis tasks with sufficient reliability to be embedded in a regulated workflow -- provided the surrounding harness is properly designed. Phases blog articulates this clearly: the model is not the product; the system (harness, evals, guardrails, human escalation paths) is what makes AI trustworthy in a GCP environment.

Second, the regulatory environment is beginning to validate AI in clinical operations. The FDA own Elsa AI tool (now at version 4.0 with OCR, web search, and data visualization capabilities) signals that regulators are themselves becoming AI-native. CROs and sponsors who deploy compliant AI agents now are building institutional knowledge and regulatory track record ahead of competitors who wait.

The compliance stack Phases has assembled -- SOC 2 Type II, HIPAA, GDPR, ICH GCP, 21 CFR Part 11 -- is a significant barrier to entry. For regulated enterprise buyers, this is not optional infrastructure.

---

## 3. What Customers Did Before

Sponsors and CROs managed clinical trial operations through:
- **Manual labor**: Teams of CRAs, data managers, and regulatory coordinators working in disconnected systems (CTMS, EDC, eTMF, IWRS)
- **Semi-automated platform software**: Veeva Vault, Medidata Rave, Oracle Siebel -- which centralize storage but do not analyze or act on the data
- **Offshore outsourcing**: Low-cost CRO labor pools for data entry and TMF filing, with quality issues and communication overhead
- **Periodic site visits and audits**: Reactive rather than continuous monitoring, meaning problems are found late

None of these approaches provide continuous, real-time oversight. They generate data but do not synthesize it into actionable intelligence or take autonomous corrective action.

---

## 4. Product Mechanics

Phases deploys AI agents that connect to trial management systems (CTMS, EDC, eTMF, IWRS) and autonomously monitor data quality, document completeness, site performance, and protocol adherence. When an issue is detected -- a missing TMF document, an aged unresolved data query, a recruitment shortfall at a site -- the agent identifies the risk, determines appropriate remediation, and either takes autonomous action or escalates to a human approver based on consequence severity.

Key architectural elements documented in Phases public blog content:
- **Least privilege access**: Each agent holds only the credentials and access needed for its specific task
- **Prompt injection filtering**: A secondary model screens incoming documents before the main agent processes them, blocking hidden instruction injection
- **Human approval gates**: Irreversible actions (closing a query, sending site correspondence, filing a document) require human authorization
- **Immutable audit logging**: Every agent action is logged to immutable storage, satisfying 21 CFR Part 11 electronic records requirements
- **Judge model verification**: A secondary model validates that agent outputs are grounded in cited evidence before results surface
- **Tenant isolation**: Each customer data is isolated with AES-256 encryption and zero-data-retention agreements with model providers

The initial launch focused on patient recruitment automation; the product vision covers the full clinical operations stack including TMF management and site monitoring.

---

## 5. Key Wedge and Differentiation

The wedge is compliance-first agentic infrastructure for clinical trials. In a market where buyers are terrified of regulatory exposure, Phases early investment in SOC 2 Type II, 21 CFR Part 11 architecture, and published technical content on security positions them as the serious regulatory-grade option versus competitors who bolt compliance on after the fact.

The thought leadership angle is strategically smart. The blog post arguing that general-purpose AI models cannot be trusted without proper harnesses directly addresses the objection every clinical operations buyer has. Publishing this content educates the market and demonstrates that Phases understands the problem at a depth competitors do not.

CEO James Wall has deployed AI agents inside pharma and Fortune 100 companies (J&J, Syneos Health), giving him insight into exactly the operational workflows Phases is automating. CTO Jonathan van Wersch brings production engineering scale experience (Meta, Improbable). Chief AI Officer Anton Zaliznyi brings Palantir engineering and peer-reviewed ML research credentials.

---

## 6. Customer Profile

Primary buyers are clinical operations leaders at:
- **Biotech sponsors** (Series B and later, running their own trials without a large CRO) -- high willingness to pay, eager to move faster with less headcount
- **Mid-size CROs** -- looking to differentiate on technology and reduce manual headcount costs
- **Large pharma** -- slower sales cycles but enormous contract values; likely a later-stage target

The economic buyer is typically a VP of Clinical Operations, Head of Data Management, or Chief Operating Officer of a CRO. The champion is often a technology-forward clinical project manager drowning in manual work. Regulatory Affairs and IT security are gate-keepers, hence the compliance-first positioning.

The YC launch framing around patient recruitment is an excellent first wedge: enrollment delays are the number one predictor of trial failure and cost overrun, giving a clear ROI calculation (days of delay avoided times daily burn rate per site).

---

## 7. Business Model and Pricing

No public pricing. Clinical trial software is universally sold as enterprise SaaS with per-trial or per-seat pricing, supplemented by implementation and validation fees. Given the criticality of the workflow, contracts likely include validation documentation (IQ/OQ/PQ) and dedicated support, justifying premium pricing.

Reference points: Veeva Vault charges $200K-1M+ per year for large pharma clients. A Phases contract displacing 2-3 CRAs (at $80-120K fully loaded) with superior output quality would support $100-300K annual contracts at SMB biotech, scaling to $1M+ for enterprise pharma.

At 3 people, Phases is pre-revenue or very early ARR. The S25 batch timing suggests they are in the design partner or pilot phase.

---

## 8. Competitive Landscape

**Incumbent platforms (data infrastructure, not agentic):**
- **Veeva Vault eTMF / Veeva CTMS** -- The dominant eTMF and CTMS platform; integration partner or acquisition target risk
- **Medidata (Dassault Systemes)** -- Full clinical data platform with growing analytics; not agentic
- **Oracle Health Sciences** -- Argus safety database and Siebel CTMS; enterprise but aging

**AI-native clinical trial companies:**
- **Saama Technologies** -- AI analytics for clinical operations; more established but analytics-only, not agentic
- **ObvioHealth, Science 37** -- Decentralized trial platforms with built-in operational automation
- **Florence Healthcare** -- Site-facing clinical trial technology with document management

The most dangerous competitor is Veeva, which owns the eTMF and is experimenting with embedded AI. If Veeva builds native agents, they have the integration advantage. Phases defense is depth of clinical AI expertise and the compliance architecture that a platform vendor building broadly cannot replicate quickly.

---

## 9. Expansion Path

1. **Recruitment to full-trial coverage**: Land on the highest-urgency pain (recruitment lag) and expand agent coverage to TMF, monitoring, data management, and audit-readiness within the same trial.
2. **Multi-trial fleet management**: Once embedded at one sponsor, expand to their entire trial portfolio, turning per-trial contracts into enterprise agreements.
3. **CRO channel partnerships**: CROs are natural channel partners because they bear the labor cost Phases reduces. A CRO using Phases as its operational backbone can offer lower-cost trial management while protecting margin.
4. **Regulatory agency relationships**: If FDA continues developing AI infrastructure, there is a longer-term opportunity to become the compliance standard that agencies and sponsors reference for AI-in-trials.
5. **Drug-type specialization**: Build specialized agents for oncology, rare disease, or gene therapy trials where operational complexity and data volumes are highest and willingness to pay is strongest.

---

## 10. What Is Missing from Public Data

- **Paying customers / signed contracts**: The S25 batch timing and 3-person team suggest Phases is in pilot territory. Number and size of signed contracts are unknown.
- **CRO vs. sponsor go-to-market split**: Selling to sponsors vs. CROs has large implications for CAC, sales cycle, and expansion dynamics.
- **Integration depth with Veeva/Medidata**: Whether Phases has achieved production integrations with dominant eTMF and CTMS platforms, or is still relying on CSV/API exports, is critical for enterprise credibility.
- **Accuracy / eval benchmarks**: The blog discusses eval methodology conceptually but no specific performance numbers (F1, precision/recall on TMF classification, query resolution rates) are published.
- **FDA/EMA validation history**: Whether any deployed agents have been through a regulatory inspection and withstood scrutiny is unknown.

---

## 11. Founder Interview Questions

1. How many paying trials or organizations are currently live on Phases, and what is your MRR? Are contracts with sponsors, CROs, or both?
2. Walk me through your first customer acquisition -- how did you get them, what problem did you solve first, and how long did it take from first conversation to a signed contract?
3. You have published extensively on why general-purpose AI cannot be trusted in clinical trials. What is the Phases-specific architecture that demonstrably outperforms a well-prompted GPT-4o or Claude in a TMF filing task, and do you have benchmark data?
4. How do you handle a scenario where an agent makes an incorrect determination -- files a document in the wrong TMF section, closes a query that should remain open -- and the error surfaces in an FDA inspection? What is your contractual liability posture?
5. Veeva owns the eTMF for most mid-to-large pharma. What is your integration strategy with Veeva, and have you had conversations with them about partnership or the competitive threat they represent?
6. 21 CFR Part 11 requires validated software for electronic records. How do you handle software validation (IQ/OQ/PQ) for regulated customers, and what is the validation package you provide?
7. James built AI agents for J&J and Syneos Health before Phases. Which of those relationships are now customers or design partners, and how are you leveraging that existing network?
8. The copilot ceiling blog post implies there is a ceiling on the value of human-in-the-loop AI in clinical operations. Where specifically do you draw the line between autonomous action and human approval, and has that line been challenged by any customer or regulatory conversation?
9. What does the sales cycle look like -- from first contact to live agent -- including the procurement, legal, and IT security review stages? What is your average time-to-revenue?
10. Where do you see the boundary between Phases and a CRO? Is the end-state displacing the operational layer of a CRO, or is a CRO your primary distribution channel?
