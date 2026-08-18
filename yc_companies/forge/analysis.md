# Forge — Investment Memo

**YC Batch:** W24 | **Stage:** Seed | **Team Size:** 6 | **Location:** New York City, NY

---

## 1. Industry Reality and Underlying Pain

Duty drawback is one of the most systematically underutilized provisions in U.S. trade law. Under 19 U.S.C. Section 1313, companies that import goods into the United States and subsequently export those goods (or goods manufactured from imported materials), or destroy imported goods as scrap, are eligible for refunds of up to 99% of the duties, taxes, and fees originally paid on importation. The program has existed since 1789 and has been expanded and clarified multiple times by Congress, most recently in the Trade Facilitation and Trade Enforcement Act of 2015.

The problem: the filing process is extraordinarily complex. Matching imported merchandise to exported merchandise or destroyed goods requires correlating data across import entry records, export Electronic Export Information (EEI) filings, customs bond records, manufacturing records, and destruction certifications — often spanning years of transactions and involving multiple ERP systems, freight forwarders, and customs brokers. A single drawback claim can require assembling thousands of line items of matched data, preparing specialized documentation, and submitting through CBP Automated Commercial Environment (ACE) under strict deadlines.

The result: billions of dollars in legitimate refunds go unclaimed annually — CBP estimates that only 2-3% of eligible duty drawback is actually recovered. Most companies either do not know the program exists, believe the complexity is not worth the effort, or work with traditional customs brokers whose manual process is slow and expensive enough to consume most of the recoverable value.

With tariff rates elevated under post-2018 Section 301 (China tariffs), Section 232 (steel and aluminum), and IEEPA tariff actions in 2025, the pool of eligible refunds has grown substantially. Companies importing from China that export goods globally now have materially larger drawback entitlements than they had five years ago, increasing urgency and deal size simultaneously.

---

## 2. Why This Problem Deserves a Company Now

**Tariff environment has structurally expanded the addressable pool.** The series of tariff escalations beginning in 2018 and continuing through 2025 means that import duties as a percentage of COGS have increased significantly for many manufacturers, importers, and distributors. Duty drawback refunds that were immaterial at a 5% tariff rate become highly material at 25%+ tariff rates. A company importing $10M of goods annually at a 25% tariff and exporting 40% of its output now has $1M+ in annual drawback entitlement.

**AI and automation make the data matching problem tractable.** The bottleneck in drawback has always been the data assembly and matching problem — correlating import records to export records across large, messy datasets from multiple systems. Modern data pipelines and ML-assisted matching now make it possible to automate the most labor-intensive steps, reducing the cost of producing a claim dramatically and making it economically viable to pursue smaller drawback amounts that traditional manual brokers would decline.

**Regulatory complexity is a moat.** This is not a problem that will be commoditized easily. CBP regulations for drawback filing are detailed and constantly interpreted through ruling letters and court decisions. Building a compliant, defensible claim requires expertise that takes years to develop — or a system that encodes that expertise at scale.

---

## 3. What Customers Did Before

Companies pursuing duty drawback before Forge had three options:

1. **Traditional customs brokers with drawback specialists:** Large customs brokerages (Livingston, Geodis, C.H. Robinson Customs) offer drawback services staffed by licensed customs brokers. The process is highly manual — clients ship records to the broker, specialists manually match data, and the broker prepares and files claims. Fees typically run 20-30% of recovered duties, with minimum claim sizes that exclude smaller companies. Turnaround times are measured in months.

2. **In-house customs compliance teams:** Large multinationals with dedicated customs and trade compliance departments attempt to manage drawback internally, using a combination of ERP data exports and manual spreadsheet matching. This requires hiring licensed customs brokers or consultants, maintaining expertise through CBP regulation changes, and investing in IT integration — overhead that is hard to justify unless the company has $5M+ in annual drawback entitlement.

3. **Leave money on the table:** The vast majority of eligible companies do nothing. They are unaware of the program, believe the complexity is not worth the effort, or have attempted it once, found the process too painful, and abandoned it.

Forge model — taking full ownership of the process from data ingestion through claim filing — eliminates the choice between expensive traditional brokers and unrecoverable entitlements.

---

## 4. Product Mechanics

