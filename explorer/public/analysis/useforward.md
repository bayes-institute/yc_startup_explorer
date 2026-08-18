# Investment Memo: Forward

**Batch:** F26 | **Stage:** Pre-Seed | **Team:** 5 | **Location:** San Francisco, CA
**Founders:** Riley Janjis, Darryl Luo, Daniel Yoon
**Notable:** Very early (F26); founders have direct private credit deal origination and legal backgrounds; product is live with deal flow

---

## 1. Industry Reality and Underlying Pain

Private credit has grown from a niche alternative asset class into a $1.7 trillion global market, with analysts projecting it to reach $2.8 trillion by 2028. The growth has been rapid, but the operational infrastructure has not kept pace. The core workflow for private credit origination remains deeply manual: a commercial debt advisor receives a borrower's materials -- often a combination of financial statements, CIMs (confidential information memoranda), teasers, and one-pagers in inconsistent formats -- and must then manually map those materials to the mandate profiles of potentially dozens of private credit funds to find which ones are likely to execute.

This matching process is structurally broken. Fund mandates (minimum deal size, sector focus, geography, credit quality, collateral type, term preferences, covenant requirements) are often communicated informally, change as funds deploy capital, and are never centrally recorded in a queryable format. A debt advisor's institutional knowledge of which fund is open for a given deal type degrades rapidly as the market moves. Meanwhile, private credit funds receive enormous deal flow that does not match their mandate -- wasting analyst time on screening deals they will never do -- while simultaneously missing deals that do fit because the borrower's materials landed in the wrong inbox.

---

## 2. Why This Problem Deserves a Company Now

Private credit's explosive growth has created a coordination problem at scale that was manageable when the market was smaller. Three years ago there were perhaps 200 meaningful private credit funds; today there are thousands of funds globally across direct lending, mezzanine, distressed, real estate credit, specialty finance, and infrastructure credit. No human relationship network can efficiently maintain current mandate awareness across that landscape. AI is now capable of reading unstructured documents (CIMs, financial statements) and extracting structured deal characteristics with sufficient accuracy to automate the first-pass matching.

The private credit market is also globalizing. European, Asian, and Middle Eastern fund managers are actively competing for the same deals as US-based funds, meaning the universe of potential mandate matches for any deal is genuinely global -- and no human advisory team maintains that global mandate awareness.

---

## 3. What Customers Did Before

Debt advisors and credit brokers before Forward managed the fund matching process through a combination of personal relationships and manual Excel/CRM tracking of fund mandates. A senior deal professional might maintain a mental model of 30-50 fund relationships and their current appetite. For deals outside that relationship network, they relied on industry directories (Preqin, PitchBook), conference attendance, and cold outreach -- all slow and imprecise.

On the fund side, origination teams subscribed to deal databases, paid for deal flow from placement agents, and maintained inbound portals that were poorly organized. The average private credit analyst spent significant hours screening inbound deal flow that did not match their mandate -- hours not spent on actual underwriting.

---

## 4. Product Mechanics

Forward is a two-sided origination platform. On the advisor/borrower side: submit unstructured borrower materials (financial statements, CIMs, teasers) once. Forward's agents parse these materials and extract structured deal characteristics -- purpose, size, sector, jurisdiction, collateral type, financial metrics (leverage, coverage, EBITDA), covenant structures, and open diligence items. This structured output is the fund-ready opportunity.

On the fund side: funds configure their mandate profiles in Forward. The platform's matching engine routes structured deal opportunities to the funds most likely to execute, based on mandate alignment. Funds receive deal packages with risks and open diligence items flagged, alongside source evidence from the original materials.

Beyond the core matching workflow, Forward deploys execution agents that track deal progression and intercept to prevent deal fatigue (deals that stall because neither party follows up). Management agents flag covenant and repayment risks before they are breached.

---

## 5. Key Wedge and Differentiation

The wedge is mandate data. If Forward can establish itself as the place where private credit funds maintain their current mandate profiles, it owns the most valuable data asset in the origination workflow: real-time, queryable fund mandate information that no database vendor currently provides accurately. This creates a network effect: more fund mandates make the matching more accurate, which attracts more advisors submitting deals, which generates more data on deal acceptance patterns, which improves matching further.

The three-founder composition is unusually strong for this specific problem. Riley Janjis spent time at Rixon Capital and Longreach Alternatives conducting due diligence on $1B+ in credit opportunities -- he has seen the workflow from the fund side. Daniel Yoon practiced private credit law at Kain Lawyers -- he understands the documentation and covenant structures the platform must parse. Darryl Luo built and shipped a product (Lima AI) as CTO -- he can execute technically.

---

## 6. Customer Profile

Two distinct customer types with interdependent value:

Primary supply side: commercial debt advisors, credit brokers, and origination-focused placement agents who intermediate between borrowers and credit funds. These are typically boutique advisory firms (5-50 people) who originate 20-200 deals per year and need to efficiently access a broad fund universe for each deal.

Primary demand side: private credit fund managers, particularly direct lending and specialty finance funds, who want better-matched, pre-screened deal flow. Funds with $500M-$5B AUM are the most natural early adopters -- large enough to have real origination infrastructure but not so large that they have fully built proprietary origination teams.

