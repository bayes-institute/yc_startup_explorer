# Investment Memo: CopyCat

**AI Agents for Commercial Insurance Brokers**
YC W25 | Seattle, WA | 2-person team | Founded 2024
Group Partner: Jared Friedman

---

## 1. Executive Summary

CopyCat builds specialized AI agents for commercial insurance brokers, automating the most time-consuming document workflows in the brokerage process: carrier quote comparisons, risk analysis reports, client proposals, and employee benefits workbooks. The product delivers measurable, daily-use ROI: a 20-person commercial agency doubled its premium output and added $5M in annual premium in four months; a 16-person benefits brokerage reduced benefits workbook creation from five hours to ten minutes.

The founders have unusual domain depth -- both took the commercial broker exam, and the founding family has decades of brokerage experience -- which translates into a product that molds to how brokerages already operate rather than asking them to change. YC W25 with Jared Friedman as group partner.

---

## 2. Company Overview

| Attribute | Detail |
|---|---|
| Founded | 2024 |
| Batch | YC W25 |
| Headquarters | Seattle, WA |
| Team Size | 2 |
| Industries | Artificial Intelligence, Insurance |
| Tagline | AI agents built for insurance |
| Website | runcopycat.com |

CopyCat's product philosophy is explicit: "CopyCat molds around the way a brokerage already works." This is the correct go-to-market insight for selling into an industry that is conservative, relationship-driven, and resistant to workflow disruption.

---

## 3. Problem

Commercial insurance brokers are among the most document-intensive professionals in financial services. A typical broker workflow for a new commercial account involves:

- Receiving quote documents from multiple carriers in different formats (PDFs, spreadsheets, carrier portal exports)
- Manually comparing coverage terms, premiums, and exclusions across carriers
- Building a client-facing risk analysis or comparison document from scratch
- Creating a branded proposal once the client selects a direction
- Repeating this process for every renewal and every new account

The same problem compounds in employee benefits: carrier PDFs arrive with plan designs, rates, contribution scenarios, and renewal details in incompatible formats that must be normalized into a single workbook. For a 16-person brokerage, this historically consumed five hours per group during the Q4 renewal rush.

CopyCat's finding: 5-10 hours per week per CSR/broker are consumed by repetitive document work that does not require broker judgment. For a 20-person agency, that is the equivalent of two to three FTEs in wasted capacity.

---

## 4. Solution and Product

**Risk Analysis.** Brokers upload carrier quotes; CopyCat generates a cited comparison document identifying key differences between carriers with a clear recommendation. Every finding is tied to the source carrier document. The broker shares the Risk Analysis with the client, confirms direction, and converts it into a proposal without building a comparison from scratch.

**Proposal Generation.** Branded commercial and personal line proposals generated from the confirmed carrier selection. Preserves the agency's visual template and formatting standards.

**Benefits Workbooks.** Brokers upload medical, dental, vision, life, disability, and stop-loss quotes; CopyCat normalizes plan designs, rates, and funding details into a live-formula market summary or contribution workbook in the brokerage's format. The finished workbook preserves structure (live formulas, contribution logic, normalized plan details) rather than producing a flat export.

**Key product principle:** Source citation. Every finding is tied to the originating carrier document. This is the feature that enables brokers to trust the output.

---

## 5. Business Model

CopyCat's business model is SaaS -- likely per-seat or per-agency subscription. Based on comparable vertical AI tools and the demonstrated ROI profile:

- Estimated pricing range: $200-500 per user per month for individual broker/CSR seats
- Enterprise agency pricing likely negotiated at the firm level for 10+ seat agencies
- With case study ROI of $5M in incremental premium from a 20-person agency, the value-to-price ratio supports a premium ASP

Daily-use workflow software has very low voluntary churn once embedded. The product integrates into the agency's document production rhythm -- switching requires rebuilding templates and retraining staff.

---

## 6. Market Opportunity

- Approximately 40,000 independent insurance agencies in the US (IIABA)
- Average agency size: 10-50 employees across commercial lines, personal lines, and employee benefits
- Total addressable seats (CSRs, producers, account managers): 400,000-600,000+ in the US

**Comparable software spend:** Agencies already pay for Applied Epic or HawkSoft ($200-500/user/month) and Zywave ($300-600/month). CopyCat fits within an established software budget category.