Based on public descriptions and website content, Forge operates as a combination of software platform and managed service:

1. **Data ingestion:** Forge connects to or ingests the customer import entry records (from freight forwarders or CBP ACE), export EEI records, manufacturing records, and destruction documentation.

2. **AI-assisted matching:** The platform automatically identifies eligible import-export pairs or import-destruction pairs, applying the applicable drawback provision (manufacturing drawback under Section 1313(a), same condition drawback under Section 1313(j), or USMCA substitution drawback).

3. **Claim preparation:** Drawback claims are assembled in the format required for CBP filing, including all supporting documentation, certified statements, and bond requirements.

4. **Filing and follow-up:** Forge files claims through CBP ACE system, manages CBP inquiries and audits, and tracks liquidation to recovery.

5. **Ongoing monitoring:** The platform monitors import and export activity continuously to identify new drawback opportunities in real time rather than on an annual lookback basis.

The company has also expanded into full customs brokerage and IEEPA tariff refunds — broader customs management services that create natural expansion from the initial drawback wedge.

---

## 5. Key Wedge and Differentiation

The primary wedge is the contingency-like value proposition: Forge takes full ownership of the process, lowering the customer activation energy to near zero. Unlike traditional brokers who require significant customer effort in data assembly and documentation, Forge extracts value that would otherwise be permanently forfeited.

Differentiation from traditional customs brokers:
- **Automation reduces cost:** Automated data matching means Forge can pursue smaller claims that are uneconomical for manual brokers
- **Speed:** AI-assisted claim preparation is faster than manual processes
- **Scope:** Full ownership of the process rather than advisory assistance
- **Breadth:** Expansion into customs brokerage and IEEPA tariff refunds positions Forge as a broader trade compliance partner rather than a point solution

The founders engineering backgrounds (Blue Origin, Stoke Space, Facebook) are unusual in a domain historically dominated by licensed customs brokers and trade attorneys. This enables a more sophisticated technical approach to the data problem, but the team must ensure they have the regulatory expertise to produce defensible CBP filings.

---

## 6. Customer Profile

**Primary buyers:** U.S.-based companies that:
- Import goods (components, raw materials, or finished goods) from countries with elevated tariff rates
- Export finished goods, or export the same imported goods, or scrap/destroy imported goods
- Have meaningful import duty spend — likely $500K+ annually to make the economics of a managed service compelling
- Lack an in-house customs and trade compliance team capable of managing drawback independently

**Most common verticals:** Manufacturing (domestic production using imported components), consumer goods (importing finished goods for domestic sale with some export), electronics, industrial equipment, automotive parts, chemicals, and textiles.

**Buyer characteristics:** CFOs and VP Finance are the economic buyers (this is a recoverable cash benefit, not a cost center); VP of Supply Chain or Director of Trade Compliance are technical buyers. Sales cycle is typically 1-3 months for mid-market companies; longer for large enterprises with complex structures.

---

## 7. Business Model and Pricing

Based on industry norms for drawback services:

**Model 1 — Contingency fee:** A percentage of recovered duties, typically 15-25%. This is the dominant model in the traditional drawback industry and aligns incentives — Forge is only paid when the customer receives a refund.

**Model 2 — SaaS plus transaction fee:** A platform fee for continuous monitoring and filing access, plus a per-claim transaction fee or percentage recovery. This provides more predictable revenue but requires the customer to see the platform as a recurring operational tool.

The company likely operates primarily on a contingency or success-fee basis to reduce sales friction — customers with no drawback expertise are reluctant to pay upfront for a process they do not understand, but highly willing to share a portion of recovered funds.

**Expansion revenue:** Full customs brokerage (entry filing fees, customs bond management, classification advisory) and IEEPA tariff refund services represent adjacent revenue streams with different pricing structures.

---

## 8. Competitive Landscape

