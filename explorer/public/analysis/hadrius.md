# Hadrius — Investment Memo

**Batch:** W23 | **Stage:** Series A / Growth | **Location:** New York City, NY | **Team:** 80
**Website:** hadrius.com | **Industries:** Regtech, Compliance, SaaS, B2B, AI

---

## 1. Industry Reality and Underlying Pain

Securities compliance in the United States is a multi-billion dollar cost center that has not fundamentally changed in decades. Every investment adviser registered with the SEC, every broker-dealer registered with FINRA, and every fund manager subject to the Investment Advisers Act of 1940 must maintain a compliance program proportional to the complexity of their business. The requirements span marketing review (before any client-facing document goes out), electronic communications surveillance (monitoring emails, texts, and messages for prohibited content), transaction monitoring (detecting front-running, churning, and unsuitable recommendations), periodic filings (Form ADV, Form CRS, 13F, 13H, 13D/G), and continuing education for registered representatives.

For large firms — the Goldman Sachses and Fidelitys of the world — these functions are handled by armies of compliance officers, supported by enterprise software from vendors like Smarsh, Global Relay, and Bloomberg. The cost is enormous but absorbable.

The pain is concentrated at the bottom and middle of the market: the several thousand registered investment advisers with $100M to $10B in AUM, the small broker-dealers, the emerging fund managers, the robo-advisors. These firms must meet essentially the same regulatory requirements as large firms but cannot afford large compliance teams or enterprise software contracts. They buy compliance piecemeal — one vendor for archiving, another for marketing review, a third for annual filing preparation — and stitch it together manually. The Chief Compliance Officer at a firm managing $500M in AUM is typically a single person doing the work of a team.

---

## 2. Why This Problem Deserves a Company Now

Three forces make 2023-2026 the right window for AI-native securities compliance:

**AI document comprehension.** The compliance workflow is document-heavy: marketing materials, client communications, trade records, filings. LLMs can now review a marketing brochure against SEC advertising rules, flag a problematic communication against FINRA guidelines, and draft a Form ADV annual update — tasks that previously required a trained compliance professional reading every document. The automation potential is higher than in almost any other professional domain because the rules, while complex, are codified.

**Regulatory pressure escalation.** SEC enforcement activity against registered advisers for marketing rule violations, inadequate record-keeping, and supervision failures has increased significantly since 2020. Firms that previously managed compliance informally are now exposed. The risk of a $500K fine for a $500M AUM firm is existential, not just expensive. This increases willingness to pay for systematic compliance coverage.

**Fragmented vendor landscape at the SMB tier.** The large enterprise compliance vendors (Smarsh, Global Relay, ComplySci) have not prioritized the sub-$10B AUM market because the sales motion is complex relative to deal size. This leaves a structural gap that a modern, product-led SaaS can fill.

---

## 3. What Customers Did Before

Smaller registered investment advisers and broker-dealers dealt with compliance in three ways:

- **Manual CCO workflows:** A single compliance officer using email, spreadsheets, and calendar reminders to track marketing review requests, communication surveillance sampling, filing deadlines, and exam schedules. The system is the person. When that person leaves, institutional knowledge leaves with them.
- **Point-solution vendors (piecemeal):** Archiving from Smarsh or Global Relay, marketing review via email and PDF redlines, annual filing preparation outsourced to a law firm or compliance consultant. Each vendor solves one problem, none integrate, and the CCO manually bridges them.
- **Outsourced compliance consultants:** Firms hire fractional CCOs or compliance consulting firms (RIA in a Box, Oyster Consulting, various boutiques) who provide periodic reviews. This is expensive, episodic, and produces no continuous monitoring — a compliance exam can be passed and then the firm operates out of compliance for 11 months.

The aggregate result is that compliance at smaller firms is reactive and manual, costs more than it should for the coverage it provides, and leaves the firm exposed to regulatory risk between periodic reviews.

---

## 4. Product Mechanics

Hadrius is described as agentic compliance infrastructure — a single platform that consolidates compliance operations under human governance for SEC- and FINRA-regulated firms. The platform covers:

**Marketing Review:** AI-driven review of marketing materials, client communications, and advertisements against the SEC Marketing Rule (Rule 206(4)-1 under the Advisers Act) and FINRA Rule 2210. Materials are submitted to the platform, the AI flags issues against the ruleset, and the compliance officer makes the final approval decision. This replaces a manual review queue that previously required reading every document from scratch.

