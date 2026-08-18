# Investment Memo: Rex (rex-inc)

**YC Batch:** S26 | **Stage:** Early / Seed | **Location:** San Francisco, CA | **Team:** 2

---

## 1. Industry Reality and Underlying Pain

Order-to-cash (O2C) — the end-to-end process from issuing an invoice to receiving payment — is the financial circulatory system of every enterprise business, yet it remains one of the most labor-intensive back-office functions in existence. A global enterprise might manage thousands of active customer accounts, each with different payment terms, portal requirements, dispute processes, and communication histories. Invoices land in vendor portals with different formats; payment reconciliation requires matching remittances against open line items; exceptions (short payments, PO mismatches, duplicate invoices, credit holds) require investigation across email threads, ERP records, and institutional memory. The work is too context-dependent and exception-heavy for rule-based automation (traditional RPA or ERP workflows), yet too repetitive and high-volume to scale with human headcount. The result is a $60 billion global outsourcing industry — BPO firms in India, the Philippines, and Eastern Europe employ hundreds of thousands of people doing this work manually at labor arbitrage prices. Even then, DSO (days sales outstanding) remains high, cash remains stuck, and AR teams remain overwhelmed.

## 2. Why This Problem Deserves a Company Now

Large language models and agentic AI systems have crossed a critical threshold in 2024-2026: they can read unstructured documents (invoices, emails, portal pages), reason across multi-step workflows, navigate web UIs autonomously, and take actions (upload documents, send emails, log calls) with sufficient reliability to handle enterprise-grade exceptions — not just route them. This capability did not exist in RPA (which breaks on UI changes and requires structured inputs) or traditional ML (which classifies but does not act). The proof point that de-risks this is the SOC 2 Type II certification and the existing live deployment managing $500M+ in receivables from Fortune 100 customers. The founders spent four years building Sequence (an a16z-backed O2C platform that grew to millions in ARR), giving them unusually deep domain insight combined with technical credibility to build the AI-native successor.

## 3. What Customers Did Before

Enterprise AR teams before Rex operated across three costly layers: (1) internal AR specialists — typically junior accountants and coordinators — who spend the majority of their time in customer portals, email inboxes, and ERPs doing repetitive follow-up on aging invoices; (2) outsourced BPO operations, which for large enterprises can cost millions annually but introduce quality inconsistency, high turnover, and communication latency; (3) point-solution software tools (HighRadius, Billtrust, YayPay) that provide dashboards and some workflow automation but still require humans to execute each action. The common failure mode is that exceptions create backlogs that delay cash and require escalation. According to Rex, manual follow-up cycles that took weeks are being reduced to hours.

## 4. Product Mechanics

Rex deploys specialized AI agents that integrate with a customer's existing ERP (SAP, NetSuite, etc.), CRM, email inbox, Microsoft Teams, and vendor portals. The platform architecture has five components: (1) Context graph — ingests years of historical transaction, communication, and customer data to build a rich understanding of each account; (2) Agent operating procedures — encodes the company's existing SOPs into agent instructions, preserving institutional know-how; (3) Continuous execution — agents run in the background 24/7, handling inbox triage, portal uploads, payment follow-ups, and reconciliation against SLA targets; (4) Escalation router — flags judgment calls (VIP disputes, policy exceptions, credit holds) with full context, evidence, and a recommended next step for human approval; (5) Audit trail — every agent action is logged with full traceability. A simulation and backtest capability allows testing SOP changes before live deployment. Onboarding is described as one week, with no migration required, by connecting to existing systems.

## 5. Key Wedge and Differentiation

The initial wedge is replacing BPO outsourcing for pre-IPO and growth-stage tech companies — specifically those whose AR complexity has outgrown spreadsheets and point tools but whose scale does not yet justify a large in-house AR operation. The Synthesia customer story (pre-IPO AI video company managing AR with 30+ customer portals) is the archetypal design customer. Differentiation rests on three pillars. First, depth of context: unlike generic AI assistants, Rex builds a company-specific finance context graph — this is a data moat that deepens with each month of operation. Second, agentic action rather than mere suggestion: Rex executes autonomously within customer-defined guardrails, which is the key productivity multiplier. Third, founder domain expertise: the Sequence background means the founders understand exactly where manual labor concentrates in O2C workflows at scale — a competitive advantage over AI-native generalists entering the space without this context.

## 6. Customer Profile