**TAM estimate:** At 30% penetration of addressable agencies and $15,000/year ACV for mid-size agencies: $180M+ TAM. International expansion (Lloyd's market in London, Canadian brokerage, EU) multiplies the ceiling significantly.

**Structural tailwind:** The generational transition to younger brokers with higher technology affinity is actively underway. The 2024-2026 period is likely the steepest part of the technology adoption curve for insurance brokerage software.

---

## 7. Traction and Metrics

**Commercial agency case study:** 20-person agency, $10M initial annual premium. Added $5M in annual premium (50% growth) in four months after adopting CopyCat. Daily usage became the agency's default workflow.

**Employee benefits case study:** 16-person brokerage. Benefits workbook creation reduced from ~5 hours to ~10 minutes per group (97% time reduction). "I didn't expect the workbook to be this good. It is incredibly high-quality software."

**Behavioral signal:** "We've used CopyCat every single day since we started. It isn't an extra tool anymore. It's simply how we process the work." -- Agency principal.

**Current stage:** YC W25 company, two founders. Investors should request current ARR, number of agency customers, and MoM growth rate.

---

## 8. Competitive Landscape

**Agency Management Systems (AMS)** (Applied Epic, HawkSoft, EZLynx, Vertafore AMS360): Core agency back-office software. Not document workflow AI. Potential integration partners and eventual acquirers -- not direct competitors today, though any of these could build document AI adjacent to their AMS.

**Marketing and proposal tools** (Zywave, Indio/Applied): Zywave has broad distribution but is not AI-native -- it provides templates, not automated generation from carrier documents. CopyCat's output quality significantly exceeds template-based tools.

**Generic document AI** (Reducto, Unstract, LlamaParse): Horizontal document parsing APIs without insurance-specific workflow logic, carrier format knowledge, or proposal output capability. Infrastructure, not product.

**CopyCat's moat:** (1) Deep domain knowledge embedded in the product (carrier format parsing, insurance terminology, proposal structure); (2) Data flywheel: every carrier PDF processed improves future normalization accuracy; (3) Template lock-in: brokerage-specific templates create switching cost; (4) Founder credibility: having taken the commercial broker exam, founders speak the language of the buyer.

---

## 9. Team

**Graham Sabin (Co-founder):** Built Platter (restaurant technology startup) to hundreds of restaurant customers processing hundreds of thousands of dollars in monthly transaction volume. Experience at multiple Series A startups building products used by millions. Family background in insurance brokerage spanning decades. Took the commercial broker exam.

**Abhi Balijepalli (Co-founder):** Previously software engineering at Zoom. Pacific Northwest focus; grew up in Seattle. Engineering depth from a high-scale consumer/enterprise software environment.

**Team assessment:** The founders made an unusual commitment -- sitting the commercial broker licensing exam -- to deeply understand the buyer's workflow. This is the type of founder behavior that generates qualitatively superior products in domain-specific AI. The key gap is sales and customer success resources at scale; the first hires must address distribution capability.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| AMS vendors (Applied Epic, Vertafore) build or acquire document AI | High | Speed to market, depth of carrier format library, and agency relationships are moats; AMS vendors are slow to innovate natively |
| AI accuracy errors in insurance documents (wrong coverage comparison) | High | Source-citation architecture; every finding tied to carrier document; human review step preserved in workflow |
| Market fragmentation (40,000 agencies are geographically dispersed, slow adopters) | Medium | Daily-use workflow focus generates word-of-mouth within agency networks |
| Team size limits simultaneous sales, product, and customer success | High | First hires critical: a sales/BD hire with industry relationships and a customer success resource |
| Churn if key broker champion leaves the agency | Medium | Template and workflow integration creates institutional adoption rather than champion-dependent adoption |

---

## 11. Investment Thesis

CopyCat is solving a clear, daily, painful problem for a large and structurally underdigitized market. The case studies demonstrate exceptional ROI -- 50% premium growth for one agency in four months, 97% time reduction on benefits workbooks -- and the customer behavior reported ("it's simply how we process the work") describes the adoption pattern of mission-critical workflow software, not optional tooling.

The founders' domain depth -- commercial broker exam, family industry background, first version built in person with brokers watching the work move from carrier documents to client -- gives them a product intuition advantage that typical enterprise software founders entering insurance would take years to develop.

The competitive moat builds with data and depth: every carrier format parsed, every brokerage template configured, and every workflow embedded makes the product harder to displace. At 40,000+ addressable agencies and a demonstrated daily-use adoption pattern, the path to a significant business is clear. The primary execution question is whether the founders can build the distribution motion -- sales, partnerships, channel -- without diluting the quality that makes early customers evangelical.

---

## 10 Founder Questions

1. What is your current ARR and month-over-month growth rate, and how many agencies are currently paying customers on the platform?

2. What is your primary customer acquisition channel -- direct outreach to principals, referrals from existing customers, partnerships with insurance associations or industry conferences?

3. How does CopyCat handle accuracy and citation when an AI agent misreads a carrier PDF or normalizes plan design data incorrectly -- what is the error rate, and what is the customer's escalation path?

4. What is the seat expansion rate within agencies -- once the agency principal adopts CopyCat, how quickly do CSRs and account managers across the firm adopt it, and do you sell firm-level or per-seat?

5. Applied Systems (Applied Epic) maintains direct data relationships with your target agencies through AMS integrations -- how does CopyCat access carrier quote documents and AMS export data, and what is the integration risk if Applied restricts data access?

6. What is the biggest document workflow in commercial insurance that CopyCat has not yet automated, and what is the strategic reason for prioritizing the current features over that workflow?

7. Is the roadmap one product (commercial lines, benefits, and personal lines in one platform) or three separate products serving different buyer profiles within the agency?

8. What is your pricing model at scale -- how does pricing differ between a 5-person boutique agency and a 100-person multi-line agency, and what is the range of ACV you've seen in current contracts?

9. What do your first 3-5 hires look like in terms of role, background, and priority -- and are the first hires oriented toward sales/distribution or product/engineering depth?

10. Zywave and Vertafore both have large installed bases and distribution networks in the independent agency market. Have you evaluated partnership, integration, or reseller arrangements with either, and what would an OEM relationship look like relative to direct distribution?