| Competitor | Strengths | Weaknesses vs. Forge |
|---|---|---|
| Traditional customs brokers (Livingston, Geodis, Robinson) | Licensed staff; existing customer relationships; brand credibility | Manual process; high fees; minimum claim sizes exclude mid-market |
| Trade attorneys (Baker McKenzie, Crowell and Moring) | Deep regulatory expertise; complex case capability | Very expensive; not a scalable managed service model |
| Flexport | Broad freight forwarding and customs platform; strong brand | Drawback is not a core feature; lacks dedicated automation |
| Customs City / other drawback software | Software tools for in-house compliance teams | Requires customer expertise to operate; not managed service |
| GTL Trade Technologies | Drawback-specific software | Older platform; requires significant customer effort |
| TradeBeam / other trade compliance SaaS | Compliance monitoring and documentation | Not end-to-end managed; requires internal expertise |

The sustainable moat is not the AI matching technology itself (which can be replicated) but the licensed customs broker network, institutional knowledge of CBP ruling letters and audit history, and customer data that allows increasingly accurate eligibility prediction over time.

---

## 9. Expansion Path

**Product expansion:** Full customs brokerage is the natural adjacent offering — many companies that discover they have drawback entitlements are also improperly managing their baseline import compliance. Offering complete customs management (entry filing, classification advisory, compliance program management) creates much higher wallet share and lock-in. This appears already in progress.

**Tariff refund programs beyond drawback:** IEEPA tariff refund claims (exclusion requests, exclusion monitoring, retroactive refund applications) are already in scope for Forge.

**International drawback programs:** Many other countries have equivalent import duty drawback or manufacturing incentive programs (Canada CITT drawback program, Mexico IMMEX maquiladora program, EU inward processing relief). Companies with multi-jurisdiction operations have compounded entitlements.

**Data products:** The import-export correlation data Forge assembles, aggregated and anonymized, has potential value for trade finance, supply chain intelligence, and tariff impact analysis.

**Vertical specialization:** Deep investment in specific high-tariff verticals (electronics, chemicals, steel-using manufacturers) where the regulatory complexity is highest and the value of expert guidance is greatest.

---

## 10. What Is Missing from Public Data

- **Recovery amounts and customer proof points:** No disclosed examples of specific refunds recovered, customer names, or aggregate recovery statistics.
- **Licensed customs broker headcount:** Drawback claims must be filed by licensed customs brokers (LCBs). It is unclear how many LCBs are on Forge team.
- **Claim accuracy and audit rate:** CBP audits drawback claims; an elevated audit or rejection rate would signal regulatory compliance issues that are operationally expensive.
- **Revenue and growth metrics:** No ARR or growth rate disclosed.
- **Note on company history:** The 2024 TechCrunch article describes Forge as a hardware procurement company — a very different description than duty drawback — suggesting a significant pivot that is worth understanding.

---

## 11. Founder Interview Questions

1. Walk me through a real customer example — what did they import, what was their drawback entitlement, what did you recover for them, and how long did the full cycle take from data ingestion to CBP payment?

2. How many licensed customs brokers are on your team, and what is the relationship between your automation layer and the human expertise required to produce a defensible CBP filing? Where does the automation break down and require human judgment?

3. CBP audits drawback claims — what is your audit rate relative to industry norms, and have you had any claims denied or partially rejected? How do you handle CBP inquiries?

4. The tariff environment has been a primary tailwind for your business. If Section 301 tariffs on China are reduced as part of a trade deal, how does that affect your near-term pipeline and the size of existing customer entitlements?

5. You have expanded from drawback into customs brokerage and IEEPA tariff refunds. How do you think about focus versus breadth at this stage — are these natural upsells to existing customers or a deliberate effort to become a full-stack trade compliance platform?

6. What is your customer acquisition strategy — inbound driven by content and tariff awareness, outbound to CFOs and supply chain executives, or through partnerships with freight forwarders, customs brokers, and trade attorneys?

7. The TechCrunch article from 2024 describes you as a hardware procurement company — a very different description than duty drawback. Can you explain the pivot and what you learned from the original hardware procurement angle that informed your current direction?

8. Drawback has a three-to-five year lookback window. What is your strategy for recovering historical entitlements from new customers as an initial value demonstration, and how does that affect your revenue recognition and cash flow?

9. What is the minimum import duty spend at which a company has enough drawback entitlement to make it worth engaging Forge? What portion of your total addressable market falls below that threshold?

10. Several large freight forwarders and customs brokerages are adding drawback services. What is your defense against a Flexport or C.H. Robinson deciding that drawback automation is worth building or acquiring?
