# Investment Memo: Truth Systems (YC S25)

**Tagline:** Automatically blocking risky behavior with real-time governance agents
**Batch:** S25 | **Founded:** 2023 | **Team:** 6 | **Location:** San Francisco
**Website:** truthsystems.ai | **YC Partner:** Jon Xu

---

## 1. Industry Reality and Underlying Pain

Law firms are in an uncomfortable position with generative AI. On one side, clients are demanding AI-driven efficiency and cost savings; on the other, attorneys carry personal fiduciary duties, privilege obligations, ethical walls, and outside counsel guidelines (OCGs) that cannot be violated. The consequence of a breach is not a slap on the wrist but potential malpractice, loss of client relationships, and bar complaints.

The governance gap is structural. Law firms run AI tools (Copilot, ChatGPT Enterprise, Harvey, Casetext) purchased department-by-department, often without any centralized visibility into what prompts are flowing through them or whether those prompts contain restricted matter data, client-confidential information, or conflict-sensitive content. IT controls the procurement; partners control the billable relationships; compliance sits in between with no technical lever. The result is a shadow-AI problem: attorneys use tools that firms nominally permit but cannot actually monitor at the action level.

This is compounded by the emergence of agentic workflows. As firms begin deploying multi-step agents that autonomously pull documents from iManage, draft correspondence in Outlook, and search Aderant billing data, the attack surface for compliance failures multiplies from single prompts to entire automated decision chains. Traditional DLP tools built for static file-share environments cannot intercept an agent mid-workflow.

---

## 2. Why This Problem Deserves a Company Now

Three forces have converged to make 2024-2025 the moment for AI governance in legal.

First, AI adoption in AmLaw firms has crossed from pilot to production. Harvey reportedly serves dozens of large firms; Copilot for Microsoft 365 is standard at many; boutique AI-drafting tools are proliferating. The governance gap is now visible and embarrassing to managing partners, not theoretical.

Second, outside counsel guidelines are formalizing AI restrictions. Major clients (financial institutions, pharma, tech companies) are inserting OCG clauses that restrict or require disclosure of AI use on their matters. Firms that cannot demonstrate per-matter, per-prompt compliance face contract-level risk, not just reputational risk.

Third, state bar guidance is solidifying. Several state bars have issued formal opinions on confidentiality obligations when using AI tools, and the ABA has followed. This converts a discretionary governance preference into a professional responsibility obligation.

The regulatory and liability pressure is now sufficient that law firm CIOs and General Counsel have budget and urgency to solve this. The question is whether they buy a bolted-on layer or a purpose-built governance stack.
---

## 3. What Customers Did Before

Before Truth Systems, law firms attempted AI governance through a patchwork of inadequate measures:

- **Blanket bans:** Many firms prohibited specific tools while permitting enterprise-licensed versions with no ability to enforce the distinction or monitor approved tools.
- **Manual policy documents:** Compliance teams published acceptable-use policies and trained attorneys in CLE sessions. No technical enforcement layer existed.
- **DLP rules in Microsoft Purview or similar:** Blunt instruments designed for file exfiltration, not for nuanced matter-scope or client-confidentiality enforcement at the prompt level.
- **Vendor-native controls:** Harvey and similar tools offer some basic filtering, but only within their own platform with no cross-tool visibility and no firm-specific OCG logic.
- **Human review:** Some firms designated AI champions or required partner sign-off before AI use on sensitive matters, operationally unsustainable at scale.

None of these approaches could actually intercept and block a non-compliant prompt in real time, apply client-specific OCG rules automatically, or generate audit trails needed to demonstrate compliance to clients.

---

## 4. Product Mechanics

Truth Systems operates as a compliance middleware layer called the Command Layer that sits between firm users (or agents) and any downstream AI tool.

**Charter** is the human-facing product. It intercepts prompts from attorneys and staff before those prompts reach any AI tool. It checks each prompt against the firm-configured rule set: ethical walls derived from the conflicts system, matter-scope restrictions from the DMS, client OCG terms ingested from uploaded guidelines, and firm-wide policy rules. Non-compliant prompts are blocked in real time with an explanation. Compliant prompts pass through with timestamped logging.

**Alexandria** is the agent-facing product. As firms deploy autonomous agents that traverse iManage (document management), Aderant (billing/finance), Intapp (matter/intake/conflicts), and Microsoft 365, Alexandria provides a unified context layer that supplies agents with appropriately permissioned data and enforces compliance rules at every action step, not just at input. The positioning is explicit: ethical wall enforcement on every agent action.

The data integration layer is a significant technical component. Truth Systems pulls structured data from Intapp (55,000+ client records shown in product screenshots), iManage, Aderant, and Microsoft 365 into a unified context layer. This means the compliance logic has access to live matter, conflicts, and billing data rather than static rules alone.

Audit and reporting round out the platform: every prompt and agent action is timestamped, attributed to a user, matter, and tool, and is exportable for client billing substantiation and regulatory review.
---

## 5. Key Wedge and Differentiation

The primary wedge is **legal-system integration depth**. Truth Systems has built native connectors to iManage, Aderant, Intapp, and Microsoft 365, the exact stack that AmLaw 100 firms run. This integration work is not trivial; these systems have complex APIs and require firm-by-firm configuration. Once embedded, switching costs are high.

The secondary wedge is **OCG-as-code**. Outside counsel guidelines are the firm's most operationally sensitive compliance documents. Truth Systems ingests OCGs and translates them into enforceable policy logic. No competitor has productized this specific translation layer for legal. This creates a data moat: as more OCGs are ingested, the company accumulates structured knowledge of what major institutional clients actually require of their outside counsel.

