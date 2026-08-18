# Investment Memo: Cifrato

**Batch:** W25 | **Stage:** Seed | **Location:** Bogota, Colombia
**Website:** https://cifrato.ai | **YC Partner:** Harj Taggar

---

## 1. Company Overview

Cifrato is an AI-powered accounting automation platform built for accounting firms. The company deploys AI agents to execute end-to-end accounting workflows: invoice capture and upload to ERPs/POS systems, invoice payment and reconciliation, tax filings, and on-demand CFO-level financial insights. Founded in 2025 and based in Bogota, Colombia, Cifrato targets the accounting services industry — a market that remains heavily manual — and is designed to allow accounting firms to scale their client base without proportionally scaling headcount. With 17 employees, Cifrato is one of the larger teams in its YC batch, suggesting rapid early scaling.

---

## 2. Problem

Accounting — particularly for small and mid-sized businesses and the accounting firms that serve them — runs on manual data entry, document handling, and repetitive workflows that have not been fundamentally automated despite decades of ERP adoption. A typical accounting firm serving dozens of SMB clients spends the majority of staff time on data capture, invoice processing, bank reconciliation, and month-end close work that is rule-based and repetitive. This creates a structural problem:

- Accounting firms cannot grow client revenue without hiring proportionally, compressing margins.
- SMBs pay high fees for services that are mostly data entry, not strategic advice.
- The opportunity cost is significant — accountants trained for analysis spend most of their time on clerical tasks.

Latin America amplifies this problem: fragmented ERP ecosystems, high manual accounting burdens, large SMB populations, and a shortage of trained accounting professionals make the automation case even more acute than in the US or Western Europe.

---

## 3. Solution

Cifrato deploys AI agents that execute accounting workflows end-to-end:

- **Invoice capture and ERP upload:** Reads invoices from any format, classifies them, and writes them directly into existing ERP and POS systems — avoiding manual data entry entirely.
- **Payment and reconciliation:** Agents handle invoice payment workflows and match transactions against bank statements automatically.
- **Tax filings:** Automates tax return preparation and filing.
- **CFO insights:** On-demand financial analysis and reporting for clients who need strategic visibility.

Key design principles: nothing posts without human sign-off (audit-grade traceability), every entry is traceable to its source, the system learns from each invoice to improve accuracy, and client data never trains public models. The platform supports integration with "every major accounting system" — a critical capability given ERP fragmentation in the target market.

---

## 4. Market Opportunity

The global accounting services market is estimated at $550B+ annually, with the US alone at $120B+. Latin America represents a large and underpenetrated market with a growing SMB base. The accounting automation software market (targeting the workflow layer above ERPs) is growing rapidly as AI capabilities improve — players like Botkeeper, Vic.ai, and AppZen have demonstrated enterprise demand.

Cifrato's positioning as an agent for accounting firms (rather than a direct-to-SMB product) is a smart go-to-market choice: accounting firms are already the trusted intermediary for SMB financials, have multiple clients to spread the cost of adoption, and have strong incentives to automate because labor is their primary cost.

---

## 5. Business Model

Cifrato likely charges accounting firms on a SaaS subscription model, potentially tiered by the number of clients managed, transaction volume, or seats. The "grow your client base, not your team" messaging implies pricing that enables firms to take on incremental clients without incremental headcount — a model that allows Cifrato to capture a percentage of the productivity gain. As the company expands into tax filings and CFO insights, there are natural upsell paths toward higher-value services. Latin America provides a large home market with less competition, lower customer acquisition costs, and potentially easier initial enterprise contracts before expanding northward.

---

## 6. Traction and Validation

- A team of 17 at a W25 company suggests rapid early hiring, implying either meaningful customer traction or significant capital deployment in product development.
- The founder's prior exit — tripplanner.ai, which reached 3M+ users — demonstrates the ability to build and scale a product to significant user volume, though the domain is very different from accounting software.
- Public materials note "our agents are already impacting companies" without disclosing specific metrics — standard at this stage but worth probing.
- Harj Taggar as YC Group Partner (a senior and highly selective partner) suggests strong YC conviction in this team.
- 2 active job postings suggest continued team growth.

---

## 7. Team

