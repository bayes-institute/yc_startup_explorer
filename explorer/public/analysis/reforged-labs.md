# Reforged Labs -- Investment Memo (Post-Mortem)

**Batch:** W22 | **Status:** CLOSED | **Team:** 19 (at close) | **Location:** Vietnam / United States
**Founders:** Robert Huynh (CEO), Oscar, Lee
**Website:** https://reforgedlabs.com (now shutdown page)
**Industries:** AI, B2B, Gaming, Marketing, Advertising
**Funding:** $3.9M raised (August 2024); closed operations after open beta launch (November 2024)

> **Note:** Reforged Labs has shut down operations. This memo is written as a retrospective analysis combining the investment thesis at inception with a post-mortem assessment of why the company did not reach venture scale. It is intended as a case study in vertical AI tools built on top of improving foundation models.

---

## 1. Industry Reality and Underlying Pain

Mobile gaming is among the most advertising-intensive industries on the planet. The largest studios -- Supercell, Zynga, Jam City, Scopely -- collectively spend hundreds of millions of dollars per year on user acquisition, the bulk of which goes to video ads served on Meta, TikTok, Google, and ironSource. Creative is the single largest variable in ad performance: two identical campaigns with different creatives can see 5-10x differences in cost per install.

The problem was scale and iteration speed. An effective gaming ad creative team needed to produce hundreds of variations per week -- different hooks, characters, gameplay clips, calls to action -- and then analyze which performed best to inform the next batch. This creative iteration loop required large teams of video editors, motion designers, and performance analysts. Even well-funded studios could not generate creative fast enough to keep up with the demand for fresh, high-performing content, particularly as platform algorithms required constant novelty to avoid creative fatigue.

The founders indicated they worked with studios collectively spending more than $500 million per year on advertising, and several signed six-figure contracts -- confirming the pain was real and the willingness to pay was genuine.

## 2. Why This Problem Deserved a Company Then

The thesis at founding (2021-2022) was well-timed: generative AI capabilities were beginning to mature for image and video, mobile gaming UA budgets were at all-time highs following COVID-era growth, and studios were actively looking for tools to reduce creative production costs. The combination of a clear buyer, a measurable pain point, and emerging AI capability made the opportunity look compelling. The $3.9M raise in August 2024 suggests investors continued to believe in the thesis through mid-2024.
## 3. What Customers Did Before

Before AI creative tools, gaming studios had three primary approaches. Large studios employed full **in-house creative teams** -- editors, animators, motion graphics artists -- with high fixed cost and limited throughput. **Creative agencies** specialized in gaming UA produced ad content at high per-piece cost with slow turnaround. **Offshore production** in lower-cost markets (Eastern Europe, Southeast Asia -- Reforged Labs itself operated out of Vietnam) churned through high-volume variations at reduced cost but without solving the creative hypothesis-testing problem. None of these solutions solved the core problem: testing creative hypotheses fast enough to keep pace with platform algorithm changes and audience fatigue.

## 4. Product Mechanics

Reforged Labs built "Boa" -- an AI creative intelligence agent designed to do three things: (1) analyze which ads are performing and why, drawing on connected advertising dashboards; (2) generate new creative concepts and video ads using generative AI, particularly focused on the gaming ad format; (3) recommend what to build next based on performance data. The product pivoted from pure generation toward creative intelligence -- understanding the "why" behind ad performance, not just generating more content. This was a more defensible position than raw generation, which commoditizes quickly as foundation models improve.

## 5. Key Wedge and Differentiation

The intended wedge was domain-specific AI trained on gaming ad performance data -- a proprietary feedback loop where the system learned which creative elements drove installs in gaming contexts. Generic generative tools (Runway, Pika) can produce video but do not understand gaming UA context: hooks that work for hypercasual audiences, gameplay loops that drive install intent, the specific aesthetic language of different game genres. The differentiation claim was credibility in gaming-specific creative intelligence. However, as the founders noted in their closure announcement, "advances in AI made many of these capabilities easier for sophisticated teams to build themselves." Once frontier multimodal models and video generation tools became accessible, large studios with internal AI teams could replicate the core functionality without a vendor dependency.
## 6. Customer Profile

The product was aimed at mobile game studios with meaningful UA budgets -- roughly those spending $5M+ per year on user acquisition, where creative quality materially affects economics and where the cost of a six-figure annual software subscription was dwarfed by potential improvement in creative efficiency. The problem the founders identified post-closure: the number of studios at this scale was smaller than the business required. Mobile gaming UA budgets are concentrated at the top 20-30 studios globally. The mid-tier studio market -- the majority of studios -- either lacked large enough budgets to justify the price point or had enough internal creative capacity to manage without a dedicated AI tool. Expansion beyond gaming failed: the creative intelligence angle was deeply domain-specific and did not transfer cleanly to other verticals.

