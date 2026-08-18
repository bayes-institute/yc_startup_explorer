# Riverbank - Investment Memo

**Company:** Riverbank
**Batch:** S25 (Summer 2025)
**Stage:** Early (1 founder)
**Location:** Boston, MA
**Tagline:** AI-native Red Teaming and Offensive Security
**Website:** https://www.riverbank.sh/

---

## 1. Industry Reality and Underlying Pain

The cybersecurity market has long operated on a fundamental paradox: organizations pay for assurance they rarely receive. Traditional penetration testing is episodic, expensive, and scoped in ways that systematically miss what sophisticated adversaries actually exploit. A typical enterprise engagement runs $15,000-$150,000, lasts two to four weeks, and produces a report outdated within days of delivery. The security team gets a snapshot of a static attack surface while their cloud environments, codebases, and third-party integrations change daily.

Automated vulnerability scanners -- Nessus, Qualys, Rapid7 -- fill the gap but only in surface area, not depth. They identify known CVEs and misconfigurations at machine speed, but they cannot chain vulnerabilities together, cannot reason about business logic flaws, and cannot simulate the judgment of an adversary who adapts to defenses in real time. The result is a $3B+ pentesting market that operates mostly as a compliance checkbox function rather than a genuine security assurance mechanism.

The deeper structural pain is on the demand side: the ratio of attackers to defenders has never been worse, and the sophistication of the attacker pool has risen sharply with the proliferation of AI tooling in the criminal and nation-state ecosystem. Defenders need asymmetric leverage that traditional approaches cannot provide.

---

## 2. Why This Problem Deserves a Company Now

Three forces have converged to make an AI-native red team viable for the first time in 2025. First, large language models now demonstrate meaningful ability to reason over complex system architectures, identify logic flaws, and generate novel attack sequences. Second, agentic frameworks allow these models to operate tool-use loops autonomously: reconnaissance, exploit development, lateral movement, and reporting can be orchestrated without human intervention at each step. Third, the supply of skilled human red teamers is structurally constrained -- the talent pipeline from government programs (NSA, DoD, Cyber Command) is finite, and compensation pressure has driven costs beyond what most mid-market enterprises can sustain for continuous coverage.

A hybrid model -- AI swarms directed by expert human operators -- can deliver coverage that neither pure automation nor pure human labor can match at the price points the mid-market can afford.

---

## 3. What Customers Did Before

Before Riverbank, organizations had three imperfect options. First, traditional pentest firms: expensive, periodic, human-bottlenecked engagements from Coalfire, NCC Group, and Rapid7 Managed Testing. Second, automated scanners: tools like Tenable, Qualys, and Rapid7 Insight VM provide continuous but shallow coverage -- they miss everything that requires multi-step reasoning or context. Third, in-house red teams: large enterprises build internal offensive security capabilities, but this is capital-intensive and available only to organizations that can afford dedicated security engineering headcount.

The middle market -- companies too large to ignore offensive security but too small to maintain in-house red teams -- has been chronically underserved. They run quarterly or annual pentests for compliance and live with the illusion of coverage in between.

---

## 4. Product Mechanics

Riverbank combines AI agent swarms with experienced human operators drawn from NSA and DoD backgrounds. The AI layer handles the high-volume, parallelizable work: automated reconnaissance, vulnerability enumeration, exploit attempt generation, and results aggregation across large attack surfaces. The human operator layer provides strategic direction, target prioritization, novel attack path design, and findings interpretation.

The swarm architecture is key: rather than a single agent operating sequentially, Riverbank deploys multiple AI agents in parallel across different attack vectors, compressing what would take a human red team weeks into hours. This matters because modern attack surfaces -- cloud infrastructure, APIs, identity systems, third-party integrations -- are too large for sequential testing to achieve meaningful coverage within practical time windows.

---

## 5. Key Wedge and Differentiation

The primary wedge is the ex-NSA and DoD founder credential applied to an AI-native architecture. NSA offensive operators are among the most skilled in the world -- the pipeline from Tailored Access Operations to private industry carries significant reputational signal in the security buyer community. This credential reduces the trust gap that would otherwise make selling an autonomous offensive security tool to risk-averse security teams extremely difficult.

The differentiation claim rests on two pillars: (1) finding vulnerabilities that traditional scanners miss -- specifically chained, logic-flaw, and context-dependent vulnerabilities that require adversarial reasoning rather than signature matching; and (2) delivering this at a cadence and cost structure that makes continuous coverage accessible to the mid-market. The defensibility comes from proprietary attack playbooks, agent orchestration IP, and operator expertise -- none of which are easily replicated by a software-only competitor.

---

## 6. Customer Profile

