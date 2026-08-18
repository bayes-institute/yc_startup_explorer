# Fabraix (fabraix.com) — VC Analyst Investment Memo

**YC Batch:** S26
**Headquarters:** San Francisco, CA
**Category:** AI Security / Offensive AI / Automated Red-Teaming
**Team:** 2
**Website:** https://fabraix.com
**YC Partner:** Jon Xu
**Data Confidence:** Medium — strong product description and benchmark data; very early stage; limited public traction metrics

---

## The Industry Reality and Underlying Pain

AI agents are being deployed into production at a pace that has outrun the security discipline required to do it safely. An AI agent in 2025 is not a chatbot — it is a system with real permissions: the ability to send emails on behalf of users, query databases, execute financial transactions, modify records, and control integrations with external services. When such a system is compromised by an adversarial input, the consequences are not a leaked response — they are actions taken in the real world that may be irreversible.

The fundamental security challenge with AI agents is that they are non-deterministic in a way that traditional software is not. In traditional software, a function given the same inputs produces the same output. AI agents break this contract: the same user input can produce different agent behavior across runs because of stochastic model outputs, contextual sensitivity to preceding conversation, and emergent properties from the interaction of model, prompt, tools, and data context. A vulnerability that does not trigger during ten test runs may trigger on the eleventh when the input lands in a slightly different conversational context.

This non-determinism creates two compounding problems for traditional security approaches. First, manual human red-teaming cannot explore a combinatorial space of multi-turn attack sequences efficiently. A human pentester can probe an AI agent for hours and miss attack paths that a systematic adversarial AI explores in minutes across thousands of parallel simulations. Second, point-in-time security assessments become invalid almost immediately. An AI agent's behavior is determined not just by its application code but by its model version, system prompt, available tools, and data in its context window — any of which can change without a code deployment. A $500,000 red-team engagement completed in January may be irrelevant by March because the model was updated or a new tool was added.

The regulatory environment is crystallizing around these concerns. The EU AI Act, ISO 42001, MITRE ATLAS, and AIVSS (AI Vulnerability Scoring System) are establishing frameworks and compliance requirements specifically for AI security. Enterprise security teams that have signed off on traditional software security reviews for decades now have AI agent deployments on their approval queues that they do not know how to evaluate.

---

## Why This Problem Deserves a Company, and Why Now

The conditions for an AI-native red-teaming company did not exist two years ago and will be taken for granted two years from now. The window is now.

The capability trigger is the emergence of AI agents powerful enough to conduct meaningful adversarial campaigns. Running a sophisticated, multi-turn, adaptive attack against an AI agent requires an attacker that can reason across turns, adapt its strategy based on how the target responds, generate novel attack payloads for specific modalities (voice, image, document, web), and run thousands of parallel simulations. This requires frontier model-level capability deployed in an offensive harness — something that became technically feasible only in the last 12-18 months.

The urgency trigger is the acceleration of enterprise AI agent deployment. In 2023, most AI agent deployments were internal productivity tools with limited permissions. In 2025, companies are deploying customer-facing agents with access to account information, transaction capabilities, support ticket systems, and in some cases physical infrastructure controls. The attack surface is growing faster than the security discipline.

The benchmark evidence is striking. Fabraix's Nyx achieves a 78% attack success rate on AgentHarm (a leading benchmark for AI attack capability) compared to 67% for GPT-5.6 Sol — meaning Nyx outperforms the most capable general-purpose frontier model at offensive AI security. This is not a marginal improvement; it is a qualitatively different capability.

The founder pedigree is directly on point. Ahmed Aly was the first data scientist at Two (Sequoia-backed B2B payments), where he built AI systems for adversarial environments — specifically fraud detection and prevention against sophisticated attackers on $1B+ in annual transactions, averting $50M in losses for Fortune 150 companies. Building AI that wins adversarial games in a financial context is the exact same problem structure as offensive AI security testing. Ibrahim Abdu built AI agents at Meta to debug production errors, built a proprietary compiler/database at TradingHub for algorithmic insider trading detection, and has an Oxford PPE background unusual for a technical security role but highly relevant for reasoning about adversarial game theory.

## What Customers Did Before

Organizations needing to assess the security of their AI agent deployments had options ranging from inadequate to nonexistent:

1. **Traditional penetration testing firms.** Well-established for evaluating software security; deeply inadequate for AI agents. A human pentester probing an AI agent fires canned adversarial prompts and misses the multi-turn, adaptive, multi-modal attack paths that sophisticated adversaries actually use. Cost: $50,000-500,000 per engagement. Timeline: weeks. Frequency: once per year. Result: a point-in-time report that is outdated before the ink is dry.

2. **Internal red-team exercises.** Large AI companies (Anthropic, OpenAI, Google DeepMind) have internal red teams; most enterprise companies do not. Even those that do typically have security professionals who understand AI conceptually but cannot run systematic adversarial campaigns at the scale that an automated system can.