**Electronic Communications Surveillance:** Monitoring of email and electronic communications for prohibited content — regulatory red flags like promising specific returns, front-running indicators, or outside business activity. The AI surfaces flagged communications for human review rather than requiring sampling of every communication.

**Transaction Monitoring:** Surveillance of trade activity for patterns indicating market manipulation, unsuitable recommendations, or policy violations. Automated transaction monitoring replaces periodic manual spot-checks.

**Firm Oversight:** Centralized dashboard for CCO oversight functions — tracking employee certifications, outside business activities, personal trading pre-clearance, gifts and entertainment disclosures, and annual compliance certifications.

**Filings:** Preparation and management of regulatory filings — Form ADV annual updates, Form CRS, 13F, and related submissions. The AI drafts updates based on current firm data; the compliance officer reviews and submits.

**Continuing Education:** Management of CE requirements for registered representatives under FINRA rules.

The platform integrates with Claude (Anthropic) Compliance API, suggesting a deep integration with frontier LLMs for document review and surveillance tasks.

---

## 5. Key Wedge and Differentiation

The initial wedge was SEC compliance automation — specifically the marketing review workflow — for small registered investment advisers. This was a well-defined, high-pain workflow where the status quo (email and PDF redlines) was visibly broken and where an AI reviewer could demonstrably reduce time to approval.

The current differentiation is platform consolidation. Rather than solving one compliance problem, Hadrius consolidates marketing review, communications surveillance, transaction monitoring, firm oversight, filings, and CE into a single system of record. For a CCO managing all these functions manually or across multiple vendors, Hadrius collapses that stack into one platform with a unified audit trail — which is itself a compliance asset when a regulator requests records.

The stated scale — 500+ firms and $3T+ AUM under compliance management — is a meaningful early validation signal. $3T AUM across 500 firms implies an average of $6B AUM per firm, suggesting penetration of the mid-tier RIA market rather than being exclusively at the micro-RIA end.

The LLM integration (including Claude Compliance API) suggests Hadrius is building a defensible AI layer on top of a system of record, where the AI improves with each regulatory update and each pattern of enforcement action processed.

---

## 6. Customer Profile

**Primary:** Registered investment advisers (RIAs) with $100M to $10B in AUM. The compliance officer (CCO) is typically the buyer. This segment is large (approximately 15,000 registered investment advisers in the US) and underserved by enterprise vendors.

**Secondary:** Small broker-dealers registered with FINRA. More complex regulatory requirements (transaction monitoring, CE) but similar resource constraints to small RIAs.

**Emerging:** Crypto-adjacent investment firms, family offices registering as RIAs, and new fund managers building compliance programs from the ground up. These buyers have no legacy system to displace and are willing to implement a modern platform.

---

## 7. Business Model and Pricing

No explicit pricing is disclosed, but based on the $2M seed round raised in September 2023 and the 80-person team as of the public data date, the company has scaled substantially in the roughly 2.5 years since YC.

Typical regtech SaaS pricing structures for this market:

- **Subscription by firm size (AUM-tiered):** A firm managing $500M in AUM might pay $1,000-$3,000/month. A $5B AUM firm might pay $3,000-$8,000/month.
- **Module-based pricing:** Base platform plus add-ons for each compliance function. Allows land-and-expand as firms adopt additional modules.
- **Usage-based components:** Some surveillance and monitoring functions could be priced per communication reviewed or per trade monitored.

At 500+ clients and 80 employees, Hadrius is likely generating $5M-$20M in ARR, though this is speculative without disclosed revenue data.

---

## 8. Competitive Landscape

**Enterprise incumbents (Smarsh, Global Relay, ComplySci, Proofpoint):** Established compliance software vendors serving large broker-dealers and asset managers. Expensive, complex to implement, and have not meaningfully innovated on AI automation. Their primary competitive advantage is entrenched enterprise relationships and regulatory credibility from years of deployment at major firms.

**RIA-focused point solutions (COMPLY formerly RIA in a Box, Advyzon, SmartRIA):** Tools built specifically for the RIA market. COMPLY is the most established, offering compliance program management as a software and services hybrid. These tools are not AI-native and require substantial manual work from the CCO.