## 7. Business Model and Pricing

The model was software subscriptions, likely with usage-based components for generated creative assets. Six-figure annual contracts with large studios were the target. The $3.9M raise implies early investor confidence in the commercial model, and the existence of six-figure contracts confirms real traction with at least several enterprise customers. The structural problem was market depth: even perfect penetration of the top 50 gaming studios globally would not produce a venture-scale outcome. The TAM was constrained in a way that was difficult to see early but became apparent when attempting to expand.

## 8. Competitive Landscape

- **Lightricks, Runway, Pika:** General-purpose AI video generators that became more capable and accessible over time, eroding the "only AI can generate gaming ads" uniqueness.
- **Marpipe, Pencil, AdCreative.ai:** General AI creative tools for performance marketing. Not gaming-specific but increasingly viable.
- **Vidsy, Shuttlerock:** Creative production platforms with human creative talent networks, strong in performance marketing broadly.
- **In-house AI teams at large studios:** Supercell, King, and other major studios built their own generative creative pipelines as foundation models improved.

The competitive dynamics worked against Reforged Labs in a specific way: foundation model improvements democratized the generation capability, while the intelligence layer -- what to build and why -- was hardest to productize for buyers who had varied internal data structures and creative processes.
## 9. Expansion Path (Attempted)

The intended expansion path was from mobile gaming to other performance marketing verticals: e-commerce, apps, D2C brands. This did not succeed. The founders attributed this to the gaming-specific nature of their creative intelligence -- the system's understanding of why gaming ads work did not transfer cleanly to categories where creative variables (product photography, lifestyle imagery, brand tone) are different. A second potential expansion was from creative generation into broader creative analytics -- understanding creative performance data across an entire portfolio without necessarily generating new content. This analytics angle might have had broader cross-vertical applicability, but there is no indication it was pursued as a primary pivot before closure.

## 10. What Is Missing from Public Data

- Revenue at peak: the six-figure contracts imply some ARR, but total revenue is unknown
- Number of active customers at time of closure
- Specific detail on what the expansion beyond gaming attempted and where it failed
- Whether the generative or the intelligence/analytics product had more traction
- Team composition breakdown between Vietnam and US operations
- Total capital deployed and what it was used for
- Whether any acqui-hire or asset sale occurred at closure
- Robert Huynh's current ventures post-closure

## 11. Post-Mortem: Why It Did Not Work

The founders' own closure statement is unusually clear and honest. Three factors converged:

1. **Market concentration:** The addressable market of studios with large enough UA budgets was simply too small. Gaming is dominated by a handful of mega-publishers. The long tail of indie studios cannot afford or fully utilize an enterprise creative AI tool.

2. **Failed expansion:** The creative intelligence that differentiated Reforged Labs in gaming was domain-specific and did not transfer to other verticals. The team tried to expand beyond gaming but could not make it work.

3. **AI commoditization:** Foundation model improvements meant that sophisticated studios could build comparable internal tools without buying a SaaS product. The barrier that justified the subscription price was lowered by the same AI advances that made the product possible.

This is a pattern worth noting for any vertical AI tool: when the wedge is domain-specific fine-tuning or prompt engineering on top of general foundation models, the moat has a time limit set by foundation model improvement rates. The lesson is not that vertical AI is impossible -- it is that the defensible layer must be either proprietary data, deep workflow integration, or regulatory complexity, not the AI capability itself.

## 12. Founder Interview Questions (Retrospective)

1. At what point did you realize the gaming market was too concentrated for venture scale, and what signals did you miss early that you would look for differently today?

2. The expansion beyond gaming failed -- can you describe what you tried specifically, what the conversion rate looked like, and what the fundamental blocker was?

3. As foundation models improved, what did your retention and renewal conversations look like? Were customers explicitly saying they were building internally?

4. The team was based primarily in Vietnam -- how did that affect your ability to do enterprise sales into US gaming studios, and what would you do differently about team geography?

5. The product pivoted toward creative intelligence ("Boa") rather than just generation -- did this pivot improve unit economics, and did it open any doors that pure generation had not?

6. With $3.9M raised and six-figure contracts, what did the unit economics look like at peak, and what was the path to gross margin that made this look fundable at the time?

7. What would the business have needed to look like to be venture-scale -- a different entry market, a different product architecture, a different pricing model?

8. How did you decide to close rather than try to pivot to a different market or raise a bridge round?

9. What advice would you give to founders building vertical AI creative tools in concentrated industry verticals where foundation models are improving rapidly?

10. What are you building next, and how does this experience shape the criteria you use to evaluate market size and AI moat durability?