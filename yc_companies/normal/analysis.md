# Normal — Investment Memo

**Batch:** S25 (Summer 2025) | **Stage:** Pre-seed | **Location:** San Francisco, CA | **Team:** 2 | **GP:** Gustaf Alstromer

---

## 1. Industry Reality and Underlying Pain

Hardware is eating the world — again. The robotics renaissance (humanoid robots, autonomous vehicles), the defense tech surge (drones, autonomous systems), the medical device boom, and consumer electronics proliferation are all producing a common bottleneck: **hardware testing and certification is a manual, slow, and fragmented process that does not scale with modern development cycles**.

A software company can ship and patch remotely overnight. A hardware company must certify physical products against a labyrinthine set of standards: FCC, CE, UL, ISO, MIL-SPEC, FDA, and dozens of vertical-specific frameworks. Testing involves specialized labs, months of documentation, manual inspection regimes, and qualification engineers who carry institutional knowledge that exists largely in human heads. A regulatory failure at the certification stage can delay a product launch by 6-18 months and cost millions in re-spins and re-testing.

The global market for hardware compliance, testing, and certification services is estimated at over $30 billion annually, and it has been largely unchanged in its manual character for decades.

---

## 2. Why This Problem Deserves a Company Now

Several forces are simultaneously breaking the existing model:

- **Volume explosion**: The number of hardware SKUs requiring certification is growing exponentially, driven by IoT proliferation, the robotics wave, and defense procurement modernization. Traditional labs cannot scale linearly.
- **AI capabilities in structured document reasoning**: Modern AI systems can read and reason across technical standards documents, test data outputs, and compliance frameworks — work previously gatekept by expensive specialists who spent years memorizing regulatory requirements.
- **The Vanta analogy is proven**: Vanta automated SOC 2 compliance for software companies and reached a $1B+ valuation by making a painful manual process into a software workflow. The hardware analog is a natural extension that Vanta itself cannot address because hardware certification involves physical testing, not just documentation review.
- **Defense and aerospace urgency**: Post-Ukraine, Western defense primes and Tier 1 suppliers are under political pressure to accelerate hardware development. Certification bottlenecks are a named enemy of the "move faster" mandate at OSD and from Congress.

---

## 3. What Customers Did Before

Hardware companies managing certification today rely on:
- **Specialized compliance engineers**: Hired full-time or as consultants at $150-$350/hour who manually read standards, create test plans, and shepherd products through certification labs
- **Third-party test labs**: TUV, UL, SGS, Intertek — accredited labs charging $5,000-$500,000+ per certification run depending on product complexity and standard
- **Word-of-mouth and tribal knowledge**: Much certification expertise is undocumented — it lives with individual engineers who know which certifications can be run concurrently, which labs are fastest for specific standards, and which documentation formats auditors accept
- **Manual document management**: Spreadsheets, Confluence pages, and email threads tracking which tests have been run, what versions were tested, and what needs re-certification after a design change

---

## 4. Product Mechanics

Normal's product details are sparse from public information — the website is image-heavy, showing micro turning, CNC milling, sensor bring-up, board repair, 3D printing, SCARA robot inspection, and CNC lathe work. Their YC launch is titled "Normal — Vanta for Hardware."

The "Vanta for Hardware" framing suggests the core product likely:
- Ingests hardware specifications and design files
- Maps requirements to relevant certification standards automatically
- Generates test plans, tracks evidence collection, and monitors certification status
- Integrates with or coordinates engagement of physical test labs

The manufacturing process imagery on the website raises a more interesting possibility: Normal may also operate physical testing capability — not just software coordinating third-party labs, but proprietary testing infrastructure. If true, this is a significantly different and more capital-intensive business with a stronger competitive moat.

A key insight: Vanta's core breakthrough was that auditors accepted software-generated evidence. Normal faces a harder version of this problem — certification bodies for hardware have stricter requirements about who can generate test reports, requiring accreditation from recognized bodies (ILAC, A2LA, NIST). How Normal navigates accreditation is the central unanswered strategic question.

---

## 5. Key Wedge and Differentiation

Normal's wedge is applying the Vanta playbook to hardware: making a painful, manual, high-stakes compliance workflow into a software-managed system. The specific advantages:

- **AI-readable standards interpretation**: Parsing dense regulatory documents (FCC Part 15, IEC 61010, MIL-STD-810) and mapping them to product characteristics is a high-value, defensible AI capability requiring significant domain training data
- **Design-change impact assessment**: Alerting hardware teams that a PCB revision has triggered new certification requirements and invalidated completed tests is immediate, quantifiable ROI
- **Speed**: Traditional certification timelines measured in months; credibly cutting this is worth enormous amounts to companies racing competitors to market
- **Founder background**: Anson Yu (Notion, Fuse) and Hudhayfa Nazoordeen (Cohere, Xanadu) bring both software product discipline and AI/ML depth — a combination suited to building AI reasoning systems over structured technical domains

---

## 6. Customer Profile