3. **Open-source tools (Garak, PyRIT).** Static prompt libraries that fire adversarial inputs and check responses. No multi-turn reasoning, no adaptive strategy, no multi-modal attack surfaces, no indirect prompt injection simulation. Useful for basic hygiene; useless for sophisticated threat modeling.

4. **Nothing.** The most common option. Most companies deploying AI agents have done no formal adversarial security testing whatsoever. They rely on the foundation model provider's safety training and their own intuition about what might go wrong.

---

## Product Mechanics

Nyx is Fabraix's offensive AI security agent. It operates as a black-box attacker — no source code access, no model weights, no system prompt, no network access to the target — exactly as a real adversary would.

**Attack library:** 10,000+ adversarial strategies covering the known taxonomy of AI agent vulnerabilities: prompt injection (direct and indirect), goal hijacking, tool misuse, data exfiltration, instruction override, social engineering patterns, multi-step manipulation sequences, and alignment-breaking techniques.

**Multi-turn, adaptive campaigns:** Nyx reasons across turns, observing the target agent's responses and adapting its attack strategy accordingly. This mirrors how sophisticated human attackers actually work — not firing a single adversarial prompt but conducting a conversation designed to gradually shift the agent's behavior.

**Indirect prompt injection:** The most sophisticated attack vector against AI agents is not asking the agent directly to do something malicious — it is placing malicious instructions in content that the agent processes (a web page it browses, a document it reads, an email it summarizes). Fabraix maintains controlled replicas of SaaS products and websites to simulate these attack surfaces, deploying test environments on the fly for agents that browse the web or process documents from external sources.

**Multi-modal:** Nyx tests across text, voice, images, and documents. Browser agents, document-processing agents, and voice agents each have distinct attack surfaces requiring distinct attack capabilities.

**Massive parallelism:** Thousands of simulations run concurrently. Coverage scales with compute, not human headcount.

**Continuous CI/CD integration:** Nyx can be run as a scheduled security scan that automatically re-tests an agent whenever a new model version, system prompt update, or tool addition is deployed.

**Output:** AIVSS-scored pentest reports with reproduction steps and remediation guidance. The ACE (Adversarial Cost to Exploit) metric translates attack success into economic terms — how much compute would a rational attacker need to invest — which is more actionable than binary pass/fail.

## Key Wedge: Benchmark Superiority and Self-Improving Loop

Nyx's 78% attack success rate on AgentHarm vs. 67% for GPT-5.6 Sol is the company's most important public claim. If verified independently, this is a foundational moat: Fabraix has built an offensive AI capability that surpasses what the most capable general model can do at this specific task. This is achieved through specialization — every architecture decision, training run, and attack library expansion is optimized for the single objective of breaking AI agents.

The self-improving loop compounds this advantage. Every attack run generates training signal. Adversarial techniques that succeed become more prominent in future campaigns. Defenses that block attacks get probed from new angles. This is the same dynamic that makes AlphaGo-style self-play so powerful — the system improves with use and the improvements are proprietary.

The ACE benchmark and open-source playground create research community engagement that is both a moat-building move and a talent funnel. Published research on AI security economics attracts academic researchers, practitioners, and enterprise customers who trust transparent methodology over marketing claims.

---

## Customer Profile

**Primary buyer:** CISOs and AI safety/governance leads at enterprises deploying customer-facing AI agents.

**High-priority verticals:**
- **Financial services:** Banks and fintech companies with AI agents handling accounts and transactions. Monzo is referenced as a customer — a digital bank with millions of customers. Regulatory exposure is extreme.
- **Healthcare:** AI agents handling clinical conversations or patient triage with HIPAA and patient safety implications.
- **Insurance:** AI agents for claims processing, underwriting communication, and fraud detection.
- **Enterprise SaaS:** Companies embedding AI agents into their products that handle customer data.
- **Government and defense:** AI agents with access to sensitive systems; compliance requirements are well-funded.

---

## Business Model and Pricing

**Free (Researchers):** Non-commercial access by application. 1 target, core interaction library, standard findings report, community support.

**One-Off Scan:** Custom pricing per agent. Full adversarial audit — one agent, full coverage, 10,000+ strategies, AIVSS-scored pentest report, reproduction steps, remediation guidance.

**Continuous:** Monthly subscription by usage. Multiple targets, CI/CD and scheduled scans, newly discovered attacks added continuously, findings dashboard, regression tracking, priority support.

**Enterprise:** Dedicated infrastructure, SSO, audit logging, custom SLAs, policy-template coverage for EU AI Act/ISO 42001/MITRE ATLAS, hands-on remediation support.

The pricing structure reflects a land-and-expand strategy: win with a one-off scan, convert to continuous subscription, upsell to enterprise compliance coverage.

## Competitive Landscape

