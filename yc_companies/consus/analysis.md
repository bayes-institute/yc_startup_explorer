# Investment Memo: Consus

**YC Batch:** F24 | **Stage:** Pre-seed | **Founded:** 2024 | **Team:** 1 | **Location:** San Francisco, CA

---

## 1. Executive Summary

Consus is an AI inference gateway purpose-built for U.S. defense contractors and aerospace companies working with ITAR-controlled or Controlled Unclassified Information (CUI) data. The product routes AI requests to secure, compliant infrastructure, handling the regulatory compliance burden so that engineering teams at defense contractors can access frontier models without building their own FedRAMP/CMMC-certified infrastructure or navigating procurement paperwork. The market is a classic regulatory wedge: a large, high-value sector that cannot use standard AI infrastructure and will pay a significant premium for a compliant alternative. The founder is a former SpaceX launch engineer with satellite program experience and MIT computer vision research -- credible domain expertise for this buyer community.

---

## 2. Problem

U.S. defense contractors and aerospace companies developing AI-powered applications face a compliance wall that commercial AI infrastructure cannot clear:

- **ITAR (International Traffic in Arms Regulations):** Controls the export of defense-related technology. AI models processing ITAR data cannot be routed through standard cloud infrastructure without specific authorization.
- **CUI (Controlled Unclassified Information):** Requires CMMC (Cybersecurity Maturity Model Certification) compliance for DoD contractors. Using OpenAI or Anthropic APIs directly is typically incompatible with CUI handling requirements absent specific agreements.
- **Compliance paperwork overhead:** Obtaining FedRAMP authorization, negotiating government-specific data processing agreements, and maintaining the compliance posture requires months of legal and engineering work that small-to-mid-size defense contractors cannot afford to staff.

The result: defense contractor engineering teams either forgo AI capabilities entirely (competitive disadvantage) or run informal, non-compliant AI usage that creates legal and contract risk.

---

## 3. Solution

Consus provides an API-compatible gateway that routes production AI traffic to secure and compliant U.S.-only infrastructure. Key characteristics:

- **One line of code integration:** Drop-in replacement for standard OpenAI/Anthropic SDK calls -- minimal engineering change required to route requests through Consus.
- **U.S.-only inference boundary:** All model inference stays within U.S.-hosted infrastructure meeting DoD compliance requirements.
- **Compliance data for audit teams:** Generates logs and reports that compliance officers can use to demonstrate adherence to ITAR, CUI, and CMMC requirements.
- **Model-agnostic access:** Supports access to multiple frontier models through the compliant layer, preventing vendor lock-in.
- **Managed compliance backend:** Consus handles the regulatory infrastructure engineering, allowing contractors to focus on application development.

The product positioning emphasizes speed to compliance: where DIY compliance certification takes 12-18 months and $1M+, Consus enables compliant AI usage on day one with one line of code.

---

## 4. Market Opportunity

The U.S. defense industrial base is a well-defined, high-value market:

- **Defense contractor universe:** The U.S. DoD spends approximately $400B+ annually on defense contracts. Thousands of prime contractors and tens of thousands of subcontractors are subject to ITAR and CUI requirements.
- **AI adoption in defense:** The DoD Chief Digital and Artificial Intelligence Office (CDAO) has made AI adoption a strategic priority. Defense contractors are under pressure to integrate AI into ISR, logistics, maintenance, and engineering workflows.
- **Compliance premium:** Regulated industries consistently pay 2-5x more for compliant infrastructure than equivalent commercial products. FedRAMP-authorized SaaS products command significant price premiums.
- **TAM framing:** If 5,000 defense contractor companies each spend $50K-$200K annually on a compliant AI gateway, that represents a $250M-$1B TAM for the core product -- before expanding to broader federal civilian agencies.

The market is not as large as horizontal AI infrastructure, but it is structurally protected from standard competition and willing to pay for compliance certainty.

