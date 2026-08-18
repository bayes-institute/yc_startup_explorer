# Investment Memo: Poth Labs

**Company:** Poth Labs
**Batch:** YC S26
**Stage:** Early / Pre-Revenue
**Location:** San Francisco, CA
**Team Size:** 2
**Website:** pothlabs.com
**Founders:** Matthew Wong (ex-Palantir, Stanford), Mojmir Horvath (ex-Tietoevry, Phillips Academy)

---

## 1. Industry Reality and Underlying Pain

Customer feedback data has never been more abundant and less actionable. A mid-sized SaaS company today operates with call recordings in Fireflies or Gong, support tickets in Zendesk or Intercom, NPS and CSAT surveys in Delighted or Qualtrics, CRM notes in Salesforce, Slack threads in shared channels, product usage analytics in Mixpanel or Amplitude, and occasional user interview transcripts in Dovetail. Each system is a silo. Each team owns a slice — CX owns the surveys, support owns the tickets, analytics owns the behavioral data, sales ops owns the CRM — and none of them has the full picture. The emergent failure mode is well-documented in the company's own blog: companies act on what the dashboard surfaces without ever establishing why the metric moved. They treat the thematic summary as a diagnosis when it is actually a list of symptoms. Product roadmaps get built around the loudest complaints rather than the root causes. Churn interventions target the stated reason for cancellation rather than the real one. The result is an expensive loop of misattribution: a team acts on a surface-level theme, sees limited results, revisits the data, finds another theme, and repeats — while the underlying cause compounds.

## 2. Why This Problem Deserves a Company Now

The aggregation problem was solved years ago — sentiment analysis, topic clustering, and theme extraction are commoditized capabilities offered by Gong, Dovetail, Qualtrics, and a dozen AI feedback tools launched in the 2023-2024 wave. What has not been solved is the attribution problem: moving from customers mention onboarding to the real driver of this churn cohort is that mobile users who never completed step three of onboarding were never re-engaged. This requires: (1) a system that can hold evidence from multiple modalities in a single queryable structure; (2) an agent that can form specific, falsifiable hypotheses rather than summarize themes; (3) a mechanism to identify gaps in existing evidence and go collect the missing data through targeted follow-up. LLMs have reached the capability threshold to power the first two components, and adaptive survey technology closes the third. The combination makes 2025-2026 the right window to build this hypothesis-testing layer on top of the aggregation stack.

## 3. What Customers Did Before

Teams addressing this problem fell into three patterns: (1) manual synthesis, where a researcher, product manager, or head of product would spend days pulling data from multiple systems, reading transcripts, and writing a synthesis document — expensive, slow, and gated on someone's spare time and cross-functional access; (2) dashboard interpretation, where teams acted on whatever Gong, Dovetail, or their analytics platform surfaced as the top themes, treating thematic frequency as causal weight; (3) periodic research sprints, where enterprise teams would commission formal qualitative studies with sample sizes too small for statistical rigor and timelines too long to inform quarterly decisions. At startups, the synthesis mostly did not happen at all — the founder or head of product did it in their head, from memory, with the obvious limitations that creates.

## 4. Product Mechanics

Poth connects to a company's existing feedback sources — call transcripts, support tickets, CRM notes, surveys, Slack, and product analytics — and builds a customer brain: a unified, queryable model of what customers have said and experienced. The architecture uses a knowledge graph rather than flat rows and columns. Responses and data points are connected by relationships, enabling AI agents to navigate the graph and find patterns that traditional row-level analysis misses. On top of this, a hypothesis engine generates specific candidate explanations for a given problem and assigns confidence scores to each. The engine then validates each hypothesis against evidence already in the customer brain. Where existing evidence is insufficient to settle a hypothesis, Poth generates targeted adaptive surveys or customer follow-up questions designed to close exactly that evidence gap. Questions in the adaptive survey are generated on the fly based on prior respondent answers, allowing the system to explore emerging themes in real time rather than following a preset question tree. Statistical significance testing is applied to findings to ensure conclusions are not coincidental correlations.

## 5. Key Wedge and Differentiation

The key wedge is the shift from read-only to read-write feedback intelligence. Every existing tool in this space is read-only: it shows what has already been said. Poth's ability to identify its own evidence gaps and go collect missing data through adaptive surveys is a meaningfully different capability — the difference between a dashboard and an analyst. The knowledge graph architecture creates compounding value per customer: the more data ingested, the richer the connection network, and the more precise the hypotheses and validation. This creates genuine data moats. The positioning expressed in the blog post titled Aggregation was never the hard part is sharp and confrontational in a way that resonates with sophisticated buyers who have already purchased aggregation tools and remain frustrated. The hypothesis engine's three-step loop — generate candidates, check against evidence, collect missing evidence — is a genuinely novel product mechanism that existing vendors cannot replicate as a bolt-on feature without architectural changes.

## 6. Customer Profile

