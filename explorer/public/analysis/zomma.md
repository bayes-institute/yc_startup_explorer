# Zomma -- Investment Memo

**Batch:** YC S26 | **Stage:** Pre-seed / Seed | **Location:** San Francisco | **Team:** 5
**Tagline:** Computer Use Agents for back offices in finance
**Website:** https://zommalabs.com
**GP:** Brad Flora

---

## 1. Industry Reality and Underlying Pain

The financial services back office is one of the least automated corners of the modern enterprise, and the gap is structural, not a failure of effort. A typical RIA, hedge fund, or asset manager operates across a patchwork of custodian portals (Schwab, Fidelity, Pershing), portfolio accounting systems (Black Diamond, Orion), CRMs (Redtail, Wealthbox), planning tools (eMoney), carrier portals (Allianz, NGL, LSW), and document vaults -- none of which speak to each other natively. These systems were built to serve human operators, not machines, and the vendors have little economic incentive to build outbound APIs that would reduce user lock-in.

The result is an ops tax that is enormous and well-documented. Cerulli research shows 69% of advisors cite integration between tools as their top technology frustration. Kitces data puts 34% of advisor time consumed by back-office and compliance work. Client onboarding averages 22 days according to Celent, with 60% of paper applications returning NIGO (Not In Good Order). Reconciliation is a multi-hour weekly ritual performed at pre-8am by operations staff logging into three or more systems to verify that yesterday's positions tied. Every corporate action, every alt investment manual entry, every cost-basis adjustment is a potential break that requires a human to investigate. Quarterly compliance review -- ADV amendments, KYC refresh, Reg BI documentation, IPS drift checks, RMD prep -- is six logins, three spreadsheets, and a week of someone's life.

The core constraint is not automation ambition but API availability. Traditional RPA (UiPath, Automation Anywhere) can automate pixel-level tasks but breaks the moment a portal updates its layout. AI-powered document extraction tools help with PDF fields but cannot operate live portals. No vendor in the financial software stack is going to open a REST API that allows a competitor's automation layer to bypass their interface. The only path to cross-system automation that will never become stale is an agent that uses the same screens a human uses.

---

## 2. Why This Problem Deserves a Company Now

Computer use as a capability became viable in late 2024 with Anthropic's Claude Computer Use release, and has matured rapidly through 2025-2026 with multimodal vision-language models capable of reading and interacting with arbitrary GUIs at reliability levels sufficient for supervised business process work. The timing of Zomma's S26 launch reflects a genuine technology inflection: what was theoretically possible a year earlier is now practically deployable in a regulated environment with acceptable error rates.

Three conditions converge: (1) VLMs that can navigate financial portals with high reliability; (2) a regulatory environment (SEC Rule 204-2, Reg BI, KYC/AML) that demands audit trails, which actually makes the human-in-the-loop architecture required for computer-use agents a compliance asset rather than a limitation; (3) a generation of ops teams that are tired and understaffed, with headcount budgets that will not scale to match regulatory workload growth. The regulatory headwind is a tailwind for automation: every new compliance requirement that lands on an ops team is a workflow that Zomma can absorb.

The "no API, no integration project" positioning is also commercially astute. Enterprise software sales cycles that require IT involvement stretch 6-18 months. A product that installs as a browser extension or runs in an isolated VM with the firm's own credentials can be evaluated and purchased by a COO or CCO without triggering a full vendor security review -- a meaningful procurement wedge.

---

## 3. What Customers Did Before

Before Zomma, the financial back office had three options for handling cross-system repetitive work:

**Human labor at scale.** Hire more CSAs (Client Service Associates) and ops analysts. This is the dominant approach -- expensive, error-prone (human NIGO rate on paper applications is 60%), and carries key-person risk. Every departure takes institutional knowledge about portal quirks with it.

**Traditional RPA with constant maintenance.** Some larger firms deployed UiPath or Blue Prism bots against specific portals. These require dedicated RPA developers to maintain scripts every time a portal updates its layout, which happens multiple times per year. The total cost of ownership is high, and the fragility of pixel-based scripts is unacceptable in a regulated environment where a bot that silently misfires on a form creates a compliance event.

