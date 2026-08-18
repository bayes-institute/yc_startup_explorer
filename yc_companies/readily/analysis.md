# Readily -- VC Investment Memo

**Batch:** YC Summer 2023 | **Stage:** Series A (estimated) | **Sector:** AI / Healthcare Compliance / Regtech | **Location:** San Francisco, CA | **Team:** 20 | **Founded:** 2024

---

## 1. Industry Reality and Underlying Pain

Healthcare compliance is a massive, chronically under-resourced function. U.S. healthcare organizations -- hospitals, health systems, physician groups, payers, and healthcare technology companies -- operate under a constantly evolving regulatory environment spanning CMS conditions of participation, HIPAA, the No Surprises Act, state licensing laws, OIG guidelines, accreditation standards (Joint Commission, NCQA, URAC), and dozens of other federal and state frameworks.

The compliance function in healthcare is structurally broken. Regulatory requirements change continuously -- CMS alone issues hundreds of pages of final rules annually, and state regulators issue guidance, enforcement advisories, and interpretive updates throughout the year. Compliance teams are expected to monitor all of this, analyze its implications for the organization policies, update internal policies and procedures, train staff, and prepare for audits. In practice, this is impossible to do well without either a large and expensive compliance department or reliance on expensive healthcare regulatory law firms and consulting firms.

The pain is most acute for mid-size healthcare organizations. Large health systems can afford large compliance departments and external counsel. Small practices often fly blind. The mid-market -- regional health systems, specialty groups, digital health companies, and healthcare services companies -- is chronically understaffed relative to their compliance obligations and desperately needs leverage.

---

## 2. Why This Problem Deserves a Company Now

**Regulatory volume is accelerating.** The ACA, COVID-19 public health emergency unwinding, price transparency mandates, 21st Century Cures Act information blocking rules, and a new wave of state-level AI-in-healthcare regulations have created a regulatory environment more complex than at any prior point. The pace of change shows no sign of slowing.

**AI can now process regulatory text at scale.** Modern LLMs can ingest and summarize regulatory documents, identify provisions that apply to an organization specific situation, and generate draft policy language -- work that previously required a paralegal or compliance analyst reading through hundreds of pages manually. The quality of AI-generated regulatory analysis has crossed a threshold where it is useful, if not yet fully autonomous.

**Cost pressure is forcing automation.** Healthcare margins are under sustained pressure from labor costs, reimbursement pressure, and inflation. Compliance consulting spend -- a pure cost center -- is a natural target for technology substitution. Organizations that can reduce regulatory consulting fees by 80-90% while improving quality and speed have a strong business case.

**Regulatory penalties are large.** HIPAA violations run to 00K-.9M per violation category per year. CMS civil monetary penalties can reach millions per incident. OIG exclusion from Medicare/Medicaid is existential for most healthcare organizations. The stakes create willingness to pay for tools that reduce compliance risk.

---

## 3. What Customers Did Before

- **Healthcare regulatory law firms** -- primary resource for complex regulatory questions; bills at 00-,000+/hour; most organizations can only afford to engage counsel for the highest-stakes issues
- **Healthcare compliance consulting firms** -- specialized consultants (Huron, Navigant/Guidehouse, Ankura) providing project-based support for audits, policy development, and regulatory analysis; expensive and creates dependency
- **Manual policy teams** -- internal compliance staff with JD or regulatory expertise; scarce, expensive, and cannot keep up with regulatory velocity
- **Generic legal research tools (Westlaw, LexisNexis)** -- comprehensive but require significant expertise to use effectively; do not automate the analysis or policy-writing workflows
- **Point compliance management tools (Compliance 360, HealthStream, Symplr)** -- workflow management and training platforms; do not perform regulatory analysis or generate policy content

None of the existing solutions provide automated regulatory analysis that surfaces relevant rule changes and drafts updated policies -- that work remains almost entirely manual.

---

## 4. Product Mechanics

Based on public descriptions, Readily platform automates three distinct compliance workflows:

**Regulatory analysis.** The system monitors the regulatory environment (federal and state rules, CMS guidance, HIPAA enforcement actions, OIG advisories) and analyzes new developments for their applicability to the customer specific organizational profile. This is the workflow that currently requires the most expensive professional time.

