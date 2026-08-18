# TradeFlow — Investment Memo

**Batch:** S24 | **Stage:** Early / Seed | **Location:** New York City, NY | **Team:** 2
**Tagline:** AI-powered settlement for financial securities

---

## 1. Industry Reality and Underlying Pain

Trade settlement is the back-office process of finalizing a securities transaction — confirming that the buyer receives the securities and the seller receives the cash within the regulatory settlement window (T+1 in the US since May 2024, T+2 in most international markets). It sounds mechanical, but in practice it is an archipelago of manual steps stitched together by email threads, spreadsheets, and phone calls between custodians, prime brokers, fund administrators, and counterparties.

The core dysfunction: settlement data arrives from dozens of counterparties in inconsistent formats — emails, PDFs, SWIFT messages, FTP drops, portal extracts — and the back office must reconcile, enrich, and action each piece by hand. Fails (transactions that do not settle on time) carry direct financial penalties under CSDR in Europe and reputational and margin costs in the US. A single fail can cascade into margin calls and liquidity stress. The industry estimates settlement fails cost the global securities industry roughly $3 billion annually in direct penalties and opportunity costs, and that figure does not capture the salary cost of operations staff employed to prevent them.

The inefficiency is structural. Legacy settlement systems (DTCC, Euroclear, Clearstream, custodian platforms) were not designed for machine-readable communication between all counterparties; the human middle office exists precisely to bridge their gaps. This problem has persisted for decades because (a) legacy technology was not capable of handling unstructured, inconsistently formatted inputs at scale, and (b) the regulatory tolerance for change is low — any automation layer must be auditable and error-free or the consequences are severe.

The T+1 compression in the US has intensified the pain acutely. Where T+2 gave back offices 48 hours to identify and resolve mismatches, T+1 leaves 24 hours or less — effectively requiring real-time or near-real-time exception management. Firms that previously managed with overnight batch processes are now under-resourced, and the talent pool of experienced settlement professionals is thin and expensive in New York.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge at this moment:

**T+1 mandate pressure.** The SEC's T+1 rule, effective May 2024, compressed settlement cycles and exposed how manual the existing infrastructure actually is. Firms scrambled to hire, but the talent pipeline cannot absorb the demand. The obvious alternative is automation — and the deadline created immediate budget authorization at institutions that previously deferred the investment.

**LLM capability threshold.** Trade settlement fails are caused by data mismatches — a counterparty sends a CUSIP in one format, the internal system expects another; a trade confirmation email uses a slightly different date convention; a PDF confirmation contains a table that has never been parsed cleanly. Until large language models became capable of reliably extracting and normalizing unstructured data from mixed-format inputs, this automation was impractical. GPT-4-class models changed the economics: a model that can read an email confirmation, extract trade details, match them to an internal trade blotter entry, and flag the mismatch can do in seconds what a junior settlement analyst does in minutes — at a fraction of the cost and with no fatigue-driven errors.

**Market structure cost pressure.** The wave of cost pressure following rising interest rates (2022–2024) forced financial institutions to scrutinize operational headcount. Back-office functions are prime targets for efficiency initiatives, and CIOs at mid-sized asset managers and broker-dealers are actively seeking automation solutions that do not require ripping out core systems.

TradeFlow's window is now: the T+1 mandate created urgency, LLMs created feasibility, and cost pressure created budget.

---

## 3. What Customers Did Before

Before TradeFlow, the settlement back office operated — and largely still operates — as follows:

- A junior settlement analyst monitors an email inbox receiving trade confirmations, affirmations, and exception notices from counterparties throughout the trading day.
- Each email or document is opened, read, and manually compared to the firm's internal trade management system (Charles River, Aladdin, Advent Geneva, or a custom platform).
- Discrepancies are identified, investigated, and escalated via further email chains or phone calls to the counterparty.
- When a fail is imminent, the analyst escalates to a senior operator and potentially to the trading desk.
- Settlement instructions (standing settlement instructions, or SSIs) are managed in a separate repository, often a spreadsheet or a legacy system like ALERT or Omgeo.
- End-of-day reconciliation is run to catch any remaining fails.

This is not niche: mid-sized asset managers (AUM $1B–$50B) typically run settlement teams of 3–15 people. Prime brokers and custodian banks employ hundreds. The cost per failed trade in labor, penalties, and opportunity is measurable and recurring.

The historical solution has been more bodies — more junior analysts, more overnight shifts around high-volume events (index rebalances, end-of-quarter), and gradual migration to industry utilities like DTCC's Institutional Trade Processing (ITP) platform, which helps but does not eliminate the unstructured data problem across all counterparty types.

---

## 4. Product Mechanics

TradeFlow's product is an AI layer sitting between the existing communication inputs (email, PDFs, system extracts) and the back office's trade management system. The described architecture involves:

- **Ingestion:** Automated parsing of inbound settlement communications across formats — email confirmations, SWIFT MT messages, PDF trade tickets, FTP-delivered files.
- **Extraction and normalization:** LLM-based extraction of trade attributes (instrument identifier, quantity, price, settlement date, counterparty, settlement instructions) and normalization to the firm's internal data schema.
- **Matching and exception detection:** Automated comparison of extracted data against the trade blotter, flagging mismatches by field and severity.
- **Action routing:** Routing confirmed matches to straight-through processing (STP) and routing exceptions to human analysts with pre-populated context and suggested resolution paths.
- **Audit trail:** Full logging of AI-generated decisions for regulatory review.

The product positions itself as an overlay on existing systems — it does not require replacing the custodian or trade management platform, which is critical for sales cycles in regulated environments where core infrastructure changes require months of IT and compliance sign-off.

---

## 5. Key Wedge and Differentiation

TradeFlow's initial wedge is the email-to-ERP gap — specifically, converting unstructured inbound settlement communications into structured internal records without human transcription. This is a narrow, well-defined automation target that does not require the customer to change their counterparty relationships, their custodian, or their core systems.

The differentiation levers:

- **Domain specificity:** Building financial securities settlement logic into the prompting and validation layers (knowing what a CUSIP is, what SSI mismatches look like, what the regulatory settlement window means for prioritization) creates a product that a generic AI tool cannot replicate without deep industry work.
- **Founder credibility:** Taryn Reardon's Goldman Sachs middle office and electronic trading background means she can sell into institutional back offices as a peer, not as a tech vendor. This is a trust-intensive, relationship-driven sale.
- **T+1 urgency:** Every month of delay is another month of penalty risk and overtime costs for potential customers, which accelerates sales cycles relative to a discretionary software purchase.

The risk is that the differentiation is thin at the product level — a sufficiently resourced competitor (an incumbent fintech like Hazeltree, ACA, or FIS, or a general AI company) could replicate the basic parsing logic. The moat must come from proprietary training data built on real customer settlement flows, deep integrations with specific trade management systems, and network effects if they eventually expand to the inter-counterparty layer.

---

## 6. Customer Profile

**Primary target:** Back-office settlement teams at small-to-mid-sized institutional investment managers (AUM $500M–$50B), hedge funds, and family offices that are too small to build internal automation teams but large enough to have dedicated settlement operations.

**Secondary target:** Regional broker-dealers and prime brokerage operations groups at mid-tier investment banks.

**Buyer persona:** Head of Operations / Chief Operating Officer at the asset manager level; Head of Settlement at the broker-dealer level. IT is a stakeholder but not the primary buyer — the business case is cost reduction and fail rate reduction, not a technology project.

**Characteristics of ideal early customers:**
- Running settlement on a mix of legacy systems and email without a dedicated automation layer
- Settlement team of 3–10 people, with headcount pressure
- High-volume trading strategies (quantitative, multi-asset) generating large numbers of settlement confirmations per day
- Already experiencing T+1 pressure in US equity markets

---

## 7. Business Model and Pricing

Publicly disclosed pricing is not available. The likely model, given the SaaS/FinOps classification and institutional customer base:

- **SaaS subscription** with pricing tied to trade volume (settlements processed per month) or team size, potentially with a platform fee plus per-transaction component.
- ACV for an asset manager processing 500–2,000 trades per day would likely need to be in the $100K–$300K range to be competitive with the cost of one or two junior settlement analysts ($80K–$150K all-in per person in New York) while remaining clearly ROI-positive.
- Enterprise contracts with custom integration work billed separately during onboarding.

The financial services software market tolerates high prices for proven automation tools in regulated workflows — firms pay $200K–$1M+ for reconciliation platforms from companies like SmartStream or Broadridge. The pricing ceiling is defined by the cost of human alternatives, not by software pricing norms in other verticals.

---

## 8. Competitive Landscape

**Large incumbents:**
- **Broadridge Financial Solutions** — dominant post-trade processing provider; offers settlement automation but as part of a multi-million-dollar enterprise suite, not accessible to smaller managers and requiring long implementation cycles.
- **SmartStream Technologies** — enterprise reconciliation and settlement platform; expensive, long implementation, not AI-native.
- **SS&C Technologies / Advent** — middle and back office platform with some automation; similarly enterprise-priced.
- **DTCC ITP (Institutional Trade Processing)** — industry utility for affirmation and matching; addresses part of the problem but requires counterparty participation and does not eliminate the unstructured data problem.

**Emerging AI competitors:**
- Several startups are applying LLMs to financial operations (accounts payable, document processing); none appear focused specifically on securities settlement workflows.
- Large general-purpose AI platforms (Microsoft Copilot for Finance) could eventually address this with industry-specific fine-tuning, but lack domain depth.

