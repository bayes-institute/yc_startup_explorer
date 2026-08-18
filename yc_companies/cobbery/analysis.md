# Investment Memo: Cobbery

**Date:** August 2026
**Batch:** YC S22 | **Stage:** Seed/Post-YC | **Sector:** AI, LegalTech, B2B SaaS | **Location:** San Francisco, CA

---

## 1. Executive Summary

Cobbery builds AI litigation agents for law firms, staffing a persistent agent called Gene on every legal matter. Born out of direct experience in 9-figure litigation, the product handles hypothesis testing, document analysis, contradiction detection, and case strategy synthesis. This work typically costs firms millions in billable associate hours and expert fees. The company pivoted into legal AI from a prior gaming product (Tangia), bringing a technically experienced team into a market with extraordinary unit economics. The security posture -- air-gapped AI, SOC 2, isolated per-matter infrastructure -- is notably enterprise-grade for an early-stage company. The primary challenges are winning trust from risk-averse law firm buyers and maintaining differentiation as legal AI commoditizes.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Cobbery |
| Website | cobbery.com |
| Founded | 2020 |
| Batch | YC S22 |
| Team Size | 4 |
| HQ | San Francisco, CA |
| Prior Product | Tangia (gaming monetization) |

Gene is the core product: an AI litigation agent that lives on a matter from intake through trial. Gene collaborates with trial leads on strategy, maintains a single source of truth for the case record, and proactively flags when new facts support or undermine trial themes. A companion agent layer handles hypothesis testing before expert witnesses are engaged.

---

## 3. Problem

Complex litigation -- particularly 9-figure commercial disputes -- involves staggering information asymmetry and administrative burden. Trial teams must synthesize massive document productions, coordinate across specialists, and maintain consistent case strategy across months or years. Expert fees alone can run USD 1-5M per matter, and the time required for associates to review documents, chase hypotheses, and prepare depositions is a major driver of litigation cost. When a junior associate leaves or a team rotates, institutional knowledge of the case evaporates. The result is inconsistency, redundancy, and preventable strategic errors.

---

## 4. Solution

Gene is deployed as a persistent, matter-specific AI agent with four core capabilities:

- **Case Strategy Layer:** Collaborates with the trial lead to establish trial themes early.
- **Single Source of Truth:** Maintains a live repository of the record, production documents, case facts, and strategy.
- **Proactive Intelligence:** Flags new documents or facts that strengthen or weaken trial themes, identifies appellate issues early, and predicts opposing counsel moves.
- **Hypothesis Testing:** Before an expert bills an hour, Cobbery agents test theories. Experts review finished findings rather than doing exploratory work.

Security: air-gapped AI, SOC 2 compliance, fully isolated per-matter infrastructure. The Cobbery team cannot view client files or Gene conversations.

---

## 5. Market Opportunity

The US legal services market is approximately USD 400B annually. Key addressable spend:

- Expert witness fees: USD 5-15B annually in the US, a significant portion of which is exploratory.
- Associate hours on document review: legal AI tools targeting this category compete for an estimated USD 10B+ annual TAM.
- Market timing: major law firms have materially increased AI tool budgets since 2024. General Counsel offices face pressure to reduce outside counsel costs.

Positioning at the highest-complexity, highest-value matters enables premium pricing and strong ROI proof points that can cascade down-market over time.


---

## 6. Business Model

Pricing is not publicly disclosed. Given the enterprise legal market, likely structures include:
- **Per-matter fee:** Scaled by document volume or matter complexity.
- **Outcome-based pricing:** A percentage of cost savings generated from reduced expert spend or associate hours.
- **Annual firm-wide license:** Covering all matters above a threshold size, similar to e-discovery software.

The expert fee displacement story is particularly powerful. If Cobbery saves USD 500K in expert exploratory work on a single matter and charges USD 50K, the ROI is self-evident. The "save 10x what you pay" framing is the gold standard for enterprise legal software.

---

## 7. Traction and Metrics

No publicly disclosed customer count, ARR, or specific client names. The company has been operating since 2020 and has been through YC S22, suggesting meaningful time in market. The pivot from Tangia (gaming monetization) means legal AI traction is likely more recent, potentially 2024-2025. The depth of the product -- SOC 2 certification, air-gapped architecture, per-matter isolation -- signals real enterprise customer conversations that drove these requirements. The framing "born out of 9-figure litigation" implies at least one significant real-world deployment.

