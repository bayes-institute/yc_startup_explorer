# Norra — Investment Memo

**Batch:** F25 (Fall 2025) | **Stage:** Pre-seed | **Location:** New York City, NY | **Team:** 2 | **GP:** David Lieb

---

## 1. Industry Reality and Underlying Pain

The United States spends approximately $80 billion per year on durable medical equipment — beds, concentrators, wheelchairs, infusion pumps, ventilators, and hundreds of other asset types — across hospital systems, post-acute care facilities, nursing homes, and home health settings. Nursing facilities alone represent a large slice of this spend, and they operate in an environment where margin pressure is severe (Medicaid reimbursement rates, staffing costs, regulatory burden) and operational waste is chronic.

The equipment waste problem is staggering: Norra cites $15 billion in annual waste from medical equipment mismanagement. This figure is plausible given the known pathologies:
- Equipment sits idle in storage rooms while clinical staff believes there is a shortage and rents additional units from vendors
- Expensive equipment (concentrators at $800-$1,500 each, specialty beds at $2,000-$8,000) is lost between patient discharges and admissions — sometimes found months later in incorrect rooms
- Maintenance cycles are missed because there is no system tracking when a piece of equipment was last serviced
- Rental equipment continues to be billed long after it was returned, because the return was not properly documented
- Purchasing decisions are made based on gut feel and request volume rather than actual utilization data

Nursing facilities are structurally disadvantaged: they are equipment-intensive, operate on thin margins, have high staff turnover (which destroys institutional knowledge), and often lack the IT infrastructure that large hospital systems have invested in.

---

## 2. Why This Problem Deserves a Company Now

The timing argument is driven by four factors:

- **BLE and RFID tags are now cheap enough to track every asset**: A Bluetooth Low Energy tag costs under $5 at scale. Attaching a tracker to every bed and concentrator is no longer capital-prohibitive — it is an operational decision.
- **AI agents can process operational data in real time**: Continuous location data from physical trackers combined with LLM-based reasoning enables the system to proactively surface anomalies — an idle concentrator, a bed that has not moved in 14 days — without requiring manual data review.
- **Post-pandemic healthcare finance pressure is at a peak**: The combination of COVID-era labor cost inflation, reduced occupancy, and Medicaid reimbursement uncertainty has pushed nursing facility operators to scrutinize operational expenses more carefully than at any prior point.
- **Regulatory pressure on documentation is increasing**: CMS audits increasingly require nursing facilities to document asset maintenance and readiness — a use case where a digital asset record creates direct compliance value beyond operational efficiency.

---

## 3. What Customers Did Before

Nursing facilities have historically managed medical equipment through:
- **Paper-based tracking logs**: Clipboards at nurse stations where staff log equipment movements — a system that fails immediately when staff turnover is 50-100% annually
- **Enterprise RTLS systems designed for large hospitals**: Systems from Zebra, Stanley Healthcare, or Midmark cost $500,000-$2M+ to implement and are designed for large campuses, not 100-bed nursing facilities
- **Vendor-managed rental contracts**: Many facilities partially outsource the problem by relying on equipment rental companies to track their own inventory — but this does not address the facility's owned equipment or cross-vendor coordination
- **Physical inventory counts**: Annual or quarterly manual walks through the facility — labor-intensive, immediately out of date, generating no ongoing visibility
- **Departmental silos**: Nursing staff, biomedical engineering, and purchasing maintain separate records that are never reconciled into a single view

---

## 4. Product Mechanics

Norra's system is a hardware-software combination:

**Hardware layer**: Proprietary "smart tags" attached to medical equipment. These tags communicate location, status, and movement context to a facility-wide network (BLE beacons, RFID, or UWB-based room-level location — architecture not fully disclosed publicly).

**Software platform**:
- **Asset visibility module**: Real-time room-level location of every tagged asset; movement history; availability and readiness status in a live facility view
- **Utilization module**: Aggregated usage data distinguishing idle from active equipment; utilization evidence for capital purchase decisions and rental return decisions
- **Maintenance module**: Service records attached to each asset; readiness context; activity history for operational review and compliance audits
- **AI agents**: The AI layer surfaces anomalies, flags idle assets, identifies maintenance needs, and recommends actions without requiring manual data review

The stated outcome framework: eliminate the $15B in annual equipment waste through reduced equipment loss, optimized rental returns, improved maintenance scheduling, and data-driven purchasing.

---

## 5. Key Wedge and Differentiation

Norra's wedge is the **nursing facility segment specifically** — the underserved middle of the healthcare spectrum. Hospital systems with 500+ beds have often deployed expensive RTLS. The home health market is fragmented and equipment-light. Nursing facilities — 50-300 beds, equipment-intensive care, thin margins, high staff turnover — have been too small for enterprise RTLS and too large for manual tracking to work.

By designing for this specific customer size and workflow (simpler install, simpler UX, lower price point), Norra can be the affordable, purpose-built option for a market underserved by both enterprise vendors (too expensive, too complex) and pure-software vendors (no hardware layer means no real-time tracking).

The proprietary tag hardware is a moat: once tags are attached to every piece of equipment and staff are trained, switching costs are high. The data layer — historical utilization patterns, maintenance records, audit trails — becomes more valuable over time and is non-portable. The CEO's 1,000+ hours observing healthcare operations firsthand is a meaningful insight advantage over competitors building without that domain immersion.

---

## 6. Customer Profile

**Primary buyer**: Director of Operations, VP of Facilities, or CFO at a nursing facility or post-acute care operator. The economic buyer is the person responsible for capital equipment budgets and operational costs — in a 100-bed facility, often the Administrator or Executive Director directly.

