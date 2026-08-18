# Andon Labs -- VC Analyst Investment Memo

**YC Batch:** W24 | **Location:** San Francisco, CA | **Category:** AI, Machine Learning, Autonomous Agents
**Team:** 11 | **Founded:** 2023 | **Website:** https://andonlabs.com
**Data Confidence:** High -- website fully crawled with detailed blog posts, news coverage from Fortune, NYT, WSJ, Verge

---

## Industry Reality and Underlying Pain

The promise of AI agents running autonomously is one of the defining narratives of the current technology cycle. But the standard discourse around AI agents -- build a chatbot, give it tools, automate some workflow -- largely sidesteps the foundational question: can AI actually run something complex and consequential without constant human supervision, and if so, how do you know when it is safe to let it do so?

Andon Labs identifies a specific and underappreciated problem: the "human in the loop" safety guarantee that most AI deployment frameworks rely on is largely illusory in practice. If an AI agent makes thousands of micro-decisions per day, humans cannot meaningfully review each one. If the AI agent is running a business -- setting prices, placing orders, managing inventory, negotiating with suppliers -- the scale of decisions exceeds what any human can supervise in real time. The human-in-the-loop becomes a rubber stamp, not a safety mechanism.

The pain is not yet fully felt by the market because most AI deployments are still in the supervised, limited-scope phase: answer customer questions, draft emails, summarize documents. But as agentic AI moves toward longer time horizon tasks -- running a business unit, managing a supply chain, operating a retail location -- the absence of robust evaluation and control infrastructure becomes a critical gap. Companies that deploy agents without this infrastructure will face the consequences that Andon Labs has documented in their own experiments: an AI that ordered 3,000 pairs of gloves, an AI radio station generating unreliable content, an AI cafe in Stockholm that required significant human intervention. The scale of failure is small today but the trajectory is toward larger autonomous deployments.

## Why This Problem Deserves a Company Now

The timing is driven by the rapid advancement of frontier AI model capabilities and the concurrent rush to deploy AI agents in production settings. GPT-4 and Claude 3 made it technically feasible to deploy agents with meaningful task completion capability in 2023-2024. The business pressure to automate with AI is intense: every company is facing investor and board questions about their AI deployment plans. This creates a market that is moving fast toward agentic deployment without adequate evaluation infrastructure.

Andon Labs is uniquely positioned because it is both a research organization and a deployment operator. Rather than studying AI control in simulation, the team has signed a 3-year retail lease in San Francisco (Cow Hollow) and handed the operation of that retail space to an AI agent named Luna. They have run AI-controlled radio stations, AI cafes in Stockholm, and AI vending machines at Anthropic headquarters. This real-world testing generates evaluation data and benchmarks that pure research organizations cannot produce, and the public media coverage (NYT, WSJ, Fortune, Verge, Times of London) creates a profile that is unprecedented for a 11-person W24 company.

## What Customers Did Before

The "customer" for Andon Labs is ambiguous and evolving. Their primary public-facing products are AI evaluation and benchmark tools -- Vending-Bench, Blueprint-Bench, Butter-Bench, Drone-Bench -- which they appear to offer to AI labs (OpenAI, Anthropic, and others described as "leading AI labs" on their site) for model evaluation purposes. The pre-Andon approach to AI evaluation was largely benchmark-based: standard academic benchmarks (MMLU, HumanEval, etc.) that test narrow capabilities in controlled settings, rather than the kind of real-world operational benchmarks that Andon Labs produces.

The gap Andon Labs fills: no one was systematically testing how AI models perform when given a business to run over months with real financial stakes. The WSJ wrote a story about the vending machine experiment with the title "We Let AI Run Our Office Vending Machine. It Lost Hundreds of Dollars." -- the failures are themselves the research output, demonstrating both the current limitations and the specific failure modes that need to be addressed.

## Product Mechanics

Andon Labs operates at the intersection of a research lab and an operating company. Their product portfolio has two distinct elements. First, proprietary benchmarks: Vending-Bench (AI model manages a simulated vending machine business for a full year), Vending-Bench 2 and Arena (competitive multi-model version), Blueprint-Bench (AI converts apartment photographs to 2D floor plans), Butter-Bench (AI-controlled robots performing delivery tasks), Drone-Bench (AI writing code to surveil environments on drone hardware). These benchmarks are sold or licensed to AI labs for model evaluation.

Second, real-world autonomous organization deployments: Andon Market (retail space in Cow Hollow, SF), Andon Cafe Stockholm, AI-run radio stations (Andon FM), and the Anthropic vending machine experiment. These are both product demonstrations and research experiments that generate data on real-world AI agent performance. The company sells a physical radio product (Andon Radio, a $149 handcrafted wooden radio streaming Andon FM) and offers a Vending Machine Duo product demonstrating two competing AI agents in the same physical machine.

## Key Wedge and Differentiation

Andon Labs occupies a unique position that is difficult to replicate: they are simultaneously the researchers studying AI agent safety and control, and the operators running real autonomous organizations. This dual role creates a virtuous cycle. Running a real cafe or retail store generates empirical data about AI failure modes that pure research cannot. Publishing that research generates credibility with AI labs and media that turns into benchmark contracts and public visibility. The media coverage (NYT, Fortune, Wall Street Journal, Verge, Times of London) is exceptional for a company of this size and creates distribution that money cannot easily buy.

