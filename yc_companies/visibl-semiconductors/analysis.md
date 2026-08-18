# Visibl Semiconductors -- Investment Memo

**Batch:** W26 | **Stage:** Pre-Seed | **Team:** 2 | **Location:** San Francisco
**Founders:** Bryce Neil (CEO), Jordon Kashanchi (CTO)
**Website:** https://visiblsemi.com

---

## 1. Industry Reality and Underlying Pain

Custom silicon is one of the highest-leverage investments a hardware company can make -- a chip designed for a specific application can deliver 3-10x improvements in power efficiency, performance, form factor, and bill of materials cost vs. off-the-shelf alternatives. Yet custom chip development has historically been accessible only to companies with billion-dollar valuations and dedicated silicon engineering organizations. The structural barriers are fourfold:

1. **Cost:** Traditional ASIC development requires millions of dollars in engineering labor, EDA software licenses, IP block licensing, and foundry tape-out fees before a single chip ships.
2. **Timeline:** The standard path from chip architecture through verification, tape-out, and production delivery takes 18-36 months -- an eternity for robotics, IoT, and edge AI product roadmaps.
3. **Talent:** Chip design expertise is concentrated at Intel, Arm, Qualcomm, and Apple. Startups and mid-market hardware companies cannot hire chip engineers competitively.
4. **Risk:** A single respin due to a design error can cost millions and add 12 months. This risk profile is acceptable for Apple at iPhone scale; it is existential for a 50-person robotics company.

The result: the vast majority of hardware companies in robotics, drones, industrial automation, IoT, and edge AI use off-the-shelf chips that are not optimized for their product requirements. They pay a permanent product tax in every unit shipped.

---

## 2. Why This Problem Deserves a Company Now

Two structural changes make this the right moment for an AI-native chip design house.

First, AI-assisted EDA (electronic design automation) is compressing the most time-intensive phases of chip development. AI can assist with architectural exploration, RTL generation, formal verification, and timing closure -- dramatically changing the leverage ratio: a small, expert team with AI tools can cover the design surface area that previously required a 50-person organization.

Second, the addressable market is expanding rapidly. The robotics industry is at an inflection point -- manipulation, mobility, and inspection robots are moving from research labs to factory floors, and cost-competitive unit economics require custom silicon at meaningful production volumes. Drones, industrial sensors, edge AI chips, and IoT devices face the same pressure. The companies building these products are typically 20-200 person teams previously priced out of the custom chip market.

Visibl's thesis: AI changes the economics sufficiently to serve this previously inaccessible market -- not by commoditizing chip design, but by enabling a small, expert team to do end-to-end chip development at a price point and timeline that mid-market hardware companies can absorb.

---

## 3. What Customers Did Before

Hardware companies needing custom silicon faced three inadequate paths:

1. **Sign a contract with an incumbent (Broadcom, Marvell, MediaTek):** Minimum engagement sizes are typically $5M+ and they prioritize large-volume customers. Smaller customers get deprioritized.
2. **Hire a traditional design house (Einfochips, GlobalLogic, Aricent):** $2M-$10M per engagement and 18-36 months. The cost and timeline make this inaccessible for early-stage hardware companies.
3. **Ship with off-the-shelf chips (FPGAs, merchant SoCs):** Faster and cheaper to start, but FPGAs are expensive at volume and merchant SoCs have excess features. Companies pay a permanent BOM cost premium and accept performance compromises in every unit shipped.

---

## 4. Product Mechanics

Visibl handles the full chip development path end-to-end:

1. **Architecture and design:** Visibl defines chip architecture based on application requirements (compute workload, power envelope, interface requirements, target process node). AI tools assist in architectural exploration and RTL design.
2. **Verification:** Functional verification is where traditional design houses spend the most engineering time. Visibl uses AI-assisted verification flows to compress this phase significantly.
3. **Foundry management:** Visibl manages the relationship with foundries (TSMC, GlobalFoundries, or equivalent) and handles tape-out, DRC/LVS sign-off, and production management.
4. **Production:** Post-tape-out, Visibl manages test insertion, packaging, yield analysis, and production ramp.