**Key characteristics**:
- Facilities with 50-300 licensed beds
- Independent operators or small regional chains (3-20 facilities) too small to have dedicated biomedical engineering teams
- Facilities experiencing acute pain: a recent inventory audit revealing significant losses, a vendor audit flagging over-billing, or a CMS survey citing documentation gaps
- Geographic concentration initially in Northeast or Southeast US where post-acute care facility density is highest

**Multi-facility operators** (chains of 5-50 nursing facilities) are the ideal enterprise customer — centralized purchasing authority, meaningful aggregate contract value, and disproportionate benefit from cross-facility visibility that enables equipment rebalancing between locations.

---

## 7. Business Model and Pricing

Pricing is not publicly disclosed. The likely model for a hardware-plus-software B2B health tech company:

- **Hardware**: One-time tag cost per asset ($5-$15/tag at scale) plus network infrastructure
- **Software SaaS**: Monthly or annual subscription per facility, tiered by bed count or number of tagged assets
- **Estimated range**: A 100-bed facility with 500 tagged assets might pay $2,000-$5,000/month for the combined hardware-depreciation-plus-software package

The ROI story is compelling: if Norra saves a 100-bed facility $150,000/year in equipment waste, a $36,000-$60,000 annual contract represents a 2.5-4x ROI. Recurring revenue is strong because the tracking value is ongoing — there is no moment at which a facility completes its asset management problem and no longer needs the system.

---

## 8. Competitive Landscape

| Player | Target Market | Gap vs. Norra |
|---|---|---|
| Stanley Healthcare (Hubell) | Large hospital RTLS | Enterprise pricing ($500K-$2M+); too expensive for nursing facilities |
| Zebra Technologies | Hospital supply chain and asset tracking | Designed for large hospital logistics; not nursing-facility-native |
| Midmark | Clinical workflow and asset management | Hospital-focused; limited post-acute capability |
| CenTrak | Hospital RTLS | Same enterprise-size mismatch |
| Censis Technologies | Surgical instrument tracking | Different asset category |
| Manual and paper systems | The default in post-acute | Status quo; the real competition |

The post-acute and nursing facility segment is genuinely underserved by technology. The competitive moat Norra needs to build is customer density in the segment before a well-funded incumbent decides to build a cheaper offering — or before Zebra or Stanley launches a simplified product targeting the same market.

---

## 9. Expansion Path

**Phase 1**: Prove the model in nursing facilities — likely starting with small regional chains in the NYC metro area (founder proximity) where personal relationships enable early sales.

**Phase 2**: Expand up-market into broader post-acute care (skilled nursing facilities, inpatient rehabilitation, long-term acute care hospitals) — larger average contract values and stronger ROI documentation requirements.

**Phase 3**: Move into the broader health system context — community hospitals and critical access hospitals that share the same equipment chaos as nursing facilities but with larger budgets.

**Phase 4**: Platform expansion — once Norra owns the asset tracking layer, additional modules become natural: preventive maintenance scheduling, vendor contract management, regulatory compliance documentation, and EHR system integration (Epic, PointClickCare) to correlate equipment usage with patient outcomes.

The data network effect is powerful: as Norra aggregates utilization data across many facilities, it can provide benchmarking ("your concentrator utilization is 20% below facilities of similar size") that drives upsell and creates defensibility.

---

## 10. What Is Missing from Public Data

- Pricing structure — not disclosed; critical for understanding unit economics and sales cycle dynamics
- Current customer count and ARR — no public traction data
- Tag hardware details — BLE vs. UWB vs. RFID; accuracy at room-level vs. zone-level; battery life and replacement cost
- Integration with PointClickCare — the dominant EHR in nursing facilities; whether Norra integrates and whether it requires the facility's IT vendor to cooperate
- CMS compliance positioning — whether the platform has been tested against CMS survey requirements for equipment documentation
- Team composition — with 2 people, the split between hardware, software, and sales capacity is unclear
- Specific customer discovery insights — what Ben Rubin's 1,000+ hours of observation produced as product insight beyond the general waste problem

---

## 11. Founder Interview Questions

1. Ben, you have spent 1,000+ hours in hospitals and nursing facilities. What is the specific operational moment — the pain point you observed — that convinced you there was a company here, and how did that shape the product architecture?
2. What is your current ARR and how many facilities are live on the platform today?
3. The hardware layer (smart tags) creates upfront cost for the customer and supply chain complexity for you. Who manufactures the tags, what are your unit economics at current volume and at 10x volume, and how do you handle tag failure or loss?
4. PointClickCare is the dominant EHR in nursing facilities and controls much of the operational workflow. Do you integrate with it, and if so, how did you navigate their partnership ecosystem?
5. Nursing facilities often have outdated IT environments with no dedicated IT staff. How does Norra install without requiring significant IT lift from the customer?
6. The $15B waste figure is striking. Where does that number come from, and what is your documented evidence of waste reduction from your current customer base?
7. Your primary competition is the status quo (paper and spreadsheets). What is the sales objection you hear most often from administrators who are not yet sold, and how do you overcome it?
8. David Lieb led Google Photos before joining YC — what specifically has his expertise contributed to your product or go-to-market strategy?
9. Multi-facility chains are the ideal customer for scale and cross-facility visibility. Have you won any multi-facility deals, and what does the multi-facility sales motion look like compared to single-facility?
10. If a well-funded competitor (Zebra, Stanley Healthcare) decided to build a simplified lower-cost version of your product specifically targeting nursing facilities tomorrow, what is the moat you have built that protects your position?
