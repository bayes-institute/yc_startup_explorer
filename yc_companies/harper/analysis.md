# Investment Memo: Harper

**YC Batch:** W25
**Stage:** Early Growth (team of 25, founded 2024)
**Location:** San Francisco, CA
**Tagline:** AI-native commercial insurance brokerage
**Website:** harperinsure.com

---

## 1. Industry Reality and Underlying Pain

Commercial insurance brokerage is a $150B+ industry in the United States that has resisted technological disruption more successfully than almost any other financial services vertical. The fundamental dynamic is that commercial insurance -- particularly for mid-market businesses with complex, multi-line coverage needs -- is sold through brokers who act as intermediaries between clients and carriers. These brokers earn commissions (typically 10-20% of premium) for identifying, placing, and servicing coverage.

The pain points are well-understood but have proven hard to eliminate. From the buyer perspective: the process of getting commercial insurance quotes is slow (weeks, not days), opaque (clients rarely understand why they received a particular price or what they are actually buying), and relationship-dependent in ways that disadvantage new or growing businesses without established broker relationships. Mid-market businesses with complex needs -- multiple lines of coverage, non-standard risk profiles, specialized industries -- are particularly poorly served because large brokers focus on large accounts and small brokers lack the market access and expertise to navigate complexity.

From the broker perspective: the workflow is heavily manual. Gathering client information requires back-and-forth emails and phone calls. Preparing submissions for multiple carriers involves reformatting the same information for each carrier preferred format. Following up on quotes, comparing coverage terms, and preparing client-facing summaries is time-consuming and error-prone. A good commercial broker spends the majority of their time on workflow and administrative tasks rather than the relationship and advisory work that actually requires human judgment.

The insurance technology wave of the 2010s (Insurtech 1.0 -- companies like Next Insurance, Pie Insurance, Thimble) attacked small business and personal lines, where risk is more standardized and the automation opportunity is clearest. Mid-market commercial has remained largely untouched because the complexity is genuinely higher and requires more contextual knowledge to navigate.

---

## 2. Why This Problem Deserves a Company Now

The timing argument for Harper is rooted in AI capability maturity. Commercial insurance brokerage is fundamentally an information processing and matching problem: gather information about a client risk, match it to the underwriting criteria of relevant carriers, identify the best coverage options, and communicate the results clearly. LLMs are now capable of performing each of these steps at a level of quality that is genuinely useful, not merely a demonstration.

Specifically: LLMs can read and interpret carrier appetite guides (which describe the types of risk each carrier wants to write), extract relevant client information from unstructured sources (websites, financial statements, conversations), generate ACORD form submissions, compare policy language, and produce plain-English summaries of coverage recommendations. These are the exact tasks that consume the majority of a commercial broker time.

The competitive window exists because the major commercial brokers (Marsh, Aon, Willis, Gallagher) are large, slow-moving organizations that will not build this capability themselves in a way that genuinely disrupts their existing commission economics. Regional and independent brokers are the ones who will either be disrupted by Harper or partner with it, depending on how the product evolves.

Additionally, Harper team of 25 (which is large for a W25 company) suggests they have moved quickly from concept to building a real brokerage operation, which requires obtaining licenses, building carrier relationships, and executing actual placements. This operational depth creates a moat that pure-software competitors cannot easily replicate.

---

## 3. What Customers Did Before

Mid-market commercial insurance buyers previously:

- Worked with traditional brokers at regional firms or large nationals (Gallagher, Lockton, Brown and Brown), accepting slow turnaround, limited transparency, and service quality that varied dramatically by individual broker.
- Sought quotes directly from carriers in some cases, losing the benefit of market access and negotiating power that a broker provides.
- Used generalist online business insurance platforms (Embroker, Vouch, Next) that could serve simpler needs quickly but could not handle complex, multi-line programs.
- Relied on referrals and existing relationships to find brokers, with no systematic way to evaluate broker quality or market access.

The common thread: mid-market businesses with complex insurance needs had no option that was simultaneously fast, comprehensive, and transparent. They chose between slow and comprehensive (traditional broker) or fast and limited (online platform).

---

## 4. Product Mechanics

Harper product appears to operate as a full-stack AI-native brokerage. The client-facing experience starts with a conversation -- "you make one call" -- in which a specialist (likely AI-augmented or AI-directed) takes the time to understand the business. Behind this interface, Harper AI system is:

- Extracting and structuring client information to populate submissions.
- Identifying relevant carriers across every line of coverage the client needs.
- Generating carrier submissions in the required formats.
- Receiving and comparing quotes across carriers.
- Producing a coverage recommendation with clear rationale.