Primary targets are mid-market and enterprise organizations with genuine security risk exposure that lack budget or talent for dedicated internal red teams: financial services firms ($100M-$5B revenue), healthcare technology companies with sensitive data obligations, government contractors with compliance requirements, and fast-growing SaaS companies undergoing security due diligence for sales, fundraising, or M&A.

The security buyer is typically a CISO, VP of Security, or Head of Security Engineering. Procurement involves security team evaluation and often legal review given the sensitive nature of authorizing offensive testing. Procurement cycles run 60-120 days at enterprise scale.

---

## 7. Business Model and Pricing

The most likely pricing architecture combines: (1) an annual subscription for continuous monitoring and access to AI agent swarms, priced relative to attack surface complexity (number of assets, scope); and (2) premium tiers for human operator involvement, findings review sessions, and custom attack scenario development. This mirrors how managed security services are priced.

At scale, the unit economics should favor Riverbank strongly: AI agent compute costs scale linearly while marginal human operator costs are largely fixed, allowing gross margins well above traditional services businesses (capped at 30-50% due to headcount) as the AI layer handles a growing share of the work.

---

## 8. Competitive Landscape

**Traditional pentest firms:** Coalfire, NCC Group, Rapid7 Managed Testing, Secureworks. Expensive, periodic, human-dependent. Carry significant brand trust with enterprise buyers but not structurally competitive with a continuous AI-native model.

**Automated scanners:** Tenable, Qualys, Rapid7, CrowdStrike Falcon. Broad surface coverage but shallow depth. No adversarial reasoning capability.

**AI-adjacent competitors:** Horizon3.ai (NodeZero), Synack (crowdsourced hybrid), Hadrian, Pentera. Horizon3 is the most direct analog -- founded by NSA veterans, deploys autonomous pentesting via AI, and has raised significant capital with a head start.

The key competitive question is whether Riverbank's NSA-trained operator layer and agent architecture produce meaningfully different findings than Horizon3/Pentera, or whether the market converges on similar AI capabilities within 18-24 months.

---

## 9. Expansion Path

The natural expansion sequence: (1) win mid-market accounts on pentesting as a service, building a library of attack playbooks and proving finding quality; (2) expand into continuous red team retainers with always-on AI monitoring; (3) move upstream into enterprise with more complex custom engagements; (4) expand attack surface coverage to include physical security, social engineering, and supply chain.

The data moat is significant: every engagement generates labeled findings data that improves the AI agent's attack reasoning. Adjacent product lines could include red team training simulation, threat intelligence derived from attack pattern data, and compliance reporting automation.

---

## 10. What Is Missing from Public Data

Critical unknowns: (1) what the AI agent actually does differently from a sophisticated scanner -- whether it genuinely chains vulnerabilities and reasons about business logic; (2) whether Riverbank has paying customers and early retention data; (3) the team beyond Carter Pry -- a 1-person team at S25 stage needs to scale rapidly; (4) unit economics of human operator time versus AI compute -- the margin story depends on getting this ratio right; and (5) how the product handles liability and authorization at scale -- automated offensive tooling creates legal exposure that needs careful management.

---

## 11. Founder Interview Questions

1. What does Riverbank's AI agent actually do that Horizon3/NodeZero or Pentera does not? Walk me through a specific vulnerability chain your system found that a traditional scanner would have missed, and explain what in your architecture enabled that discovery.

2. You describe a hybrid human-AI model. What is the current ratio of AI-driven work to human operator time per engagement, and what is your target ratio at scale? How does the margin profile change as that ratio shifts?

3. What does your current customer pipeline look like? Are there paying customers, and if so, what does the buying process look like -- who champions the purchase, what triggers the decision, and what does onboarding produce?

4. The NSA pedigree is a powerful trust signal. How do you operationalize that in the sales process -- is it a personal brand sale dependent on Carter being in every deal, or have you found a repeatable motion that works without founder-led selling?

5. Horizon3 (NodeZero) has been doing AI-driven autonomous pentesting since 2019 and has raised over $100M. What is your candid assessment of their current capability gap, and what gives you confidence you can differentiate?

6. Automated offensive tooling raises serious authorization and liability questions. How do you handle scope definition, engagement authorization, and the legal indemnification question when an AI agent causes unintended damage to a customer environment?

7. The talent model for human operators is critical -- ex-NSA and DoD operators are scarce and expensive. How are you sourcing operators, what does the compensation model look like, and how does it scale as you add customers?

8. Security buyers are notoriously conservative about who they let into their environments. What does your trust-building process look like with a new enterprise prospect, and what is your current sales cycle length and win rate?

9. What attack surfaces are you prioritizing first -- cloud infrastructure, web applications, internal network, APIs -- and why? Is your agent architecture optimized for a specific surface, or genuinely generalist?

10. Where does the data from engagements go, and how are you using it to improve the AI agent? Do customers own their engagement data, or do you retain rights to use it for training? How have customers responded to that question?