The ideal early customer is a pre-IPO or recently public technology company with $50M-$500M in annual recurring revenue, billing large enterprise customers (F500) who use vendor portals, with an AR team that is either too small for the volume or spending disproportionate time on manual follow-up. Synthesia fits this profile exactly. As Rex matures, the natural expansion is into larger enterprises — the F500 customers who currently outsource to BPOs, where the cost savings and cash flow improvement case is even more compelling at scale. The enterprise buyer is the CFO or VP of Finance, with the AR Director or Controller as the champion. Deal cycles for enterprise finance software are typically 60-180 days.

## 7. Business Model and Pricing

Rex is positioned as an AI-native service rather than software — this framing implies pricing anchored to value delivered (cash recovered, headcount displaced, DSO reduction) rather than pure per-seat SaaS. The most natural pricing structures are: (1) a percentage of receivables managed (analogous to BPO pricing, which is typically 1-3% of ARR under management); (2) a platform fee plus per-agent or per-case pricing; or (3) an annual contract tied to measurable outcome KPIs. The $500M+ in receivables currently managed suggests a potential ACV in the seven-figure range if priced even at 0.1-0.5% of managed volume. As a reference, HighRadius (the leading incumbent) commands $500K-$2M+ ARRs from large enterprises.

## 8. Competitive Landscape

Established incumbents include HighRadius (private, ~$1B valuation, AI-augmented AR automation), Billtrust (acquired by FLEETCOR for ~$1.7B), and YayPay (acquired by Quadient). These platforms are deeply embedded in large enterprises but built on rule-based automation logic layered with ML — they surface data and suggest actions but still require human execution of most steps. New AI-native entrants include Tesorio (cash flow forecasting), Kolleno, and Upflow (SMB-focused). None has demonstrated the agentic end-to-end execution Rex is pursuing. The BPO incumbents (Genpact, WNS, EXL Service) represent the largest dollar-value displacement opportunity and have the least technical capability to defend against a well-executed AI agent product. The risk is that ERP vendors (SAP, Oracle) build native AI agent capabilities into their platforms, which is credible over a 3-5 year horizon.

## 9. Expansion Path

The expansion sequence is: (1) Pre-IPO tech companies (current beachhead), (2) Post-IPO and mid-market tech companies, (3) Non-tech enterprises with high AR complexity (manufacturing, SaaS, professional services), (4) Global BPO displacement across geographies. Product expansion can extend beyond collections into adjacent O2C steps: order management, billing and invoicing, revenue recognition, and cash application. Each adjacent workflow represents an upsell opportunity on the existing data and context layer. International expansion follows the customer base — EU regulatory compliance requirements for AI agents in finance are the relevant next complexity to address.

## 10. What Is Missing from Public Data

Critical unknowns: actual ARR and contract terms with existing customers; gross margin (what is the cost of compute and human oversight relative to contract value?); the specific capabilities and limitations of the agent system (error rate on autonomous actions, escalation rate percentage); how the $500M+ in managed receivables was defined and whether it includes contracted but undeployed volume; and customer renewal rate and NPS. The two-person team size is notable for an enterprise software company with Fortune 100 customer expectations — understanding how they manage customer success, compliance, and engineering with this team size is critical.

## 11. Founder Interview Questions

1. You are managing $500M+ in receivables from F100 companies with a two-person team — walk me through exactly how the current operation is structured, and where is human intervention still required in the agent workflow?
2. What is the current ARR, and what is the pricing structure — are you charging a percentage of managed receivables, a flat platform fee, or some outcome-based metric?
3. The Vercel AI Accelerator win and YC selection both happened recently — who are your current paying customers beyond Synthesia, and what is the average contract value?
4. What is the agent error rate on autonomous actions — how often does an agent take an incorrect action, and what are the downstream consequences when that happens in an enterprise financial context?
5. HighRadius and the ERP vendors (SAP, Oracle) are investing heavily in AI-native AR automation — what is your 18-month technical moat, and what would it take for a well-funded incumbent to replicate the Rex context graph and agent capability?
6. BPO displacement is the largest dollar opportunity — have you had conversations with any Fortune 500 companies who currently outsource AR, and what was the procurement and security evaluation process like?
7. Your platform description mentions self-improving agents that learn from feedback and self-evaluation — what specifically does this learning loop look like, and how do you prevent agents from drifting toward locally optimized behaviors that violate customer SOPs?
8. What is the SOC 2 Type II status, and how long did the compliance buildout take for a two-person company — this seems like a significant undertaking that either required external investment or constrained engineering bandwidth?
9. The founders built Sequence (a16z-backed O2C platform) for four years — what did Sequence fail at that Rex is designed to solve, and is there any customer overlap or conflict of interest?
10. If a large ERP vendor (SAP, Oracle, NetSuite) offered to acquire Rex for $50M tomorrow, what would you do, and what does that tell me about your conviction in the independent company path?