**Manual workarounds and spreadsheet duct tape.** The most common intermediate state: someone built a macro to pre-populate a spreadsheet, someone else copy-pastes from the spreadsheet into the portal. The process nominally works but is undocumented, un-audited, and leaves when the person who built the macro leaves.

No pre-Zomma solution combined (a) cross-system operation with no API dependency, (b) a regulatory-grade audit trail, and (c) a human approval gate that satisfies CCO and SEC requirements. These three properties together describe a new product category.

---

## 4. Product Mechanics

Zomma's core technology is a Computer Use Agent -- a vision-language model that observes a computer screen and generates mouse and keyboard actions to accomplish a specified task. Unlike traditional RPA, it reads the semantic intent of what it sees rather than matching pixels or DOM element coordinates, making it robust to UI updates.

The product operates in three layers:

**The agent layer** handles observation (screenshot + VLM inference), action planning (what to click/type next), and execution (sending OS-level input events). Zomma trains its own VLMs optimized for financial portals -- Cashel Fitzgerald's core research contribution, drawing on his SOTA aerial object detection work at Modern Intelligence. Agents run in isolated, credential-scoped sandboxes.

**The workflow layer** encodes domain knowledge about specific financial processes: the sequence of steps to onboard a client in Redtail + Schwab + Allianz, the reconciliation tie-out logic between Black Diamond and a custodian feed, the ADV amendment flow in the SEC's IARD system. This institutional knowledge is encoded via "forward deployment" -- Zomma's team embeds with a customer, maps the real process including exceptions, and converts it into agent workflow definitions. Every operator correction during supervised runs becomes permanent "firm memory," allowing the system to improve without requiring Zomma engineers to re-touch the workflow.

**The trust layer** is the enterprise differentiator: every agent has a discrete identity with scoped permissions. The agent always stops one click before any final submission action for human approval. All actions log to an append-only audit ledger with 7-year retention, designed specifically for SEC Rule 204-2. The ledger captures what the agent did, what it found, what the human decided, and when -- sufficient for an SEC examiner to reconstruct the decision chain. SOC 2 Type II audit is in progress; a data zero-retention policy means nothing an agent touches trains any model.

There is also a platform API (the "Give your agent a computer" feature) that allows third-party agents built on Claude, Hermes, or proprietary frameworks to use Zomma's computer-use infrastructure as an execution environment -- opening a potential developer platform revenue layer.

Deployment timeline: Zomma claims live-in-four-weeks for a single workflow, with each subsequent workflow faster due to compound firm memory.

---

## 5. Key Wedge and Differentiation

Zomma's primary wedge is the combination of computer-use capability with financial-services-grade trust infrastructure. Neither exists alone in the competitive landscape: pure computer-use platforms lack the audit trail, permission scoping, and workflow library for finance; financial RPA incumbents lack VLM-based adaptability. The trust layer is not incidental -- it is the only path to getting agents into regulated firms.

The secondary wedge is network effect through firm memory. Every correction a CSA makes to an agent's output teaches the system a rule that persists. A firm that has used Zomma for 12 months has built up encoded institutional knowledge about its specific workflows, exceptions, and system quirks that would take months to recreate on any competing platform.

The third wedge is logo adjacency. The homepage displays Apple, Goldman Sachs, GovTech Singapore, Arrowpoint, JP Morgan, and Modern Intelligence. If even a subset are actual customers or live pilots, it gives Zomma a reference chain extraordinary for a company founded in 2026, signaling suitability for enterprise clients who want proof their peers have accepted the security model.

The forward-deployed model is a double-edged wedge: it produces high implementation quality and customer success, but is labor-intensive and limits early-stage scaling velocity.

---

## 6. Customer Profile

**Primary buyer:** COO, CFO, or Head of Operations at a registered investment advisor, hedge fund, or asset manager with $500M-$10B AUM. Typical ops team of 3-10 people handling reconciliation, onboarding, reporting, and compliance documentation manually.

