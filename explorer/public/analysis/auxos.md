# Auxos — VC Analyst Investment Memo

**YC Batch:** P26 (Spring 2026) | **Location:** San Francisco, CA | **Category:** AI / Market Research / Synthetic Data
**Team:** 3 founders (Ashton Daniel, Jerry Wu) | **Founded:** 2026 | **Website:** https://www.useauxos.com
**Data Confidence:** Medium — YC profile is detailed and founders have strong pedigrees, but as a P26 company the product is very early and no external data on revenue, customers, or technical architecture is available.

---

## Industry Reality and Underlying Pain

Market research is structurally broken for most decisions. Large companies spend enormous sums on traditional research — surveys costing $50K to $500K, focus groups, panel studies, A/B tests — but these mechanisms are slow (weeks to months to recruit, run, and analyze), expensive enough to justify only for major decisions, and episodic rather than continuous. The result is a significant gap between the pace of business decision-making and the pace at which quality customer insight can be generated. Product managers, marketers, pricing strategists, and executives make the majority of their decisions on intuition, internal opinions, or lightweight signals such as NPS surveys and customer support tickets that are faster but far less rigorous.

The frustration is well-documented: A/B testing is the gold standard for product decisions but requires traffic and time that early-stage companies do not have. Customer interviews are valuable but deeply non-scalable — conducting 20 interviews takes two weeks of scheduling, one or two researcher FTEs, and still produces qualitative insights that are hard to generalize. Online survey platforms are faster but suffer from panel quality problems and still require days to field and analyze. The net effect is that rigorous customer insight is a luxury of large companies with large research budgets, while everyone else operates on intuition.

The co-founder from BCG observed this dynamic firsthand: companies spend a fortune on customer research for major decisions, but the day-to-day decisions surrounding product, pricing, and positioning happen without comparable rigor. The problem is not that companies do not want insight — it is that the cost-per-insight of traditional methods makes rigorous research economically irrational for most decisions.

## Why This Problem Deserves a Company Now

The timing argument for Auxos is driven by the convergence of two capabilities: large language models capable of simulating human decision-making, and the availability of rich behavioral and attitudinal data at the individual level that can ground those simulations in real people's actual patterns. The key insight is that if you can interview real people deeply enough to model how they make decisions, you can subsequently query that model to simulate their responses to hypothetical scenarios — effectively creating a digital twin that can be queried 24/7 at negligible marginal cost.

This is meaningfully different from asking an LLM to simulate a generic persona. The value of Auxos' approach is the 1:1 sourcing — interviewing actual members of the customer's ICP and building simulations grounded in those real people. Whether current AI models are accurate enough to simulate individual human decision-making with sufficient fidelity for high-stakes business decisions is an empirical question that the market is actively testing, and the answer will determine the ceiling on this category's credibility.

## What Customers Did Before

The closest workarounds are traditional panel research (expensive and slow), customer advisory boards or beta user communities (faster but small and potentially biased), gut-feel decision-making by product and marketing leaders (free but unreliable), and A/B testing in production (rigorous but requires substantial traffic, takes time, and can expose customers to inferior experiences). Each workaround fails along at least one dimension of speed, cost, sample size, or representativeness.

Ashton Daniel's experience at BCG is particularly relevant: he ran customer research engagements for Fortune 500 companies and watched them spend heavily for insights that could inform only the largest strategic decisions. Everything else — which feature to prioritize, what pricing to test, which messaging to lead with in a new geography — happened without comparable rigor. The existence of a 24/7 available synthetic panel that can answer those questions in minutes is a genuine step-change, if the accuracy can be validated.

## Product Mechanics

Auxos works in two phases: construction and query. In the construction phase, Auxos sources and interviews real people who match the customer's ICP. These interviews are designed to be comprehensive enough to model how the individual makes decisions — not just what they think about a specific product today, but how they weigh factors, what they prioritize, how they respond to pricing, and what reference points they use. The output is a set of individual AI customer twins, each grounded in the data from the real interview.

In the query phase, the customer submits hypothetical scenarios to the panel of twins — which of these three product configurations would you prefer and why, at what price point would you switch to a competitor, how would you react to this new feature — and receives population-scale responses in minutes. The responses include not just aggregate statistics but simulated individual-level reasoning, allowing customers to understand the distribution of reactions rather than just the mean. This is more valuable than a percentage agreement figure because it shows the range of customer mental models and helps identify edge cases that aggregate research obscures.