**Policy drafting.** AI generates draft policy and procedure language that reflects current regulatory requirements, formatted to the organization existing policy structure and language standards.

**Audit preparation.** The system assists in organizing documentation, identifying gaps, and preparing evidence packages for regulatory audits, accreditation surveys, and internal reviews.

Readily claimed outcome -- up to 90% reduction in regulatory analysis, policy drafting, and audit work -- reflects the dramatic difference between AI-assisted and fully manual approaches. The company targets multi-billion dollar healthcare organizations, suggesting the product has reached sufficient quality for enterprise deployment at major health systems.

The company was in YC S23 batch with a stated founding year of 2024, suggesting iteration from initial concept to a more focused product definition. With 20 team members, the company has scaled meaningfully beyond founding stage.

---

## 5. Key Wedge and Differentiation

**Domain specificity in a high-stakes vertical.** Healthcare compliance requires understanding of regulatory hierarchy (federal preempts state except where states provide greater protections), organizational structure (hospital vs. physician group vs. payer have different obligations), and enforcement priorities of CMS, OIG, and state agencies. Generic AI tools cannot provide this depth.

**Regulatory intelligence as a moat.** Building a proprietary feed and classification system for healthcare regulatory changes -- tracking which documents from which agencies are relevant to which types of healthcare organizations -- is a significant data infrastructure investment that creates a durable advantage.

**Reducing consulting dependency.** The clearest value proposition is not just efficiency but the reduction of expensive external dependencies. Organizations spending 00K-M/year on healthcare regulatory counsel and compliance consulting have a compelling ROI case for a software solution providing 80-90% of the value at 10-20% of the cost.

**Network effects from policy corpus.** As more healthcare organizations use Readily, the policy corpus becomes richer and more representative of how similar organizations handle similar regulatory requirements. The benchmarking capability becomes more valuable with scale.

---

## 6. Customer Profile

**Primary buyers:** Chief Compliance Officers, VP/Directors of Compliance, and General Counsel at healthcare organizations. Economic buyer is the CFO or CEO who controls compliance consulting budgets.

**Firmographic profile:** Multi-billion dollar health systems (the company own framing) down through regional hospitals, specialty practices, digital health companies, and healthcare services firms. Digital health and healthcare technology companies have HIPAA obligations but often lack robust compliance infrastructure, making them an accessible and growing segment.

**Addressable market:** Approximately 6,000 U.S. hospitals, 12,000+ skilled nursing facilities, 25,000+ home health agencies, and hundreds of thousands of physician practices -- all with compliance obligations. The company cites 20 million healthcare professionals as the addressable market.

**Champion persona:** The compliance or legal professional who is personally overwhelmed by regulatory workload and sees AI as relief, not threat. The economic buyer is motivated by cost reduction in a pure cost center.

---

## 7. Business Model and Pricing

Pricing not publicly disclosed. Inferred structure:

**Expected model:** Annual enterprise subscription tied to organizational size (number of beds, provider count, or revenue) and module scope (regulatory monitoring only vs. full policy and audit suite).

**Value metric:** Compliance consulting spend saved. If a mid-size health system spends 00K-M annually on regulatory consulting and Readily saves 80-90% of that, a 00K-00K annual contract is straightforward to justify.

**Implementation and services revenue:** Healthcare enterprise deployments typically require configuration to an organization specific regulatory profile, policy templates, and governance workflows. Implementation services represent additional revenue and deepen customer relationships.

**Expansion revenue:** Starting with one compliance domain (e.g., HIPAA) and expanding to CMS, state licensing, and accreditation represents a natural land-and-expand motion within existing accounts.

---

## 8. Competitive Landscape

**Direct competitors:**
- Healthicity, Compliance 360, Symplr: compliance workflow management platforms; lack AI-powered regulatory analysis and policy generation; focused on training, credentialing, and incident management rather than regulatory intelligence
- Specialized regulatory consultancies: primary competition for high-value regulatory analysis work; they are services businesses not software businesses

**Horizontal AI threats:**
- Harvey AI (legal AI) and similar tools: could move into healthcare regulatory analysis if they build the domain-specific data layer
- Microsoft Copilot + Westlaw integration: could provide some regulatory research assistance but lacks healthcare-specific policy generation
- General LLM-based tools used by compliance staff informally: the shadow AI risk -- compliance staff using ChatGPT for regulatory analysis creates risk that Readily formal, governed solution needs to address by being materially better