Differentiation from general-purpose AI security tools (Nightfall, Prompt Security, Lakera) is meaningful: those products were built for enterprise-generic content policy and lack the legal-specific ontology (matter scope, ethical walls, OCG terms, conflicts logic) that Truth Systems encodes as first principles.

---

## 6. Customer Profile

Target customers are AmLaw 200 law firms, large enough to have formal compliance functions, active AI deployments, and client relationships complex enough to require matter-level governance. Secondary targets are boutique firms in highly regulated practice areas (M&A, litigation finance, life sciences) where OCGs are strict and breach exposure is highest.

The buyer is typically the Chief Information Officer, Chief Risk Officer, or Director of Legal Technology, but the purchase is politically sponsored by managing partners who face direct client relationship risk. The compliance team is the day-to-day champion; the partnership approves the budget.

User personas span all attorneys and staff at the firm, with highest-value users being partners billing against matters with complex OCG restrictions and the automated agents running multi-step workflows.

---

## 7. Business Model and Pricing

Pricing structure is not publicly disclosed. Based on the product architecture and competitive context, the likely model is per-seat SaaS (per attorney per month) with an enterprise tier that includes Alexandria agent governance and advanced API integrations. Law firms are accustomed to paying between USD 200 and USD 600 per seat per month for workflow software; an AI governance layer for a 300-attorney firm at USD 200 per seat per month represents USD 720K ARR per customer.

The integration work likely involves a professional services component for initial deployment, which is standard in legal tech. This creates implementation stickiness and a services revenue stream in early stages.
---

## 8. Competitive Landscape

Direct competitors include the native AI governance features being added by Aderant, iManage, and Intapp (single-platform, not cross-platform), Harvey AI (primary AI tool vendor with incentives to route prompts through its own system), Microsoft Purview (not legal-aware, lacks OCG logic), and general enterprise AI security tools like Prompt Security, Lakera, and Nightfall (lack legal ontology depth).

The most significant moat risk is that major legal software incumbents (Intapp, iManage, Thomson Reuters) could build compliance middleware into their platforms. Thomson Reuters in particular has both the legal data assets and the enterprise relationships to attempt this. This risk is mitigated by the fact that these vendors are slow-moving platform businesses that typically acquire rather than build, and firms may prefer a neutral third-party governance layer not affiliated with any AI tool vendor.

---

## 9. Expansion Path

The natural expansion sequence runs from depth in legal (more systems integrations, deeper OCG automation, more sophisticated agent governance) to adjacent regulated professional services (accounting firms, insurance advisory, financial advisory firms that face analogous client confidentiality and engagement-scope obligations), to financial institutions as external clients of law firms who may want to deploy the same governance layer internally, and ultimately to the AI audit market where Truth Systems audit trail infrastructure could become the basis for third-party AI compliance attestation analogous to SOC 2.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count:** No ARR, logo count, or retention data is public. Product screenshots reference example company names; unclear if these are real customers or illustrative.
- **Adoption status:** Whether firms are in pilot or production, and the size of the firms by headcount and revenue, is not disclosed.
- **OCG-ingestion automation level:** How automated is the ingestion of outside counsel guidelines? Manual configuration at each firm would be a significant scaling constraint.
- **Agent framework support:** Whether Alexandria supports major agent frameworks (LangChain, CrewAI, OpenAI Assistants, Anthropic agents) or only specific enterprise tools is unclear.
- **Pricing and ACV:** No public pricing; enterprise ACV is a critical unknown for sizing the opportunity.
- **Harvey competitive posture:** Harvey has been explicit about wanting to be the AI platform for law firms; its attitude toward an independent governance layer is uncertain.

---

## 11. Founder Interview Questions

1. How many law firms are currently paying customers, what is your total ARR, and what is the typical ACV per firm, and how many are in pilot versus full production deployment?

2. The OCG ingestion process is central to your differentiation, so walk me through exactly how a law firm's outside counsel guidelines get translated into enforceable rules and how much of that process is manual versus automated today.

3. Ethical walls are defined in conflicts systems (typically Intapp or Elite), and when your system enforces an ethical wall, how do you get the source-of-truth wall data in real time, and what happens if that data is stale or incomplete?

4. Alexandria governs agent actions across iManage, Aderant, and Outlook, so what does the integration architecture look like, and how long does a typical enterprise implementation take from contract to go-live?

5. Thomson Reuters, Intapp, and iManage each have active AI roadmaps, so what is your explicit strategy for staying ahead of them as they build AI governance features natively into the systems you integrate with?

6. Your two products (Charter for humans, Alexandria for agents) represent different buyer personas and integration requirements, so which one is driving initial revenue, and is there a risk the product surface is too broad for a 6-person team?

7. The founders have strong research backgrounds at Stanford Law but limited enterprise sales experience, so who is running sales and implementation today, and what is the go-to-market motion?

8. Law firm procurement is notoriously slow, so what is your typical sales cycle length, who is the economic buyer versus the political sponsor, and have you experienced any deals stall due to partner committee dynamics?

9. What is the unit economics story: what does it cost to acquire a customer including implementation services, what is your gross margin on the SaaS layer, and what is your best estimate of NRR from the cohort you have?

10. If a major law firm client insisted that Truth Systems itself undergo a vendor security review, SOC 2 certification, or penetration test as a condition of approval, where are you on that, and what is the typical vendor security review timeline you have encountered?