The stated output is a 24/7 available customer panel that can give population-scale insights in minutes, implying a web-based interface where customers submit questions, configure scenario parameters, and receive structured outputs. The platform presumably includes some form of confidence scoring or validation mechanism to help customers calibrate trust in specific simulations.

## Key Wedge and Differentiation

The differentiation claim has two components. The first is the 1:1 grounding in real people rather than model priors. Synthetic research tools that simply ask a frontier LLM to simulate a persona have known limitations — the model defaults to what a typical customer would say rather than how specific segments actually behave. Auxos' approach of interviewing real people and building individual-specific models is theoretically more accurate, particularly for decisions that depend on specific segment behavior. The second is the speed and cost advantage over traditional research: questions that would take three weeks and $50K to field traditionally can be answered in minutes at a fraction of the cost.

The potential moat is the customer twin database itself. As Auxos builds more twins across more ICPs and updates them over time, the quality and breadth of the panel becomes a competitive asset. The company that has the most comprehensive, freshest, and most accurately calibrated twin population will win on accuracy — the critical trust dimension in this market.

## Customer Profile

The buyer is a Head of Product, VP of Marketing, Chief Strategy Officer, or a market research team leader at a company that has a defined ICP and makes frequent decisions about product, pricing, or positioning that would benefit from customer validation. Early adopters are likely tech companies with data-literate leadership that understands both the limitations of traditional research and the current capabilities and limitations of LLM-based simulation. BCG and strategy consulting firm clients are natural early adopters given Ashton's network from his consulting years.

## Business Model and Pricing

No pricing is disclosed publicly. The most plausible models (inference) are: a subscription that includes a set number of twin interviews per period plus unlimited queries against the existing twin panel; a project-based model where each engagement includes twin sourcing, interview, modeling, and a set number of queries; or a credit-based model where customers purchase credits consumed by twin construction (expensive) and queries (cheap). Given the enterprise nature of likely early customers, project-based pricing with custom enterprise agreements is probable for the first few dozen deals.

## Competitive Landscape

The competitive landscape includes traditional market research firms such as Nielsen, Ipsos, and Kantar which are the incumbent providers of panel research but are slow and expensive; synthetic research platforms like Synthetic Users and early AI-powered survey tools that use LLMs but without the 1:1 real-person grounding that Auxos claims; customer intelligence platforms like Dovetail or UserTesting that facilitate real customer research but at human speed and cost; and internal data science teams that could theoretically build persona simulation models from customer data.

Auxos' differentiation from synthetic research platforms — the grounding in real individuals — is its primary claim, and the accuracy of that approach versus simpler LLM persona simulation will be the critical empirical test. The risk is that LLM capabilities improve sufficiently that the difference between a simulation grounded in real individual interviews and a well-specified model persona narrows to the point of insignificance, eliminating Auxos' differentiation advantage.

## Expansion Path

The logical expansion is from point-in-time queries to continuous monitoring — customer twins that are updated as their real-world contexts change, providing an always-current view of how the ICP is evolving. Auxos could also expand from individual company ICPs to industry-level panels, creating shared twin populations licensable to multiple companies in the same vertical. The strategy consulting use case is also a natural expansion: firms like BCG could use Auxos to accelerate customer research components of strategic engagements.

## What Is Missing from Public Data

No customers, revenue, or ARR data are available. The accuracy validation methodology — how Auxos measures whether twin responses predict real customer behavior — is not described publicly. The size of the current twin database and the breadth of ICPs currently covered are unknown. The sourcing mechanism for real interview participants — how Auxos recruits people who match a customer's specific ICP — is not described. The third co-founder is not identified in the YC profile.

## Founder Interview Questions

1. How do you measure the accuracy of your customer twins against real customer behavior? What is your current validation methodology and what does the data show?
2. Walk me through a specific customer engagement: what was the question they asked, how many twins responded, and what did the customer do with the insight?
3. What is the failure mode when a twin gives a systematically wrong prediction, and how do you know when that has happened?
4. How do you source interview participants that match a customer's specific ICP, and what is the cost and time to build a new twin panel for a new ICP?
5. What percentage of a twin interview needs to happen before the model is accurate enough to use for decisions?
6. As LLMs improve, does the advantage of individual-specific grounding shrink? How do you think about the long-term defensibility of the approach?
7. Who are your first paying customers and what type of decision did they use Auxos for?
8. What is the confidence interval you provide on simulation outputs, and how do customers calibrate trust in the results?
9. How do you handle the ethical dimension of creating and querying AI replicas of real individuals? Do participants consent to being twinned, and does that consent extend to all future queries?
10. What is a decision a prospective customer made with Auxos that they would not have made without it, and what was the outcome?
