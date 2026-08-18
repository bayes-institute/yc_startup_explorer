# Investment Memo: Emobi

**Batch:** YC W22
**Date of Analysis:** August 2026
**Analyst:** VC Research Team

---

## 1. Company Snapshot

Emobi is a unified infrastructure platform for EV charging, providing interoperability, automated billing, and cybersecurity across fragmented North American charging networks. The platform consists of three products: Emobi Hub (API aggregation for EV service providers and charge point operators), JustPlug (cloud-based ISO 15118 Plug and Charge enabling secure automated charging without hardware upgrades), and a pricing and reconciliation layer. As of August 2026, Emobi integrates 140,000+ EV chargers across 30+ networks in the US and Canada, is recognized as the largest EV charging ecosystem in North America, and is trusted by the Department of Energy and Department of Transportation. Founded 2020, YC W22, headquartered in San Francisco, team of 9.

---

## 2. Problem

The EV charging landscape in North America is structurally fragmented. Dozens of charge point operators (CPOs) -- ChargePoint, EVgo, Blink, Electrify America, Tesla Supercharger (now open), and hundreds of regional operators -- each run proprietary networks with incompatible protocols, billing systems, and authentication methods. This creates three interlocking problems:

1. **For EV drivers:** A driver may need 5-10 different apps, memberships, and payment methods to charge across networks. The experience is unreliable and friction-heavy, directly suppressing EV adoption.
2. **For fleets and automakers:** Building roaming access to multiple networks requires separate commercial agreements, technical integrations, and ongoing reconciliation with each CPO -- prohibitively complex for any company wanting comprehensive charging coverage.
3. **For CPOs:** Chargers sit idle because they are only accessible to customers of that specific network. Cross-network roaming agreements are expensive to negotiate and maintain bilaterally.

The cybersecurity dimension is compounding: vehicle-to-grid (V2G) communications, Plug and Charge protocols, and network management systems are high-value attack surfaces. Existing solutions were not designed with security as a first principle.

---

## 3. Solution

Emobi provides three complementary infrastructure layers:

**Emobi Hub for EMSP (EV Mobility Service Providers):** A single API integration providing access to 140,000+ chargers across 30+ networks. Eliminates bilateral network agreements, accelerates go-to-market for new EV apps, and simplifies cross-network billing and reconciliation.

**Emobi Hub for CPO (Charge Point Operators):** A cost-free integration that connects CPO charger networks to broader customer bases. Increases charger utilization without requiring CPOs to build their own roaming infrastructure.

**Emobi JustPlug:** A cloud-based implementation of ISO 15118 Plug and Charge -- the industry standard for automatic, secure charging authentication. JustPlug works on legacy vehicles and chargers without hardware or firmware upgrades, which is the critical differentiator: every competing implementation requires hardware modification. Two provisional patents cover this approach. Emobi also operates research labs in San Francisco (Interoperability Lab, JustPlug Center) and Juno, Florida (V2G Lab).

---

## 4. Market

The EV charging infrastructure market is one of the largest infrastructure build-outs in history. The US alone is deploying tens of billions in charging infrastructure under federal programs (NEVI, IRA). The total EV charging services market is projected to reach $100B+ by 2030. Emobi's revenue model sits at the intersection of every transaction across the networks it aggregates -- effectively a toll on EV charging commerce in North America. Network effects are strong: more CPOs joining the Hub increases value for EMSPs, and more EMSPs increase revenue for CPOs, creating a two-sided marketplace dynamic. Government contracts with DoE and DoT provide stable baseline revenue and serve as reference customers for enterprise procurement.

---

## 5. Traction

- **140,000+ EV chargers integrated** across 30+ networks -- the largest EV charging ecosystem in North America by stated coverage.
- **15+ enterprise customers** including EV automakers, fleet operators, app developers, navigation systems, and government agencies.
- **Department of Energy and Department of Transportation** as institutional customers -- significant for both revenue stability and regulatory credibility.
- **Two provisional patents** on JustPlug technology.
- **Three research lab facilities** across two states, indicating capital investment in technical infrastructure.
- Government backing is a notable signal in a heavily regulated, policy-driven market.

---

## 6. Business Model

Emobi's revenue model is multi-layered:

- **Transaction fees:** A per-session or per-kWh fee on charging sessions routed through Emobi Hub. At 140,000 chargers and growing EV adoption, this is a high-volume, recurring revenue stream.
- **API subscription fees:** Tiered subscription pricing for EMSP access to the Hub (usage-based and bundled plans).
- **CPO integration:** Revenue-share or performance-based compensation as charger utilization increases.
- **JustPlug licensing:** The ISO 15118 implementation may carry per-vehicle or per-OEM licensing revenue.
- **Government contracts:** Project-based revenue from DoE and DoT engagements.

The business is fundamentally a marketplace/infrastructure play: as EV adoption grows, transaction volume grows without proportional cost increases -- a highly scalable model.

---

## 7. Team