The claimed 5x speed improvement over legacy design houses is the core commercial differentiator -- reducing 18-36 months to approximately 4-7 months changes the risk profile for hardware companies considering custom silicon.

Target markets: robotics, drones, industrial automation, IoT, and edge hardware companies historically priced out of custom silicon.

---

## 5. Key Wedge and Differentiation

The team's technical pedigree is the strongest near-term wedge. Jordon Kashanchi designed digital logic and microarchitecture for next-generation custom AI silicon at Microsoft, built AI accelerators and autonomous vehicle hardware at Arm, and worked in graphics at Intel. He holds an MS in ECE from UT Austin and is published in PNAS and ACM. This is not a software team building tooling around chip design; this is a chip designer building an AI-native design process.

Bryce Neil brings the systems integration and production side -- experience building production software and data systems for Deloitte's OmniaAI and healthcare environments that operate in high-reliability contexts. The combination of deep chip design expertise (Jordon) and production systems plus business execution (Bryce) is the right pairing for a services business that must deliver reliable outcomes on tight timelines.

The stated 5x speed advantage fundamentally changes the build vs. buy calculation for hardware companies. At $5M and 30 months, custom silicon is an option only for late-stage companies. At $1M and 6 months, it becomes viable for Series A and B hardware companies.

---

## 6. Customer Profile

**Primary:** Series A to Series C hardware companies in robotics, drones, industrial automation, and edge AI with production volumes that make custom silicon economics compelling (typically 10,000+ units per year). These companies have validated product-market fit and are optimizing unit economics for scale.

**Secondary:** Larger OEMs and industrial equipment manufacturers who need custom chips for cost reduction at established production volumes but lack an internal silicon engineering organization.

**Disqualifying profile:** Pre-seed hardware companies without established production volume requirements. Custom silicon is a premature optimization at that stage.

**Buying decision:** CEO and VP Engineering or CTO. Custom chip development is a strategic decision involving the full executive team and often a board-level discussion about capital allocation.

---

## 7. Business Model and Pricing

Chip design houses typically use one of two models:

1. **Fixed-fee project contracts:** A single payment for the complete design-to-production deliverable. Traditional design houses charge $2M-$10M; Visibl would need to price significantly below this to justify the value proposition while maintaining margin.
2. **Royalty model:** A lower upfront fee combined with per-unit royalties on chips produced. This aligns Visibl's incentives with customer success but creates lumpy, long-tailed revenue.

A hybrid is most likely: a fixed project fee for design services (positioning at $500K-$2M given the 5x cost reduction claim), with optional ongoing production management fees. Production volumes at scale could enable a small per-unit royalty.

The business model challenge: design services businesses are inherently human-capital-intensive. Visibl's AI-native process is the answer -- if AI tools genuinely compress engineering hours by 5x, the company can handle more engagements per engineer, improving gross margin.

---

## 8. Competitive Landscape

**Traditional design houses:**
- **Einfochips (Arrow Electronics), GlobalLogic (Hitachi), Aricent:** Large, full-service design houses. High cost, long timelines, strong OEM relationships. Visibl competes on cost and speed.
- **Boutique design houses:** Many exist but few are AI-native or focused on the mid-market hardware segment that Visibl targets.

**AI-in-EDA companies:**
- **Cadence AI, Synopsys.AI:** EDA software vendors adding AI to their tools. These sell to chip engineers, not to hardware companies without chip engineers.
- **Internal lab tools (ChipNemo at Meta):** Not full-service design houses; they assist internal engineers rather than serving external clients.

**Key competitive risk:** A well-capitalized competitor -- a traditional design house aggressively adopting AI EDA tools -- could compress timelines and costs without needing Visibl's approach. The window for differentiation through AI-native process may be 2-4 years before incumbents close the gap.