**Primary buyer**: VP of Engineering or Head of Hardware/Manufacturing at a hardware startup (robotics, medical devices, IoT, defense tech, consumer electronics) approaching its first major product certification milestone.

**Secondary buyer**: Compliance and regulatory affairs teams at larger hardware companies managing complex multi-standard certification portfolios across multiple product lines and geographies.

**The sweet spot**: Companies with 20-200 engineers that have technical sophistication but have not yet built a full-time compliance organization. The pain is acute at the moment of first certification — a startup that has never shipped a certified product is most vulnerable to certification delays derailing launch timelines.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. Likely models:

- **SaaS subscription**: Annual or monthly fee per product line or per active certification project — analogous to Vanta's per-framework model
- **Per-test or per-certification transactional pricing**: Charge based on certification milestones rather than software access
- **Lab services component**: If Normal operates physical testing facilities, revenue from actual test runs (lower-margin but deeply sticky)

Vanta's pricing (approximately $7,500-$25,000/year per framework for mid-market) provides a useful benchmark. Hardware certifications are more expensive than software audits and the ROI of acceleration is higher, suggesting Normal could command similar or greater price points.

---

## 8. Competitive Landscape

| Player | Approach | Gap vs. Normal |
|---|---|---|
| Traditional test labs (TUV, UL, Intertek) | Physical lab testing and accreditation | Manual, slow, no software workflow; not tech-forward |
| Vanta | SOC 2 and software compliance | Software-only; cannot address physical hardware testing |
| Arena Solutions (PTC) | PLM and BOM management | Document management, not certification-specific |
| Greenlight Guru | Medical device QMS (FDA focus) | Single vertical; not general hardware |
| Internal compliance teams | Human engineers | Expensive, not scalable, high key-person risk |

The hardware certification software space is genuinely underserved relative to market scale. There is no clear well-funded incumbent playing the role Normal is pitching — both an opportunity (white space) and a risk signal (why has this not been solved?). The answer may be that the accreditation requirement creates a structural barrier that pure-software approaches cannot overcome without also building physical testing capability.

---

## 9. Expansion Path

**Phase 1**: Win robotics and hardware startups in the Bay Area — companies already building in YC and adjacent networks where founders have direct access and credibility.

**Phase 2**: Expand into defense and aerospace, where certification requirements (MIL-SPEC, DO-178C, DO-254, ARP 4754A) are among the most complex and expensive in hardware. The tailwind from increased defense spending makes this strategically timed.

**Phase 3**: Move into medical device certification (FDA 510(k), ISO 13485, IEC 62304) — the highest-value certification vertical, where failures are measured in patient safety terms and regulatory engagement is deepest.

**Phase 4**: International expansion — CE marking (Europe), UKCA, CCC (China), and other regional frameworks each represent new product lines for the platform.

---

## 10. What Is Missing from Public Data

- Core product details — the website is deliberately sparse; it is unclear whether Normal is primarily software, primarily a physical lab, or both
- Current customers — no named customers or case studies
- Revenue or traction — no disclosed ARR, customer count, or growth rate
- Specific standards coverage — which certification frameworks does the product currently support end-to-end vs. on roadmap?
- Physical lab ambitions — whether Normal operates actual testing equipment changes the business model significantly (capex-intensive, accreditation-required)
- Accreditation strategy — test labs must be accredited by recognized bodies to issue certifications customers can use; what is Normal's path here?
- Liability architecture — if Normal's AI-generated test plans contain errors, downstream consequences for customers are severe; how is this structured?

---

## 11. Founder Interview Questions

1. Is Normal a software platform that orchestrates the certification process, a physical testing lab with better software, or both — and what is the founding thesis for which layer captures the most value?
2. Walk me through a specific customer journey: what does a hardware company hand you at the start of an engagement, and what exactly do they receive at the end?
3. The Vanta analogy is compelling positioning, but certification bodies for hardware have a much higher bar for who can generate test reports. How do you plan to navigate the accreditation requirement — do you partner with accredited labs, pursue your own accreditation, or does your model not require generating the actual certification document?
4. What is your current revenue and how many active customers do you have?
5. Anson came from Notion and Fuse, and Hudhayfa from Cohere and Xanadu — both software and ML backgrounds. What is the hardware domain expertise on the team, and how are you building the standards interpretation capability?
6. The hardware certification market has major incumbents (TUV, UL, SGS, Intertek) with established lab infrastructure, government relationships, and brand trust with procurement teams. What is your strategy for earning trust from regulatory bodies and their customers?
7. Which certification standards does your product currently support end-to-end, and which have you only partially automated?
8. If a Normal-assisted certification is later found to be incomplete or incorrect, who bears the legal liability — Normal or the customer?
9. Defense and medical are high-value but high-regulation verticals. Do you plan to pursue them early, or focus on lower-regulatory-risk hardware categories first to build credibility?
10. You are a 2-person team. What does your first critical hire look like, and what milestone does making that hire depend on?