Secondary market: the compliance, audit, and covenant monitoring features (management agents flagging breaches) could appeal to fund administrators and loan servicers as an add-on workflow.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. Given the market, likely models include:

- **SaaS subscription for fund mandate management:** Funds pay a monthly or annual fee to maintain their mandate profile and receive matched deal flow.
- **Transaction/success fees:** A basis-points-based fee on closed deals originated through Forward. This aligns incentives but creates lumpy, unpredictable revenue.
- **Hybrid:** Subscription for platform access plus a reduced success fee. Common in deal sourcing platforms.

The private credit market's contract sizes justify premium pricing. A single successfully closed deal could be worth $5-100M in financing, making even a small transaction fee economically significant.

---

## 8. Competitive Landscape

- **Preqin / PitchBook:** Provide fund mandate data (partially) but as a static database, not a dynamic routing platform. No document parsing, no deal matching, no execution tracking.
- **Allvue / Backstop:** Fund administration and portfolio monitoring tools. Not focused on origination or mandate matching.
- **DealCloud / Salesforce Financial Services Cloud:** CRM tools used by deal teams to track relationships and pipeline. Tools for human relationship management, not AI-powered mandate matching.
- **Finley / Percent / Cadence:** Platforms focused on debt facility management or structured credit marketplace. Not directly focused on the advisor-to-fund origination matching workflow.
- **Large bank origination teams:** Goldman, JPMorgan, and the large banks have proprietary deal flow networks, but their strength is relationship-based and non-scalable for smaller deals.

The primary competitive risk is that one of the large data vendors (Preqin, PitchBook) builds this as a feature, or that a well-resourced fintech (Bloomberg, Refinitiv) enters. The moat depends on network effects from mandate data accumulation before a better-capitalized competitor can replicate it.

---

## 9. Expansion Path

Near-term: establish mandate data coverage for the top 200-500 private credit funds globally. With comprehensive mandate data, the matching quality becomes substantially better than anything advisors can do manually.

Medium-term: expand from private credit into adjacent markets -- private equity co-investment origination, infrastructure debt, real estate credit, and trade finance. The document parsing and mandate matching architecture is transferable across credit asset classes.

Long-term: the execution agents and covenant monitoring features are the foundation for a deal lifecycle management platform that replaces fragmented spreadsheet and email workflows across the entire private credit transaction lifecycle.

Geographic expansion into European and Asia-Pacific private credit markets is a clear near-term opportunity given the global nature of fund mandates.

---

## 10. What Is Missing from Public Data

- Dollar volume of deals originated and AUM of funds on platform -- website mentions these metrics but does not disclose specific numbers.
- Whether revenue is live or the platform is pre-revenue. F26 batch timing (very early) suggests limited commercial traction.
- How mandate data is kept current. Fund mandates change as capital is deployed; the platform's value depends on mandate freshness.
- The competitive moat is network effects from mandate data -- but what is the chicken-and-egg plan? Funds will not maintain mandates without deal flow; advisors will not send deals without fund coverage.
- Regulatory considerations: does routing deal information between parties trigger broker-dealer or placement agent licensing requirements in the US or internationally?
- Technical depth of the document parsing. CIMs and financial statements vary wildly in format and quality; the accuracy of extraction from messy PDFs is the key technical challenge.

---

## 11. Founder Interview Questions

1. The mandate data chicken-and-egg problem is real: funds will not maintain mandate profiles without deal flow, and advisors will not send deals without fund coverage. What was your initial strategy to get both sides on the platform simultaneously, and how is that going?

2. Riley, you conducted due diligence on $1B+ in credit opportunities at Rixon Capital and Longreach Alternatives. What specific part of that experience made you confident that AI could automate first-pass mandate matching, and what deals would still require human judgment?

3. Mandate data goes stale as funds deploy capital. How do you keep fund mandate profiles current, and what happens to your matching quality when a fund's mandate is out of date?

4. Document parsing from unstructured CIMs and financial statements is technically hard. What is your extraction accuracy on a structured field like EBITDA or leverage ratio, and how do you handle edge cases like pro forma adjustments or non-standard definitions?

5. Does routing deal information between advisors and funds trigger broker-dealer, placement agent, or finder's fee licensing requirements in any jurisdiction you are operating in? Have you received legal opinions on this?

6. You mention execution agents that track deal progression and intercept to prevent deal fatigue. What does that actually look like in practice -- how does an AI agent intercept deal fatigue, and have you seen this work in live deals?

7. What is your pricing model, and how did you arrive at it? Are you charging funds, advisors, or both? Transaction fees or SaaS?

8. The private credit market is relationship-driven. A senior debt advisor with 20 years of fund relationships may not trust a platform to tell them which fund to call. How do you position Forward to complement rather than threaten that advisor's relationship capital?

9. Darryl, you were CTO at Lima AI, an EdTech startup. How did that experience in building and shipping a product translate to the very different domain of financial services infrastructure?

10. What is the one deal you have originated through Forward that you would point to as proof that the core matching function works -- and what did the human workflow look like for that deal before Forward existed?