**TradeFlow's position:** The large incumbents are expensive, slow-to-implement, and not AI-native. The gap is real for mid-market institutions that cannot afford a Broadridge implementation but need more than manual operations. The key risk is that Broadridge or a well-capitalized fintech launches a purpose-built AI settlement product.

---

## 9. Expansion Path

**Phase 1 (current):** Automate inbound settlement communication parsing and exception detection for US equity markets. Win 10–20 asset manager accounts. Build proprietary settlement data corpus.

**Phase 2:** Expand asset class coverage to fixed income, FX, and derivatives — where settlement complexity and data inconsistency is dramatically higher, and pricing can be substantially higher per account.

**Phase 3:** Move up the settlement workflow stack — outbound settlement instruction automation, counterparty communication automation, direct integration with custodian APIs to close the loop on fails without human intervention.

**Phase 4 (platform play):** Become the inter-counterparty communication and reconciliation layer. If TradeFlow processes settlement communications for both sides of a trade, they can see the mismatch before it becomes a fail and resolve it pre-emptively — a fundamentally different value proposition than exception management, and one that creates genuine network effects.

**Geographic expansion:** International equity markets (UK, EU with CSDR mandatory buy-in penalties, Asia Pacific) have similar problems and in some cases more severe regulatory consequences for settlement fails.

The inter-counterparty platform play is the high-value outcome: if TradeFlow can position between counterparties rather than just within one firm's operations, they become infrastructure — a structurally defensible position analogous to DTCC's role but with modern, AI-native architecture.

---

## 10. What Is Missing from Public Data

- **Revenue and customer traction:** No disclosure of number of paying customers, ARR, or volume of trades processed. The company is very early (S24, team of 2) and stealth on metrics.
- **Integration depth:** Which specific trade management systems (Charles River, Aladdin, Advent Geneva, Bloomberg AIM) are live today? Breadth and depth of integrations is the primary technical moat and primary sales barrier.
- **Fail rate reduction data:** Customer case studies showing measurable reduction in settlement fails or manual processing time would be the most compelling validation of product effectiveness.
- **Regulatory posture:** How does the product handle audit trail requirements under SEC Rule 17a-3/17a-4, or MiFID II obligations in Europe? This is a potential sales barrier and a compliance risk.
- **Sales cycle length:** In this regulatory environment, enterprise sales cycles can be 6–18 months. With a team of 2, how many active opportunities can they manage simultaneously?
- **Technical credibility in financial infrastructure:** Liam Breen's background is general software engineering (Meta). Architecture questions around data residency, encryption, and SLA guarantees for time-sensitive settlement workflows are specialized. How has the approach been validated against institutional security requirements?

---

## 11. Founder Interview Questions

1. What is your current ARR, how many live paying customers do you have, and what is the average ACV — and can you walk through your first three customer wins, specifically how you got in the door and what the sales cycle looked like end-to-end?

2. Which specific trade management systems and custodian platforms are you integrated with today, and what does the technical integration process look like — how long does onboarding take, and who on the customer side has to be involved?

3. The T+1 mandate created urgency, but it has now been in place for over a year. Is the urgency sustaining in your sales conversations, or are firms adapting with additional headcount instead — and what is your read on the budget cycle for this kind of purchase?

4. How do you handle the regulatory audit trail requirement? What does your logging and explainability layer look like, and has any compliance or legal team at a prospective customer raised this as a hard blocker?

5. What is your accuracy rate on settlement data extraction across different input formats, and how do you handle cases where the AI makes an incorrect extraction — what is your contractual liability position if an AI error contributes to a settlement fail?

6. Your initial market is smaller asset managers, but the largest pain and willingness to pay is at prime brokers and custodian banks processing hundreds of thousands of trades daily. What would it take to move upmarket — is it a compliance and integration problem, or does the product architecture need to change materially?

7. What does your proprietary settlement data corpus look like today — how many real settlement documents have been processed, and how do your data use agreements protect customer confidentiality while allowing model improvement?

8. Broadridge, FIS, and SS&C have all the customer relationships and distribution in post-trade operations. What is your theory of why they do not build this themselves in the next 18 months, and how does your roadmap stay ahead of a well-resourced incumbent with existing platform integrations?

9. What is the path to the inter-counterparty network effect — where you sit between both sides of a trade and resolve mismatches pre-fail rather than post-fail? Is that a product you are actively building toward, or does it require counterparty scale that is years away?

10. Given that your team is currently two people, how are you thinking about the tradeoff between deepening integrations with existing customers versus adding new accounts — and what is the hiring plan and the capital needed to reach a sustainable growth pace?