Two distinct segments exist with different buying motions. Startups with 5-50 person teams have no dedicated research function; the founder or head of product does synthesis in their head. Poth is the research function they cannot afford to hire. The value proposition is access to capability that does not otherwise exist at this scale. The sales motion is likely product-led via demo and trial, converting on demonstrated insight quality. Enterprises with existing research stacks already have Gong, Dovetail, and Qualtrics. Poth positions as a synthesis and hypothesis layer above those tools rather than a replacement. The value proposition is speed of insight and statistical rigor that manual cross-team analysis cannot match. The sales motion is top-down with integration requirements and security review. The beachhead is most likely the startup segment — faster to close, lower implementation overhead, and the pain is visceral enough that a two-person team can generate strong word of mouth from early wins.

## 7. Business Model and Pricing

No pricing is publicly disclosed. The likely model is a SaaS subscription tiered by data volume such as number of call transcripts, support tickets, or survey responses ingested per month, number of users, or number of active integrations. A separate component for adaptive survey delivery is plausible as it carries per-response variable costs. For the enterprise segment, a platform fee plus per-seat pricing is the most common approach. As an S26 company with a founding date of 2026, pricing is likely being established through early customer conversations. The value delivery mechanism — preventing a single bad product decision based on misattributed churn data — creates a compelling ROI story that supports a pricing floor well above typical SaaS tools in the research category.

## 8. Competitive Landscape

The feedback intelligence space has significant incumbent presence. Aggregation-focused tools include Dovetail for qualitative synthesis, Gong and Chorus for call analysis, Qualtrics for surveys, and Medallia for enterprise CX — all stop at aggregation and theme extraction. AI-native feedback upstarts include Enterpret, Kraftful, Syncly, and Loops — emerging tools that cluster and surface themes using AI but do not run hypothesis validation loops. BI and product analytics tools include Amplitude, Mixpanel, and Looker — behavioral data only, no qualitative synthesis or hypothesis framing. Research platforms include UserTesting and Maze — focused on structured usability studies, not continuous multi-source synthesis. The gap Poth is targeting — cross-source hypothesis validation with adaptive evidence collection — is genuinely unoccupied by any established player. The risk is that Gong, Dovetail, or a well-funded AI feedback startup ships a hypothesis-testing feature as part of a broader platform expansion.

## 9. Expansion Path

From customer feedback intelligence, Poth can expand into adjacent domains where the hypothesis-testing mechanism applies directly: employee experience where the identical problem exists for HR with Glint and Culture Amp data, market research covering brand perception and competitive intelligence, and product discovery for generating and testing feature hypotheses before building. The knowledge graph architecture is domain-agnostic; the customer brain for customers could become the employee brain for HR or the market brain for strategy teams. The adaptive survey component could be licensed to other platforms as a survey infrastructure layer. At scale, Poth's meta-dataset of which hypotheses proved true across thousands of companies in a given category would be a valuable industry intelligence asset — the equivalent of what benchmarking data is for consultants but in near-real time.

## 10. What Is Missing from Public Data

The company was founded in 2026 and is in the S26 batch, making it extremely early-stage. There is no information on customer count, ARR, or whether the product is in production with paying users or in pre-launch beta. The integration burden is opaque — connecting Gong, Fireflies, Zendesk, Salesforce, and Mixpanel across a customer's stack requires either customer engineering effort or extensive pre-built connectors, and the implementation timeline will determine sales cycle length. The adaptive survey completion rates are unknown — getting customers to respond to AI-generated follow-up surveys is a different challenge from standard NPS surveys. The statistical rigor claim needs validation: the feedback corpora of most startups are too small for traditional significance thresholds on most hypotheses, and it is unclear how Poth handles this practically.

## 11. Founder Interview Questions

1. Can you walk through a specific case where Poth identified a root cause that a customer's existing dashboard would have missed — what was the hypothesis, what was the evidence gap, and what action did the customer take?
2. How does the knowledge graph handle contradictory evidence — when call transcripts indicate customers churn because of price while support tickets suggest onboarding failure, how does the system adjudicate between competing signals?
3. What is your current customer count, and how are you defining and measuring value delivery for those customers?
4. For early-stage companies starting from sparse captured feedback, what does the first 90 days of value delivery look like — and at what data volume does the hypothesis engine start producing confident outputs?
5. What completion rates are you seeing for adaptive surveys in practice — is there evidence that recipients engage with AI-generated follow-up questions at rates comparable to human-sent surveys?
6. What is the integration implementation burden — how long does it take to connect a customer's Gong, Zendesk, CRM, and survey stack, and does it require engineering involvement on the customer side?
7. How do you handle statistical rigor given that most startups have feedback corpora too small for traditional significance thresholds — what does the system do when sample size is insufficient to validate a hypothesis?
8. Given that Dovetail, Gong, and Qualtrics all have large existing customer bases and engineering teams, what is your defensible advantage if one of them ships a hypothesis-testing feature?
9. Matthew's Palantir background involved complex multi-source data synthesis for government and enterprise clients — what specifically from that experience transfers to Poth's architecture, and where does it not translate?
10. How are you thinking about the enterprise go-to-market — do you lead with replacing one existing tool or positioning as a synthesis layer above the full stack a customer already has, and which framing has resonated more in early conversations?