---

## 8. Competitive Landscape

| Competitor | Approach | Weakness vs. Cobbery |
|---|---|---|
| Harvey | General-purpose legal AI | Not matter-persistent; no hypothesis-testing agent layer |
| Casetext (Thomson Reuters) | Legal research AI | Research-focused, not litigation strategy |
| Relativity | E-discovery platform | Document management, not strategy synthesis |
| Everlaw | Litigation platform | No proactive strategic intelligence |
| CoCounsel | AI legal assistant | Breadth over depth; not built for complex litigation |

Cobbery is built specifically for high-stakes, multi-year litigation where strategic continuity, hypothesis testing, and expert coordination are the dominant cost drivers. General-purpose legal AI tools do not address this workflow.

---

## 9. Team

**Dan Goodman -- Co-Founder.** Self-described as "chronically nerd sniped." Co-founded Tangia (gaming monetization), demonstrating prior product and company-building experience. Limited public litigation domain profile.

**Alex Pickett -- Co-Founder.** Computer engineer, background in gaming technology from the Tangia era. Describes himself as a fan of building cool things and Freakonomics. Limited public profile.

**Assessment:** The credentials are thinner than expected for an enterprise legal AI company targeting BigLaw. The pivot history (gaming to legal AI) raises questions about domain depth. The "born out of 9-figure litigation" claim implies either undisclosed founder legal background or a close advisor/customer relationship. This is the primary team-related concern and warrants direct investigation into how the founders developed litigation domain expertise.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Team legal domain credibility unclear | High | Investigate founding story; identify legal advisors or early customers |
| Pivot history raises focus concerns | Medium | Company appears committed to legal AI post-YC |
| Harvey and incumbents moving up-market | High | Matter-persistent, security-first architecture is a genuine differentiator |
| Law firm sales cycles of 12-18+ months | Medium | Enterprise legal is a long-game market; requires significant runway |
| AI hallucination risk in high-stakes litigation | High | Air-gapped architecture and expert credibility-attach model reduce risk |
| Small team (4) for enterprise sales | Medium | Must hire enterprise sales talent quickly post-funding |

---

## 11. Investment Recommendation

**Verdict: Cautious Interest -- Strong Product Insight, Team Credentials Require Validation**

Cobbery is attacking the right problem at the right time with a product architecture that reflects genuine understanding of how high-stakes litigation works. The hypothesis-testing-before-expert-billing model is a novel value proposition that could unlock enormous cost savings for sophisticated litigation buyers. The security posture reflects real customer discovery. However, the team's public profiles do not convey deep litigation domain expertise, and the gaming technology pivot raises questions about how the founders developed that expertise.

**Recommended action:** Conduct deep founder interviews focused on the litigation domain origin story. Speak to 2-3 law firm contacts. If founders can credibly explain their domain acquisition path and produce at least one reference customer, consider a seed investment.

---

## Founder Questions

1. Walk us through the "born out of 9-figure litigation" origin story. Who were the litigants, what was the matter type, and how did you come to be involved? What specific gap in the litigation workflow did you personally observe?

2. How did a team with a gaming background (Tangia) develop credibility with BigLaw litigation partners? Who were your first five conversations with in the legal market and how did you get those meetings?

3. Can you name or describe your first paying law firm customer? What is the matter size, what does Gene do for them today, and what is their expansion path?

4. How does Gene handle the hallucination problem in a high-stakes litigation context? What happens when Gene surfaces a fact or legal argument that is wrong, and how do you prevent that from reaching a partner's brief?

5. What does your air-gapped AI architecture mean operationally? Which foundation models power Gene, and are they run on-premise, in a private VPC, or via a private API endpoint?

6. How long is a typical sales cycle from first conversation to signed contract? What objections do you encounter most frequently?

7. What does the competitive threat from Harvey look like? Several major firms have enterprise agreements with Harvey -- how do you get a foot in the door and position Cobbery differently?

8. Who are your legal domain advisors or partners? Do you have former trial lawyers, litigation partners, or legal ops professionals involved in product development?

9. How do you address the ethical and malpractice liability questions that law firms raise when adopting AI for active litigation?

10. What does a successful outcome for Cobbery look like in three years -- in terms of matters managed, ARR, and the percentage of a major firm's litigation docket running through Gene?