**Lin Sun Fa (CEO and Founder):** Cybersecurity degree from Purdue University. Previously Global Director of Operations at Solar Chapter, a World Bank-affiliated non-profit operating in clean energy. His cybersecurity expertise informs both the JustPlug architecture and Emobi's differentiation from less security-conscious competitors. His non-profit background suggests mission alignment and relationship capital in the government and policy ecosystem.

The 9-person team is lean for the scope of infrastructure Emobi manages. YC group partner is Gustaf Alstromer, one of YC's most experienced growth partners (former Airbnb growth lead), suggesting YC is actively backing Emobi's marketplace growth strategy.

---

## 8. Competitive Landscape

- **Greenlane / Hubject / Gireve:** European roaming clearing houses expanding into North America. More established internationally but slower to adapt to US regulatory specifics.
- **ChargePoint Roaming / ROEV:** ChargePoint's own roaming network with significant coverage, but designed to keep traffic on ChargePoint-branded infrastructure.
- **Electrify America and EVgo:** Major CPOs with roaming agreements but primarily bilateral and fragmented.
- **OEM-native solutions (Tesla, GM, Ford):** Vehicle manufacturers building their own charging networks. Emobi's JustPlug specifically targets legacy vehicles and non-Tesla chargers.

Emobi's competitive advantages: hardware-agnostic JustPlug implementation (no competitor matches legacy compatibility), government institutional relationships (DoE/DoT endorsement), and the breadth of 30+ network integration in a market where competitors typically have bilateral agreements with 5-10 networks.

---

## 9. Risks

- **Regulatory dependency:** EV charging infrastructure policy (NEVI funding, ISO 15118 mandates, cybersecurity requirements) shifts with administrations. A rollback of EV mandates or NEVI funding would slow market growth.
- **Network consolidation:** Major CPOs merging or partnering directly could reduce Emobi's negotiating leverage and intermediary value.
- **Team thinness:** 9 people managing 140,000+ chargers across 30+ networks is a significant operational concentration risk.
- **Capital intensity:** Building and maintaining research labs, government relationships, and broad network integrations requires ongoing capital investment before transaction volume scales to profitability.
- **Patent defensibility:** Two provisional patents provide temporary protection, but the JustPlug approach may face invalidation challenges from well-resourced OEMs.
- **OEM direct integration risk:** If major automakers decide to build their own ISO 15118 infrastructure, the addressable TAM for JustPlug narrows.

---

## 10. Investment Thesis

Emobi has quietly built the most comprehensive EV charging integration layer in North America while operating below the radar of most infrastructure investors. The 140,000-charger coverage figure is not a roadmap promise -- it is operational today. Government backing from DoE and DoT is the kind of institutional validation that takes years to earn and cannot be replicated quickly. The JustPlug technology -- ISO 15118 Plug and Charge without hardware modification -- solves the most practical barrier to widespread adoption of secure automated charging, and the hardware-agnostic approach is a genuine technical differentiation. The CEO's cybersecurity background positions Emobi correctly for the regulatory trajectory: as grid-connected EV charging becomes critical infrastructure, cybersecurity compliance will move from voluntary to mandatory, and Emobi is already there. This is an infrastructure-as-marketplace bet on EV charging becoming as essential as payment rails -- and Emobi is positioning to be the Visa network for EV charging transactions in North America.

---

## 11. Key Metrics to Track

- Total charging sessions processed monthly and MoM growth rate
- Revenue per session and blended take rate
- EMSP and CPO customer count and churn
- JustPlug-enabled vehicle/charger pairs activated
- Government contract pipeline and renewal rate
- Network coverage expansion (chargers and network partners)

---

## 10 Questions for the Founders

1. What is the current monthly transaction volume (charging sessions) processed through Emobi Hub, and what is the revenue per session?
2. The DoE and DoT are listed as institutional customers -- what is the nature and scale of these contracts, and are they renewable/expandable?
3. JustPlug claims compatibility with legacy vehicles and chargers without hardware modification -- what are the technical boundaries of this claim, and which vehicle/charger combinations are currently in production use?
4. What is the status of the two provisional patents, and have you had any IP challenges from OEMs or competitors?
5. How does Emobi handle cybersecurity incidents in the charging network -- is there a defined incident response process, and has there been any production security event?
6. What is the commercial structure with CPOs for Hub integration -- is it revenue-share, flat fee, or free, and how do you monetize the CPO side of the marketplace?
7. With 9 people managing 140,000+ chargers, what is the architecture that allows this -- how much of the integration and monitoring is automated versus manually managed?
8. How exposed is Emobi to changes in federal EV policy (NEVI funding, ISO 15118 mandates) -- what is the business in a scenario where federal EV infrastructure spending contracts by 50%?
9. What is your strategy for the Tesla network -- now that Tesla Superchargers are open to non-Tesla vehicles, are they accessible through Emobi Hub?
10. What does the V2G Lab in Florida suggest about your product roadmap -- is Emobi building toward vehicle-to-grid as a revenue product, and on what timeline?