The key design choice is keeping a human specialist in the client-facing role while maximizing AI automation of the back-office workflow. This is the right UX decision for mid-market commercial insurance buyers, who want a knowledgeable human accountable for their coverage, not a chatbot. The AI operates behind the interface, learning from broker decisions over time.

The description states: "Our AI system learns from the expertise of our brokers, accumulating not just knowledge but also the specific workflows, data, and capabilities that pave the way to full autonomy." This suggests a learning loop where broker decisions today become training data for increasingly autonomous agent behavior tomorrow.

Harper covers: general liability, professional liability (E&O), garage liability, commercial auto, commercial property, cyber, umbrella, and bonds -- a comprehensive suite that covers most mid-market business needs.

---

## 5. Key Wedge and Differentiation

**Wedge:** Mid-sized businesses with complex insurance needs, specifically the clients who are too sophisticated for online platforms but whose account size does not guarantee top-tier service from large brokers. These clients are underserved and have strong willingness to switch to a better experience.

**Differentiation:**

- **AI-accelerated market access:** The speed advantage of Harper should be measurable -- days to get comprehensive quotes across multiple carriers vs. weeks for a traditional broker. Speed is a genuine differentiator for growing businesses that need coverage to close a lease, secure a contract, or launch a new product.
- **Learning system:** A brokerage that systematically learns from every placement gets better over time in ways that individual brokers cannot. The AI accumulates pattern recognition across hundreds of industries, risk profiles, and carrier responses, giving a systematic edge in identifying optimal placements.
- **Founder background:** Dakotah Rice has Goldman, Carlyle, and Coatue experience -- financial sophistication combined with an HBS background. Tushar Nair has Goldman and engineering experience. Neither is a career insurance person, which is both a risk (lack of deep domain relationships) and an advantage (unencumbered by industry orthodoxy).
- **Scale:** A team of 25 at W25 suggests substantial momentum -- this is not a 2-person pilot but a company that is actively brokering.

---

## 6. Customer Profile

**Primary:** Mid-sized businesses ($5M-$100M in revenue) with complex insurance needs -- multiple lines, specialized industries (construction, technology, professional services, automotive, transportation), or businesses that have grown beyond the capacity of their existing broker to serve them well.

**Characteristics:** These buyers care about coverage quality and responsiveness more than minimizing premium (they are sophisticated enough to know that cheap insurance that does not pay claims is worthless). They are often experiencing a triggering event -- growth, a contract requirement, a coverage gap after a claim.

**Secondary:** Smaller businesses that are growing into complexity -- startups that have raised a Series A and suddenly need D&O and cyber alongside general liability, or e-commerce companies adding a physical location.

**Not the target (initially):** Fortune 500 risk management departments with established broker relationships and dedicated internal resources, or the smallest businesses where coverage is simple enough to buy online without a broker.

---

## 7. Business Model and Pricing

Commercial insurance brokers are compensated through commissions paid by carriers (typically 10-20% of annual premium, sometimes more on specialty lines) and occasionally through service fees paid by clients. Harper, as a licensed brokerage, earns these commissions on every policy it places.

The unit economics of commercial insurance brokerage are attractive at scale:
- A mid-market business might pay $50,000-$500,000 in annual premium across all lines.
- At a 12-15% average commission rate, Harper earns $6,000-$75,000 per client per year.
- Retention in commercial insurance is high (70-80%+ annually for well-served clients), making the LTV of each relationship substantial.

The critical variable is cost to serve. Traditional brokers spend significant time and labor on each account; if Harper can serve more accounts per unit of broker labor (because AI handles most of the workflow), the economics improve dramatically. A traditional commercial broker might manage 50-100 accounts; Harper model might eventually allow one human supervisor to oversee 5-10x more accounts.

Revenue is recurring and grows with client premium (as the client business grows or adds coverage). This is a high-LTV, reasonably predictable revenue stream once a client is retained.

---

## 8. Competitive Landscape

**Traditional commercial brokers:**
- Marsh, Aon, Willis Towers Watson -- focused on large enterprise. Not competing for mid-market directly.
- Gallagher, Lockton, Brown and Brown -- active in mid-market. Have invested in technology but remain relationship-broker-centric. Slow to change.
- Regional independents -- thousands of firms, fragmented, limited technology investment.

**Insurtech competitors:**
- Embroker -- AI-focused commercial insurance, primarily targeting technology companies and smaller businesses. Has pivoted its model several times.
- Vouch -- focused on technology startups. Narrow ICP.
- Cowbell, Corvus, Coalition -- focused on cyber insurance specifically. Not full-line competitors.
- Newfront -- AI-native brokerage that has raised substantial capital ($200M+). Most direct comparable in terms of positioning. Serves mid-market with technology-augmented brokers.