---

## 9. Expansion Path

**Near-term:** Complete first 2-3 paid engagements to prove the timeline and cost claims. Each successful chip delivery is a reference customer that de-risks the business model for the next engagement.

**Medium-term:** Build a template library of validated design blocks (interface IPs, memory controllers, common compute blocks) that reduce engineering time for new engagements -- leverage similar to software reuse in software development.

**Long-term:** Visibl's vision of making custom silicon as accessible as custom software implies a platform direction -- a self-serve design portal where hardware companies specify requirements and receive verified design deliverables. This transforms the business from a services company into a platform business with significantly better margins.

**Vertical specialization:** Robotics and autonomous systems are the clearest first vertical. The power/performance/size constraints are severe, production volumes are growing, and Jordon's autonomous vehicle hardware background at Arm is directly relevant. Going deep in robotics before expanding generates reference customers in the highest-growth hardware segment.

---

## 10. What Is Missing from Public Data

1. **First customer:** With a team of 2 and a W26 batch, Visibl is pre-revenue or very early revenue. Whether they have signed a first engagement -- even a paid pilot -- is the single most important data point.
2. **Specific timeline and cost evidence:** The 5x faster claim is stated but not sourced. Has any engagement been completed, and how does actual timeline compare to legacy design house quotes for the same specifications?
3. **Foundry relationships:** Custom chip production requires established relationships with TSMC, GlobalFoundries, or similar foundries. These take years to build and come with minimum volume commitments. Does Visibl have these in place?
4. **AI tooling specifics:** Which AI EDA tools are being used -- licensed commercial tools, proprietary internal builds, or a combination? The competitive moat depends substantially on whether Visibl's process advantage is replicable.
5. **Capital requirements for first tape-out:** A single tape-out on a modern process node costs $500K-$5M in foundry fees alone. How does Visibl structure this risk -- does the customer bear foundry costs, or does Visibl absorb them?
6. **Respin liability model:** If a chip design has errors requiring a respin, who bears the cost? This is the primary risk management question for any custom chip engagement.

---

## 11. Founder Interview Questions

1. Have you completed any paid chip design engagements to date -- even a pilot or partial engagement -- and if so, what were the actual timeline and cost outcomes compared to your 5x faster claim?

2. Custom chip tape-outs on modern process nodes cost $500K-$5M in foundry fees alone. How do you structure the customer agreement around foundry costs, and who bears the respin risk if there is a design error?

3. Jordon's background is deep in AI accelerators and autonomous vehicle hardware. Which specific AI EDA tools are you using, and how much of your process advantage comes from commercial AI EDA tooling vs. proprietary internal tools?

4. Foundry relationships with TSMC and GlobalFoundries typically require multi-year cultivation and minimum volume commitments. What is your current foundry access situation, and through what mechanism do your first customers access the production line?

5. Your 5x speed claim implies reducing 18-36 months to 4-7 months. What are the three specific phases of chip development where you achieve the greatest compression, and what is the mechanism in each?

6. The robotics, drones, and industrial IoT markets are your stated targets. Which specific customer profile is your first ideal customer, and do you have any LOIs or pilot agreements from that customer type?

7. A traditional design house engagement runs $2M-$10M. What is your target price point for a first engagement, and what gross margin do you expect at that price given your current team size?

8. What happens if a customer's chip design requires a respin after tape-out -- who pays for the additional foundry fees, and how does this affect your customer relationship and revenue model?

9. As AI EDA tools improve and traditional design houses adopt them, your timeline and cost advantages may compress over 3-5 years. What is your long-term moat beyond being earlier to AI-native design process?

10. You are a team of 2 taking on engagements that traditionally require 20-50 engineers. What is your honest assessment of the engineering hour limit on your current capacity, and what triggers your first key hires?