**Juan Pisco (Founder)** is described as technical with a prior exit — tripplanner.ai, a travel planning product that reached 3M+ users. This demonstrates consumer product-building ability and the capacity to acquire large user bases. The question is whether consumer product scaling translates to B2B enterprise accounting software, which requires deep domain knowledge, compliance expertise, and enterprise sales skills. The team size of 17 suggests either co-founders or strong early hires not listed in the public profile.

---

## 8. Competition

- **Botkeeper:** US-based AI bookkeeping platform for accounting firms. Well-funded, direct competitor with US market presence.
- **Vic.ai:** AI-powered accounts payable automation. Focused on invoice processing and has significant enterprise deployments.
- **AppZen:** AI audit and expense management for enterprises. Adjacent but targets the enterprise internal finance team rather than accounting firms.
- **QuickBooks AI / Xero AI:** Both are adding AI automation features to their existing SMB accounting platforms, creating potential commoditization at the low end.
- **Numeric, Leapfin:** AI-native accounting automation startups with US/global focus.
- **Local Latin American competitors:** Region-specific accounting software vendors with existing ERP relationships.

Cifrato's geographic positioning (LatAm-first) is a meaningful differentiation — US-focused competitors have limited regional traction and ERP integration depth in Latin American markets.

---

## 9. Risks

- **Domain complexity:** Accounting has jurisdiction-specific tax rules, compliance requirements, and ERP integration complexity. Getting this wrong has legal consequences for clients — a much higher bar than consumer apps.
- **Founder domain gap:** Juan Pisco's background is consumer tech (tripplanner.ai), not accounting or financial services. Deep domain expertise in the team is not evident from public materials.
- **ERP integration maintenance:** The commitment to support "every major accounting system" creates ongoing engineering overhead as ERPs update their APIs.
- **Human sign-off dependency:** The requirement that "nothing posts without human sign-off" is appropriate for trust but limits the fully autonomous efficiency gains that justify premium pricing.
- **Geographic concentration:** Starting in Latin America reduces competition but also reduces access to the highest-value customer segments and the deepest capital markets.
- **AI accuracy in financial data:** Errors in invoice processing or reconciliation can create material financial misstatements for clients — the liability exposure is significant.

---

## 10. Investment Thesis

Cifrato is attacking a large, structurally manual market (accounting services) with a well-defined automation play that has strong economic logic: accounting firms pay high marginal labor costs to grow, and if AI can handle the repetitive work, they can scale revenue without scaling headcount. The Latin American angle is smart — less competition, large market, strong SMB density — and creates a defensible beachhead before US expansion. The founder's prior success (3M+ user product) demonstrates execution ability. The risks are domain expertise gaps and the precision requirements of financial automation. The YC backing with Harj Taggar as partner is a meaningful signal of institutional conviction.

---

## 11. Recommendation

**Invest at seed.** The market is large, the unit economics of the business model are sound, and the LatAm-first strategy reduces near-term competitive pressure while building real integration depth. The principal risk is the founder's consumer tech background in a domain that requires accounting precision and compliance expertise — diligence should focus on who the domain experts are on the team and how they are managing accounting accuracy and liability. If satisfied on team depth, this is a compelling seed investment.

---

## 10 Founder Questions

1. Who on your team has deep accounting or financial services expertise? How are you managing the domain knowledge requirements for building compliant, accurate accounting automation?
2. What is your current customer count and ARR? Are your customers accounting firms, SMBs directly, or a mix?
3. The promise of "nothing posts without human sign-off" is important for trust, but what is the actual time savings for an accounting firm? Can you give us a concrete example of a workflow before and after Cifrato?
4. You support "every major accounting system" — which ERP integrations are live today, which are in progress, and how do you manage API maintenance as ERPs update?
5. Your prior company (tripplanner.ai) was a consumer product with 3M+ users — how has the go-to-market motion for B2B accounting software differed from what you expected?
6. Latin America is your primary market — which countries are you operating in today, and what is your geographic expansion roadmap?
7. Accounting errors carry real legal liability for firms — what is your error rate on invoice classification and reconciliation today, and how do you handle disputes or errors with clients?
8. What is your pricing model and what does a typical ACV look like for an accounting firm customer?
9. You have a team of 17 — what does your burn rate look like and how much runway do you have at current pace?
10. What is your path to the US market — do you plan to expand north organically, through partnerships with US accounting firms, or via acquisition of a US competitor?