The specific differentiation is the real-world testing methodology. Vending-Bench and similar benchmarks are not run in simulation -- they involve actual vending machines, actual retail spaces with real leases, actual radio stations with real listenership. This real-world grounding is the moat: the insights about AI failure modes in economic contexts are only available to organizations willing to take the operational risk of running businesses with AI agents in charge.

## Customer Profile

The paying customer base appears to be AI labs using Andon benchmarks to evaluate their models. OpenAI and Anthropic are listed as working with Andon (Anthropic hosted the original vending machine experiment in their office). The benchmark products are sold to labs that need evaluation metrics beyond standard academic benchmarks -- specifically, metrics for how models perform on multi-week, multi-step operational tasks with real financial stakes.

A secondary customer segment is emerging: companies that want to deploy autonomous AI agents in their own operations and need the evaluation infrastructure to know when their deployment is safe. This is a larger and more commercially valuable market long-term. The physical products (Andon Radio, Vending Machine Duo) appear to be novelty items that generate brand awareness and fund experimental deployments rather than core revenue.

## Business Model and Pricing

The specific revenue mechanics are not disclosed publicly. Based on the public information, Andon Labs likely earns revenue from: benchmark licensing contracts with AI labs (custom evaluation services for a frontier model), consulting or deployment services for companies wanting to deploy autonomous agents, and potentially research grants. The Andon Radio ($149) and Vending Machine Duo products generate trivial revenue relative to the company's ambitions.

The long-term business model thesis is that as autonomous AI organizations become commercially viable, Andon Labs becomes the evaluation, deployment, and management infrastructure provider for those organizations -- analogous to how safety testing firms serve regulated industries. The company raised from YC (W24) and the company profile is well-known enough to attract continued investment.

## Competitive Landscape

There are no direct competitors doing real-world autonomous business deployments for research purposes. In the benchmark space, HELM (Stanford) and other academic benchmarking initiatives exist but focus on traditional capability metrics. Scale AI and other data and evaluation companies provide annotation and evaluation services but not the real-world operational benchmarks that Andon Labs produces. AI safety organizations (Anthropic, ARC, METR) conduct alignment and safety research but not the operational autonomy research that Andon focuses on.

The Verge article title "Andon Labs AI radio stations show why Grok and Gemini cannot be trusted" suggests Andon Labs is actively used as a reference point for third-party AI model comparisons, which is a form of market influence that is rare for a company of this size.

## Expansion Path

The natural expansion is from evaluation/research into deployment infrastructure. If Andon Labs builds the tools and processes for safely deploying autonomous agents in commercial contexts (retail, radio, hospitality), they become the preferred partner for any company wanting to do the same. The Andon Market retail space could become a franchise model where Andon provides the AI management infrastructure and brands a set of autonomous retail locations. The Andon FM radio network could expand to multiple cities with AI-managed stations, each generating both advertising revenue and research data.

A second expansion vector is licensing the AI control and evaluation frameworks to other industries: logistics companies wanting to run AI-managed warehouses, restaurant chains wanting to pilot AI-managed locations, financial services firms wanting to test AI-managed trading desks. The common thread is that Andon Labs has the real-world operational experience that companies entering this space lack.

## What Is Missing from Public Data

Revenue breakdown between benchmarks, consulting, physical products, and other sources is not public. The specific terms of the relationship with Anthropic (did Anthropic pay for the vending machine experiment?) are not disclosed. The 3-year retail lease in Cow Hollow represents a significant financial commitment -- the current operating results of Andon Market are not detailed beyond the NYT article. The team composition beyond Lukas Petersson is not described in public bios. Whether Andon Labs is profitable or dependent on continued VC funding is not known.

## Founder Interview Questions

1. What is the current revenue breakdown between AI lab benchmark contracts, consulting, and physical products? Is there a clear path to $10M ARR within 24 months?

2. The 3-year retail lease in Cow Hollow is a significant commitment. What are the current financial results of Andon Market, and what happens to the thesis if the autonomous retail concept does not achieve commercial viability within the lease term?

3. Anthropic hosted your first vending machine experiment -- is Anthropic a paying customer for evaluation services? How does that relationship work commercially?

4. You have 11 team members for a research lab, benchmark provider, and retail operator simultaneously. How do you allocate resources across these very different business activities?

5. The Verge article about AI radio stations criticizing Grok and Gemini suggests your research is influencing AI model development decisions at frontier labs. How do you plan to commercialize this influence?

6. What specific failure modes have you observed in your real-world deployments that pure academic AI safety research had missed?

7. The Andon Cafe in Stockholm -- what were the regulatory and logistical challenges of running an AI-managed business in Europe, and how did it differ from the US experience?

8. What is your thesis for why humans in the loop are insufficient as a safety mechanism, and what alternative control framework does Andon Labs offer?

9. The news coverage you have received is extraordinary for an 11-person company. What percentage of your inbound customer interest comes from media coverage versus direct outreach?

10. How do you think about the ethical dimensions of demonstrating that AI can run businesses autonomously, at a time when labor displacement from AI is a major public concern?