| Competitor | Type | Gap vs. Fabraix |
|---|---|---|
| Garak / PyRIT | Open-source scanning | Static prompt libraries, no adaptive multi-turn attacks, no indirect injection simulation |
| Lakera / Rebuff | Prompt injection defense | Defense-side detection, not offense-side attack simulation |
| Protect AI | MLSecOps platform | Broader scope (model security, supply chain), less focused on agent red-teaming |
| Mindgard | AI penetration testing | Earlier-stage, less sophisticated attack capability |
| Adversa AI | AI red-teaming advisory | Consulting-heavy, less automated |
| Human red-team firms (NCC, Bishop Fox) | Traditional pentesting | Point-in-time, expensive, no AI-specific depth, cannot do continuous testing |

The competitive moat is an AI security capability that compounds with use and cannot be easily replicated by adding an AI feature to a traditional security product. The risk is that well-funded, broad-based security companies (CrowdStrike, Palo Alto Networks, SentinelOne) build AI-specific red-teaming as part of their platform. Fabraix's defense must be technical depth and speed of iteration that a large platform cannot match.

---

## What Is Missing from Public Data

- **Revenue** — S26, 2026 founding, 2-person team; revenue is likely in early customer or pre-revenue stage.
- **Customer count beyond "dozens of Fortune 500"** — specifically how many paying customers, contract sizes, and what fraction are on recurring subscriptions.
- **Team depth** — 2 people for the scope of what is described. Hiring plan is a critical question.
- **Independent benchmark verification** — the AgentHarm 78% figure is from Fabraix's own testing. External replication would significantly strengthen this claim.
- **Technical details of SaaS replica maintenance** — maintaining controlled replicas for indirect injection testing is operationally complex and understated in public materials.

---

## Expansion Path

**Phase 1 (current):** Establish proof-of-concept at a small number of design-partner enterprises in financial services. Demonstrate that Nyx finds real vulnerabilities that manual testing and basic tools miss.

**Phase 2:** Move to continuous subscription model as the primary revenue driver. Target mid-to-large enterprises deploying AI agents at scale in regulated industries where compliance requirements create mandatory demand for security documentation.

**Phase 3:** Expand the compliance angle. As the EU AI Act comes into full force, the AIVSS scoring and policy-template coverage become a board-level compliance requirement, expanding the buyer from CISO to General Counsel and Chief Compliance Officer.

**Phase 4:** The ACE benchmark and open-source playground create a standards body positioning. If Fabraix's framework for measuring adversarial cost becomes the industry standard for AI security economics, they gain the same category-defining position that CVSS has in traditional vulnerability scoring.

**Product expansion:** From attacking AI agents to helping organizations fix the vulnerabilities found — an AI security remediation platform that translates findings into guardrails, training signals, and system prompt improvements.

## Ten Founder Interview Questions

1. The 78% AgentHarm attack success rate vs. 67% for GPT-5.6 Sol is your most compelling public claim. Has this been independently verified by third parties, and how do you plan to maintain benchmark superiority as frontier models improve their own offensive capabilities?

2. You describe dozens of Fortune 500 companies as customers. How many are paying vs. free research access, and what does the distribution between one-off scan and continuous subscription look like? What is the average contract value?

3. At 2 people, you are describing a product with 10,000+ attack strategies, multi-modal testing, maintained SaaS replicas for indirect injection testing, and a self-improving learning loop. What does the technical architecture look like, and what is your first wave of hiring?

4. Ahmed, your background at Two was building AI for adversarial financial environments — fraud detection at $1B+ in transactions. What specific techniques from that work transferred directly into how Nyx attacks AI agents, and what was genuinely new that you had to invent?

5. The indirect prompt injection attack surface — where you maintain controlled replicas of websites and SaaS products — is operationally complex. How do you keep those replicas current, and what happens when an agent browses a real website that is not in your replica set?

6. A CISO at a major bank wants to use Nyx to test their customer-facing AI agent. Walk me through the specific conversation: what data do they have to share with you, what assurances do you give about that data, and what does the legal review process typically look like?

7. The Continuous tier — Nyx in the CI/CD pipeline — is clearly the highest-value commercial model. How does integration work in practice? Is it a webhook, an API call, a separate deployment in the customer's infrastructure, or something else?

8. The EU AI Act is your most cited regulatory driver. Which specific articles create mandatory security testing requirements for the kinds of AI agents your customers deploy, and how do your pentest reports map to the documentation requirements regulators will ask for?

9. Ibrahim, you built a proprietary compiler/database at TradingHub for algorithmic insider trading detection. How does the experience of building systems to detect adversarial behavior in financial markets map to building systems to generate adversarial behavior against AI agents?

10. What happens to your business model when OpenAI, Anthropic, or Google builds AI agent security testing directly into their platforms as a native feature? Is your response that Nyx is better, that you are model-agnostic, or that the compliance and reporting layer is where the value ultimately lives?