**Incumbents challenged to build AI:** Large compliance platform vendors (Symplr, HealthStream) are integrating AI features but are constrained by legacy architectures and regulatory caution about AI accuracy.

---

## 9. Expansion Path

**Near-term (0-18 months):** Deepen penetration in large health systems. Build regulatory monitoring coverage across all major federal and state healthcare regulatory domains. Establish reference customer base with named large health system logos.

**Medium-term (18-36 months):** Expand to healthcare-adjacent regulated industries -- life sciences (FDA regulations, GxP), healthcare payers (CMS plan management, URAC accreditation), and managed care. Add audit readiness features tied to Joint Commission and NCQA survey cycles.

**Long-term:** Become the compliance OS for the entire healthcare industry -- the system that every healthcare compliance function relies on for regulatory intelligence, policy management, and audit preparation. Potential to expand internationally to NHS (UK), EU healthcare regulations.

**Data monetization:** Aggregated, anonymized data on compliance patterns across healthcare organizations has significant value for benchmarking, regulatory research, and policy advocacy.

---

## 10. What Is Missing from Public Data

- Revenue figures and growth rate -- no public disclosure; team size of 20 suggests meaningful revenue but no specifics
- Named customer references -- no public case studies despite claims of serving multi-billion dollar healthcare organizations
- Specific product screenshots or workflows -- the website provided minimal content in available data, making it difficult to assess product maturity
- Regulatory domain coverage -- unclear which specific regulatory areas (HIPAA, CMS, OIG, state licensing, accreditation) are covered and how comprehensively
- AI accuracy/reliability claims -- no published benchmarks on error rates in regulatory analysis; accuracy claims are critical for a compliance product where errors have legal consequences
- Fundraising history -- no publicly announced rounds beyond YC
- Healthcare regulatory domain expertise on team -- Edward Tiong is an AI/engineering founder (Berkeley AI, Microsoft AI); unclear depth of healthcare regulatory expertise on the team

---

## 11. Founder Interview Questions

1. You claim up to 90% reduction in regulatory analysis, policy drafting, and audit work. Can you walk through a specific customer example -- what did they spend on compliance consulting before Readily, what do they spend now, and how do you validate the quality of AI-generated regulatory analysis?

2. Healthcare compliance errors have legal consequences. When your system makes an incorrect regulatory analysis or generates a noncompliant policy, who is liable? How do you handle errors, and what is your quality assurance process?

3. Your company was in YC S23 with a stated founding year of 2024. Can you clarify the timeline -- when did you first charge customers, what is current ARR, and what drove the iteration between the S23 thesis and the current product?

4. Edward Tiong background is AI/engineering (Berkeley AI, Microsoft AI, 3x founder). What is the healthcare regulatory domain expertise on your team -- do you have former healthcare compliance officers, healthcare attorneys, or regulatory affairs professionals in senior roles?

5. Regulatory coverage breadth matters enormously for enterprise health systems -- a tool that handles HIPAA but not CMS CoPs or state licensing is only partially useful. What is your current regulatory domain coverage, and what is the prioritization framework for expanding it?

6. The largest health systems have internal compliance departments with 10-50+ staff. Are you positioning Readily as a replacement for compliance staff or as leverage for existing staff? How do compliance departments sell this internally when it could be perceived as eliminating headcount?

7. What is your data governance model? When your AI analyzes a healthcare organization policies and regulatory status, how is that data protected, and what are the confidentiality commitments to customers?

8. General purpose LLMs (ChatGPT, Claude) are being used informally by compliance staff for regulatory research. How does Readily accuracy, coverage, and auditability compare to informal LLM use, and how do you demonstrate that advantage to buyers?

9. Healthcare enterprise sales is notoriously slow -- 6-18 month cycles are common for anything touching clinical or compliance systems. What is your average sales cycle today, who is your champion, and where do deals stall?

10. What is your long-term theory of competition against a well-resourced incumbent like Symplr or HealthStream that decides to build serious AI compliance capabilities? Is your defensibility the regulatory data corpus, the workflow depth, or the accuracy of the AI?