**Newfront is the most significant competitive benchmark.** Harper needs to differentiate from Newfront on either speed, cost, coverage quality, or ICP focus. Newfront has established carrier relationships, a larger team, and more capital.

The key competitive question is whether Harper AI is genuinely more capable than Newfront, and whether that translates to a meaningfully better client experience.

---

## 9. Expansion Path

**Near-term:** Deepen the mid-market wedge -- establish carrier relationships across all major lines, build client base in key industries, prove retention rates and NPS. Scale the AI system to handle more of the workflow autonomously.

**Medium-term:** Expand geographically (commercial insurance is regulated at the state level; Harper must be licensed in each state where it operates). Expand the ICP to include larger accounts as the AI system matures. Add specialty lines (construction, manufacturing, healthcare) that require deeper carrier relationships and expertise.

**Long-term:** The path to scale is either organic growth as a full-stack brokerage or a partnership/white-label model where Harper AI platform powers traditional brokers. The latter is a dramatically larger market (powering the industry rather than competing with it) but requires a different go-to-market motion. A third path is data -- a brokerage that has processed thousands of placements across carriers has proprietary data about carrier pricing patterns, underwriting appetite, and market efficiency that has value beyond its own book of business.

Platform potential: if Harper AI system can produce better placements faster than human brokers, carriers have an incentive to give Harper preferential access, pricing, or binding authority. This creates a flywheel where the best AI attracts the best carrier relationships, which enables better placements, which attracts more clients.

---

## 10. What Is Missing from Public Data

- **Premium volume and client count:** No public disclosure of how much premium Harper has placed or how many clients it serves. This is the most important indicator of traction for a brokerage.
- **Carrier relationships:** Commercial brokerage quality depends significantly on carrier access -- which carriers Harper has appointments with determines what it can offer clients. This information is not publicly available.
- **Loss ratio and claims experience:** As Harper grows its book, its loss ratio (claims paid vs. premium) will determine whether carriers continue to offer it good terms. No data on this.
- **AI vs. human ratio:** The "AI automates key workflows" claim is important, but the actual ratio of AI-handled vs. human-handled work in the current workflow is not public. The degree of automation today determines the scalability of the model.
- **Regulatory complexity:** Insurance is state-regulated. The licenses Harper holds, and how it navigates multi-state compliance, are not described.
- **Newfront comparison:** A direct comparison of Harper product against Newfront (the most comparable funded competitor) would clarify the differentiation claim.
- **YC partner signal:** Tom Blomfield (Monzo founder) as group partner is a strong signal -- his fintech regulatory navigation experience is directly relevant.

---

## 11. Founder Interview Questions

1. How much commercial premium has Harper placed to date, and across how many clients and lines of coverage? What is your retention rate on clients who have been with you for more than one renewal cycle?

2. Walk me through a specific mid-market account from first contact to bound coverage -- which parts of that workflow did AI complete autonomously, which required a broker to review AI-generated work, and which required a broker to do the work from scratch?

3. Newfront has raised over $200M and is also positioning as an AI-native commercial brokerage for mid-market businesses. What does Harper do materially better than Newfront today, and why will that advantage compound rather than close as Newfront continues to invest?

4. Carrier relationships are the foundation of a brokerage market access and pricing. How many carrier appointments does Harper have, and how were those relationships established? What is the carrier view of Harper -- is it a preferred distribution partner or just another wholesale broker?

5. Your description says the AI system learns from broker expertise to accumulate workflows, data, and capabilities toward full autonomy. What does "full autonomy" mean in the context of commercial insurance placement -- is there a regulatory, liability, or practical ceiling on how autonomous the system can become?

6. Commercial insurance is regulated state-by-state. Which states is Harper currently licensed in, and what is the plan for geographic expansion? What is the hardest regulatory challenge you have encountered?

7. Your team of 25 is large for a W25 company. What is the breakdown between licensed brokers, engineers, and other functions? What is the revenue per employee today, and what does it need to be to demonstrate the leverage of the AI model?

8. The commercial insurance market has cycles -- in hard markets, carriers restrict appetite and raise prices; in soft markets, they compete aggressively. How does Harper model perform differently across market cycles, and does the AI help or hurt in a hard market where carrier decisions are less predictable?

9. Dakotah and Tushar come from finance and engineering rather than insurance. What is the most important thing you learned about commercial insurance brokerage that you did not know when you started, and how did it change your product or go-to-market approach?

10. What is the path to $10M ARR, and what does the business look like at that scale in terms of clients, premium volume, headcount, and the ratio of AI-automated to human-executed work?