**Legal and compliance outsourcing:** Boutique compliance consulting firms compete for the outsourced CCO function. Expensive per hour and provide no ongoing monitoring capability.

**AI-native entrants:** The compliance AI space is attracting new entrants as LLM capability improves. The category is attracting venture attention, making defensibility timelines important.

**Moat sustainability:** Regulatory compliance has natural stickiness — firms do not switch CCO platforms lightly because the audit trail, historical records, and configured rule sets represent institutional compliance history. Switching costs are high.

---

## 9. Expansion Path

**Module expansion within existing clients:** Land with marketing review or filings, then expand to communications surveillance, transaction monitoring, and CE. Each module adds ARR without a new sales cycle.

**Upmarket to mid-size broker-dealers:** FINRA-regulated broker-dealers have more complex compliance requirements than RIAs. Serving them requires additional feature development but dramatically increases ARPU.

**International (UK FCA, EU MiFID II):** The regulatory framework in the UK and EU has structural similarities to SEC/FINRA — marketing restrictions, communications surveillance, transaction reporting, annual compliance reviews. The platform architecture is likely portable with jurisdictional rule sets adapted per market.

**Regulatory update as a service:** As SEC and FINRA rules change, Hadrius can provide compliance rule set updates as a managed service, reducing the CCO burden of tracking regulatory change.

**Audit and examination support:** When a registered firm faces an SEC exam or FINRA audit, the documentation and audit trail in Hadrius becomes directly valuable. A premium tier that includes exam preparation support — organizing records, generating response packages — is a natural high-ARPU offering.

---

## 10. What Is Missing from Public Data

- Annual recurring revenue and growth rate not disclosed.
- Customer distribution by firm size (AUM tiers) not available; unclear how many are micro-RIAs versus mid-size firms.
- Net revenue retention rate is the critical unknown for a compliance SaaS — do clients expand modules and contract value over time?
- Churn rate and reasons for churn not disclosed.
- Specific module adoption rates (what percentage of clients use communications surveillance versus marketing review only) not available.
- The $2M seed round from September 2023 is the only disclosed funding; 80 employees suggests additional capital has been raised or the business is highly capital-efficient.
- Breakdown of the 500+ firm client base between RIAs and broker-dealers not disclosed.
- Whether the Claude Compliance API integration is exclusive or one of several LLM providers not clear.
- Sales cycle length and CAC for the target RIA market not available.

---

## 11. Founder Interview Questions

1. You have 500+ clients managing $3T+ AUM — what is your ARR today, what is your month-over-month growth rate, and how has average contract value evolved as you have moved upmarket from micro-RIAs to larger firms?

2. Net revenue retention is the key metric for compliance SaaS — what is your NRR, and what are the primary expansion drivers within an existing client account?

3. The marketing rule and communications surveillance are two distinct and complex compliance domains — which module do clients adopt first, what is the typical expansion sequence, and how long does it take to reach full-platform adoption?

4. You have 80 employees roughly 2.5 years post-YC — what has driven that headcount growth, what is the current ARR per employee, and how do you think about the engineering versus GTM split going forward?

5. The Claude Compliance API integration is featured on your homepage — what does that integration do specifically, and is Hadrius built on Claude natively or is it model-agnostic with Claude as a featured integration?

6. FINRA broker-dealers have more complex and more expensive compliance requirements than RIAs — what is your current BD client count, and is the broker-dealer market a significant growth vector or primarily an RIA business today?

7. SEC examination risk is a key fear for your buyers — do you have clients who have been through an SEC exam while using Hadrius, and what was the outcome? Can you use that as a reference or case study?

8. Thomas Stewart has two prior companies including one exit, and Som Mohapatra previously sold Quantbase — how did the Quantbase experience of building and selling a registered investment firm directly inform the product decisions at Hadrius?

9. Your description says you are building the AI that will regulate the US financial system — what does that mean at scale: is the long-term vision a compliance infrastructure company, a regulatory data company, or something else entirely?

10. Describe your competitive position against COMPLY (formerly RIA in a Box), which is the most established RIA compliance platform: where do you win head-to-head, where do you lose, and what does a client who chooses COMPLY over Hadrius look like?