**Secondary buyer:** CCO (Chief Compliance Officer) at firms that have received a regulatory comment or deficiency on documentation completeness, or are anticipating an SEC examination. The audit trail feature is purchased as much as the automation itself.

**Ideal early customer profile:** Firm that (a) runs a known custodian stack (Schwab + Black Diamond or Fidelity + Orion), (b) has a specific painful workflow to start with -- client onboarding or daily reconciliation -- (c) has a tech-forward COO who can champion the pilot without triggering full IT security review, (d) is large enough to have dedicated ops headcount but small enough that adding headcount is not an option.

**Adjacent segments:** Fintech firms with regulatory obligations (neobrokers, digital wealth managers, insurtech); GovTech and regulatory bodies; trust companies; family offices with complex custodian relationships.

---

## 7. Business Model and Pricing

Pricing is not disclosed publicly. Given the forward-deployment model and enterprise segment, the likely structure is:

**Implementation fee** for workflow mapping and supervised deployment (estimated $15K-$50K per workflow based on complexity).

**Annual SaaS subscription** per workflow or per agent seat, likely $50K-$200K for a mid-size RIA running 3-5 workflows. This competes favorably with the fully-loaded cost of one additional ops headcount ($80K-$120K salary + benefits + management overhead).

**Platform API** for agentic developers building on Zomma's computer-use infrastructure -- likely usage-based (per action or per session).

**Unit economics thesis:** The value delivered -- eliminating 30-40% of ops team manual hours, reducing NIGO rates from 60% to near-zero, creating a CCO-defensible audit trail -- should support ACV well above $100K at larger firms. Primary risk is sales cycle length in regulated environments, which can extend time-to-close to 6+ months.

---

## 8. Competitive Landscape

**Traditional RPA platforms (UiPath, SS&C Blue Prism, Automation Anywhere):** Dominant in large enterprise but fundamentally pixel/DOM-based. Require dedicated RPA developers, break on portal updates, lack VLM adaptability. Well-understood by financial services IT departments -- both a threat (existing vendor relationships) and an opportunity (firms frustrated with maintenance costs).

**Computer-use API layers (Anthropic Computer Use, Browser Use open-source, Multion, Browserbase):** Provide the underlying capability but are general-purpose and lack financial services workflow libraries, trust infrastructure, and compliance-grade audit trail. Zomma is a vertical application layer built on these primitives -- with a risk that Anthropic or similar providers build vertically.

**Workflow automation with integrations (Zapier, Make, n8n):** Operate on API surfaces and cannot reach portals with no API. Not a real competitive threat for Zomma's core use case.

**RIA-specific point solutions (Orion workflow tools, Redtail automations):** Automate within a single system but cannot cross system boundaries. Complements to Zomma, not substitutes.

**Human-augmented outsourcing (SS&C GlobeOp, Ultimus, Opus Fund Services):** Operations BPO is the incumbent alternative. Competitive framing is cost and control: outsourcing removes oversight and creates third-party dependency; Zomma keeps the work in-house with full auditability.

**Emerging AI agent platforms for finance:** Landscape is nascent. The most direct threat is a well-funded competitor that builds the same trust infrastructure and targets the same custodian stack. Zomma's moat depends on depth of workflow library, quality of firm memory accumulation, and speed of custodian-specific VLM tuning.

---

## 9. Expansion Path

**Horizontal expansion within a firm:** Land on one workflow (typically daily reconciliation or client onboarding) and expand workflow by workflow. Each new workflow trains faster due to accumulated firm memory, making expansion economics favorable.

**Upmarket to larger AUM firms:** From $500M-$2B RIAs to $5B-$50B asset managers to $50B+ institutional managers. Each tier has more complex workflows (prime brokerage reconciliation, multi-custodian fund admin, cross-border KYC), more workflows to automate, and higher ACV potential. The trust infrastructure (SEC audit trail, scoped permissions, SOC 2) is table stakes for larger clients.

**Platform API as developer ecosystem:** The "give your agent a computer" capability positions Zomma as infrastructure for other AI agent builders in finance. If adopted by firms building their own vertical agents, this becomes a revenue layer with near-zero incremental cost.