---

## 5. Business Model

Consus likely operates a consumption-based pricing model (per-token or per-request) layered over a compliance platform fee, consistent with other AI gateway businesses. The compliance premium justifies substantially higher per-token pricing than commercial alternatives. Defense contractors already pay 3-10x commercial rates for compliant SaaS equivalents (Salesforce Government Cloud, Microsoft Azure Government). A comparable Consus pricing premium of 2-4x over commercial API rates would be readily defensible given the compliance value. Annual platform licensing fees for larger contractors would provide predictable recurring revenue independent of consumption levels.


---

## 6. Competitive Landscape

| Competitor | Approach | Gap Consus Addresses |
|---|---|---|
| AWS GovCloud | General cloud infrastructure | Not AI-model-specific; contractors must build their own compliant AI layer |
| Azure Government | General cloud; OpenAI partnership | Complex to configure and certify; not self-service |
| Palantir AI Platform | Enterprise AI for defense | Full-stack, expensive, requires significant implementation; not API-compatible |
| Scale AI Government | AI data and fine-tuning | Different use case (data annotation); not inference gateway |
| DIY FedRAMP certification | Internal compliance build | Costs $1M+ and 12-18 months; Consus compresses this to days |

The most credible competitive threat is Azure Government Microsoft-OpenAI partnership, which is expanding into compliant AI inference. However, Azure Government requires significant setup, IT buy-in, and certification effort that small-to-mid defense contractors cannot self-service. Consus one-line-of-code value proposition is a direct counter to the Azure Government complexity.

---

## 7. Team

**Eric Magliarditi (Sole Founder):** Spent the majority of his career launching government satellites at SpaceX -- a role requiring deep familiarity with ITAR requirements, government contracting relationships, and the operational discipline of aerospace programs. Prior to SpaceX, he wrote software to analyze satellite constellations and built computer vision models at MIT. The MIT research background establishes technical credibility; the SpaceX government satellite experience establishes authentic domain expertise in the exact regulatory environment Consus serves.

The concern is organizational: Consus currently lists a team size of 1. Regulatory compliance products serving defense customers require sustained legal, technical, and sales capacity that is difficult to maintain as a solo founder. The founder network at SpaceX and in the government satellite community is a significant asset, but the company needs to add complementary skills -- particularly in defense procurement, compliance auditing, and enterprise sales -- before scaling.

---

## 8. Traction and Validation

Consus is a YC F24 company operating in a market with long procurement cycles. Public indicators:

- Live product at consus.io with request access gating, indicating the product is operational but in controlled rollout.
- The website explicitly references day-one compliance data availability and production traffic routing -- suggesting at least some customers are in active use.
- Early launch framing as GitHub for Government Documents suggests a prior pivot; the current AI gateway positioning is more focused and monetizable.
- No public customer count, revenue, or certification status disclosed.
- No listed YC group partner in the company metadata -- may indicate less active YC partnership support.

Given the long enterprise procurement cycles in defense (6-18 months from first contact to signed contract), a YC F24 company should be expected to have a pipeline of prospective customers even if signed contracts are limited.


---

## 9. Go-to-Market Strategy

Defense contractor sales requires a specific playbook:

- **Warm network outreach:** The SpaceX government satellite network is a direct entry point into prime defense contractors (Lockheed, Raytheon, Northrop, L3Harris, Boeing Defense) and the mid-tier contractors that supply them.
- **SBIR/STTR programs:** Small Business Innovation Research grants specifically fund AI and software tools for defense applications -- Consus should be pursuing Phase I/II SBIR contracts as both validation and revenue.
- **OTAs (Other Transaction Authorities):** DoD OTA contracts allow faster procurement than traditional FAR-based contracts -- a critical path for a startup to reach initial government revenue without multi-year procurement timelines.
- **Defense-focused accelerators:** AFWERX, DIU (Defense Innovation Unit), and In-Q-Tel all actively fund compliant AI infrastructure. Partnerships with these programs provide customer introductions and credibility.
- **Mid-tier contractor focus first:** Large primes have internal compliance infrastructure; mid-tier contractors ($100M-$2B revenue) have ITAR obligations but lack the internal AI compliance capability to serve themselves.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Solo founder cannot sustain sales, compliance, and engineering simultaneously | High | Must hire; prioritize a co-founder or senior hire with defense BD experience |
| Microsoft Azure Government + OpenAI partnership becomes dominant default | High | Focus on mid-tier contractors that Azure Government is too complex for; compete on simplicity |
| FedRAMP/CMMC certification timeline is long and expensive | High | Pursue FedRAMP Tailored (Low baseline) first; partner with existing FedRAMP-authorized infrastructure providers |
| Defense procurement cycles create cash flow gaps | Medium | SBIR grants provide non-dilutive bridge; OTA contracts move faster than traditional FAR |
| Incumbent compliance consultants resist Consus as disintermediating their services | Low | Position Consus as enabling compliance teams, not replacing them; provide audit-ready reports |
| Geopolitical shift reduces defense AI investment | Low | AI in defense is bipartisan and multi-decade priority; structural not cyclical |

---

## 11. Investment Thesis

Consus is a focused regulatory wedge play in a market that is structurally underserved by commercial AI infrastructure. The problem is real, well-defined, and high-priority for buyers who have budget and willingness to pay. The founder SpaceX government satellite background gives authentic domain credibility that is difficult to fake in this market. The business model benefits from the compliance premium that defense buyers pay as standard practice.

The primary risk is execution at scale with a solo founding team in a market that requires trust, relationships, and sustained sales engagement with enterprise buyers. The window is open: defense AI adoption is accelerating, and the compliant infrastructure layer is not yet commoditized. However, Microsoft Azure Government expansion and Palantir continued defense penetration suggest the window will narrow.

**Recommended action:** Understand certification status (what compliance certifications Consus currently holds vs. claims), current customer pipeline, and founder plan for team expansion. Validate that the one-line-of-code claim works with a representative customer existing AI stack.

---

## Founder Questions

1. What specific compliance certifications does Consus currently hold (FedRAMP, CMMC Level 2/3, IL4/IL5 authorization), and what is the roadmap and timeline for obtaining additional certifications? Who is the certifying body?

2. You describe one line of code integration. What models can a contractor access through Consus today -- specifically which frontier models (GPT-4, Claude, Llama variants) are available through the compliant gateway, and under what terms?

3. What does your current pipeline look like in terms of defense contractors engaged, stage of evaluation, and expected close timeline? Have you signed any paying customers, and if so, at what ACV?

4. The early YC launch framed Consus as GitHub for Government Documents. Can you walk through the product evolution to the current AI gateway positioning -- what did you learn that drove the pivot?

5. You are currently a team of 1. What is your hiring plan for the next 12 months, and what roles are most critical -- compliance/legal, sales/BD, or engineering?

6. Microsoft has expanded Azure Government with OpenAI model access. For a mid-tier defense contractor today, what is the specific friction in using Azure Government + OpenAI that Consus eliminates, and how do you articulate that in a competitive evaluation?

7. SBIR and OTA are natural acquisition channels for a defense AI startup. Have you applied for or received any SBIR grants or OTA contracts? What is your strategy for using government programs as both validation and revenue?

8. What is the pricing model for Consus -- per token, per seat, platform fee, or some combination? How does your pricing compare to what a contractor would pay if they built and maintained compliant AI infrastructure themselves?

9. Defense contractor sales cycles can run 12-18 months. How are you managing your runway relative to the expected time-to-first-revenue, and what milestones do you need to hit to raise a Seed round?

10. What relationships from your time at SpaceX have been most useful in opening doors at defense contractors, and are there specific named organizations that have been champions or reference accounts for Consus?