**Geographic expansion:** GovTech Singapore on the logo wall suggests presence or ambition in Asia-Pacific markets, where MAS, SFC, and ASIC are creating similar compliance documentation burdens. The workflow library would need localization but core technology is portable.

**Adjacent verticals:** Insurance operations (policy admin, claims handling), banking back office (KYC/AML refresh, loan documentation), wealth management at banks. Many portals and systems overlap, reducing the cost of building adjacent workflow libraries.

---

## 10. What Is Missing from Public Data

**Revenue and customer count.** The homepage logos (Apple, Goldman Sachs, JP Morgan, Arrowpoint, Modern Intelligence, GovTech Singapore) are striking for a company founded in 2026, but the nature of these relationships is unclear -- paid customers, pilots, design partners, or brand association. Understanding how many firms are in production, ACV of each, and the proportion that reached production vs. stalled in pilot is critical.

**Pricing structure and payback period.** No pricing is disclosed. The forward-deployed model could produce high-quality deployments at a cost structure that makes sub-$100K ACV unprofitable unless the workflow mapping phase is highly systematized.

**Reliability and error rate in production.** Computer-use agents fail. A form submitted with a wrong field in a regulated context is not a UX bug -- it is a compliance event. Understanding the production error rate, how errors are detected (by the human approval gate or only post-submission), and the firm's liability when an agent errs are central underwriting questions.

**Moat of the VLM fine-tuning.** Whether Zomma's VLMs are materially better than general-purpose computer-use models at financial portal navigation -- and how durable that gap is as foundation models improve -- is unclear without benchmarks.

**Firm memory architecture.** The actual implementation (fine-tuning, RAG over correction examples, prompt injection) determines whether this is a durable moat or a feature a larger competitor can replicate in a sprint.

**Sales cycle and time-to-revenue.** The "live in four weeks" claim is a deployment timeline, not a sales cycle. How long from first demo to signed contract, and how much of that is CCO security review vs. workflow scoping?

---

## 11. Founder Interview Questions

1. The homepage shows logos for Apple, Goldman Sachs, JP Morgan, and GovTech Singapore -- what is the actual nature of each of these relationships, and how many are paying customers in production today versus design partners or pilots?

2. When a computer-use agent makes an error on a financial form -- fills a wrong field, selects the wrong account, misreads a PDF -- what is the actual failure mode, and how has a real customer experienced an agent error in production? What was the remediation process?

3. Your "firm memory" feature is presented as a key compounding moat. What is the technical implementation -- fine-tuning, retrieval-augmented examples, prompt-based context injection -- and how does this memory degrade or break when a portal updates its UI or when a carrier changes a form?

4. Jihyun's experience launching a $1B hedge fund gives you direct domain credibility with your ICP. What specific insight from running hedge fund operations is encoded in the product that a competitor without that experience would systematically get wrong?

5. What is the median time from first contact to signed contract at your current customers, and what is the primary stall point -- CCO security review, IT procurement, workflow scoping, or budget approval?

6. Your "live in four weeks" deployment claim requires Zomma engineers to forward-deploy and map the workflow. At what point does this become the bottleneck on growth, and what does the workflow library need to look like before you can automate the deployment process itself?

7. The platform API that lets external agents use Zomma's computer-use infrastructure is mentioned on your homepage. Do you have any active API customers today, and is the platform play a meaningful part of near-term revenue or longer-term optionality?

8. SOC 2 Type II is in progress. What is your current architecture for handling client credentials -- stored in Zomma's infrastructure, in the customer's own vault, or elsewhere -- and what would a breach of those credentials look like for a financial services customer?

9. You claim zero data retention -- nothing an agent touches trains any model. How do you reconcile this with the firm memory feature that accumulates operator corrections over time? What data is retained, where, and under what access controls?

10. Varun built agents for chip design verification, Cashel trained VLMs for object detection and built systems at $300M+ revenue scale, and Jihyun launched a $1B hedge fund. What is the one thing each of you owns that the other two could not do -- and where is the team's single biggest skill gap relative to what the next 18 months require?
