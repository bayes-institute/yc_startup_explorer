# Investment Memo: Dedalus Labs

**Batch:** YC S25 | **Stage:** Pre-Seed/Seed | **Location:** San Francisco, CA
**Category:** Developer Tools, AI Infrastructure, Workflow Automation, DevOps
**Group Partner:** Jared Friedman

---

## 1. Executive Summary

Dedalus Labs is building persistent compute infrastructure for AI agents -- described as "the fastest persistent computer for agents." The platform enables developers to deploy long-running, stateful agents on full Linux machines that spin up in under 50ms and never sleep. The value proposition is a combination of speed, persistence, and simplicity: complex agents deployable in five lines of code, paying only for active compute. The company was one of the most sought-after startups at YC S25 Demo Day (named in TechCrunch's top 9) and has generated significant early buzz around the "Vercel for AI agents" positioning. At ten people founded in 2025, Dedalus is extremely early but is operating in a rapidly expanding market as AI agent deployments accelerate across every industry.

---

## 2. Company Overview

| Attribute | Detail |
|---|---|
| Founded | 2025 |
| Batch | YC S25 |
| Team | 10 |
| Location | San Francisco, CA |
| Website | dedaluslabs.ai |
| Founders | Cathy Di, Windsor Nguyen |

Dedalus Labs provides the compute substrate for AI agents: full Linux machines that launch in under 50ms, maintain persistent state across sessions, and scale to zero when idle. The positioning is "Vercel for AI agents" -- the same abstraction that Vercel provided for web app deployment (zero-config, instant, pay-for-what-you-use) applied to the emerging AI agent deployment problem. The company has active GitHub presence and six open job postings, signaling a growth phase post-YC.

---

## 3. Problem and Market Opportunity

**The Problem:** AI agents have a fundamental infrastructure mismatch with existing compute platforms. Traditional serverless (AWS Lambda, Cloudflare Workers) is stateless and cold-start-constrained, making it poorly suited for agents that need persistent memory, long-running execution, and fast context restoration. Traditional VMs and containers (EC2, Docker) are stateful but slow to provision, expensive when idle, and require significant DevOps expertise to manage at scale. Agents that need to "remember" state between invocations -- a requirement for virtually all sophisticated agents -- have no clean infrastructure primitive to land on.

**The agent infrastructure gap:**
- Cold starts on Lambda can take 1-5 seconds -- catastrophic for latency-sensitive agent workflows
- VMs with full state preservation require always-on billing, making agent economics poor
- Existing sandboxed environments (E2B, Modal) are designed for shorter-lived code execution, not persistent long-running agents
- Developers are forced to engineer complex state serialization/restoration logic rather than focusing on agent behavior

**Market Size:** The AI agent market is projected to grow from ~$5B in 2024 to $47B+ by 2030 (CAGR ~47%). Every agent needs compute. If Dedalus captures even 5% of the compute spend associated with enterprise AI agent deployments, that represents multi-billion-dollar revenue potential. The infrastructure layer for AI agents may ultimately be as large as the cloud infrastructure layer for web applications -- a market worth hundreds of billions.

**Why Now:** AI agent adoption has crossed the chasm from research to production in 2024-2025, with enterprises deploying agents across customer service, software engineering, data analysis, and workflow automation. The infrastructure pain is acute and getting worse with each new agent deployment. Dedalus is entering at the right moment -- early enough to shape standards but late enough to have real customer demand to sell against.

---

## 4. Solution and Product

**Core offering:** Full Linux machines that launch in under 50ms. Agents get a real operating system with persistent file system, process state, and memory -- not a sandboxed runtime or a stateless function. The machine "wakes up" in under 50ms when the agent needs to run and suspends when idle, billing only for active compute time.

**Key differentiators:**
- **Sub-50ms cold start:** Near-instant context restoration vs. seconds for containers or VMs
- **True persistence:** Full Linux state preservation -- file system, processes, environment variables, installed dependencies -- all maintained between sessions
- **Never-sleep architecture:** Agents maintain their state indefinitely without requiring periodic "keep-alive" calls
- **Developer simplicity:** Complex agent deployment in five lines of code, abstracting away all infrastructure concerns

**Developer experience:** The positioning as "Vercel for AI agents" is strategic -- Vercel succeeded by making web deployment trivially simple. Dedalus is attempting the same abstraction: developers write agent code, Dedalus handles the persistent compute, scaling, and state management.

---

## 5. Business Model and Unit Economics

**Revenue model:** Usage-based billing for active compute time. Developers pay only when their agents are actively running, not for idle state preservation.

**Unit economics potential:**
- Usage-based models align incentives well -- customers pay proportional to value received
- As agent deployments scale, compute consumption grows proportionally with revenue
- The "pay for active compute" model is more capital-efficient for customers than always-on VMs, which increases willingness to pay for the efficiency gain
- Enterprise customers with high agent volume likely represent 80%+ of revenue from a small percentage of customers

**Infrastructure economics:** The underlying cost structure involves compute (likely cloud-rented), memory, and fast state restoration technology. Margin depends on the efficiency of the state snapshots and compute provisioning. Companies like Fly.io and Modal demonstrate that infrastructure businesses can achieve reasonable gross margins (40-60%) with efficient operations.

---

## 6. Traction and Metrics

**Notable signals:**
- Named among "9 most sought-after startups from YC Demo Day" by TechCrunch (September 2025)
- Featured in multiple Demo Day coverage pieces as a standout company
- Princeton co-founder profile in The Princetonian (April 2026) -- national press coverage
- 6 open job postings (strong signal of growth and capital deployment)
- Active GitHub repository (dedalus-labs)

**Unknowns:** Revenue, customer count, MoM growth, and ACV are not publicly disclosed. The Demo Day buzz is an encouraging leading indicator but not a substitute for traction data. The company is approximately 6-9 months post-YC graduation at the time of this analysis.

---

## 7. Competitive Landscape

| Competitor | Positioning | Key Difference |
|---|---|---|
| Modal | Serverless GPU/CPU for ML workloads | Strong brand; not specifically agent-persistent |
| E2B (e2b.dev) | Sandboxed code execution for AI agents | Shorter-lived execution; less persistent |
| Fly.io | Distributed app hosting with fast scale | General-purpose; not agent-optimized |
| Railway | Simple app deployment | General-purpose; no agent-specific features |
| AWS Lambda | Serverless compute | Stateless; cold start issues; no agent persistence |
| Replit | Collaborative coding + deployment | Developer-focused but not agent-infrastructure |
| Northflank | Container orchestration | Enterprise containers; not agent-optimized |

**Dedalus's differentiation:** The combination of sub-50ms cold start AND true Linux persistence AND agent-specific developer experience is not replicated by any current competitor. Modal is closest in the ML infrastructure space but is designed more for batch ML jobs than persistent agent state. E2B addresses code execution sandboxes but not long-running persistent agents.

**Competitive risk:** AWS, GCP, and Azure all have the engineering resources to build persistent agent compute primitives. The risk is that the hyperscalers bundle this capability into their existing offerings (Lambda with snapshot restore, Fargate with persistent state). However, hyperscalers have historically been slow to build developer-experience-first products, and the "Vercel effect" demonstrates that a developer-focused layer on top of cloud primitives can be enormously valuable even after the cloud providers build similar functionality.

---

## 8. Team Assessment

**Cathy Di (Founder):** Building agent infrastructure with a focus on developer experience. Active on X (Twitter) in the AI agent and developer tools community. The bio "let us build the wings so your agents can fly" is poetic but light on credential detail -- further diligence on technical background is warranted.

**Windsor Nguyen (Co-Founder):** Princeton dropout (covered by The Princetonian in April 2026). Former Amazon experience (background at Amazon overlaps with the CTO's trajectory). Strong systems engineering pedigree is implied by the technical problem being solved.

**Group partner:** Jared Friedman is a highly respected YC partner with deep experience in developer tools and infrastructure. His involvement is a meaningful signal.

**Team risk:** Ten people is a reasonable size for the stage, but the founders' backgrounds need more verification. The Princeton dropout narrative is a YC archetype but not by itself a credential. We need to understand the technical depth of the founding team on the specific problem of fast state snapshotting and persistent compute.

---

## 9. Technology and Moat

**Technical moat:** The sub-50ms cold start on a full Linux machine with persistent state is non-trivial. This likely involves:
- Efficient memory snapshot and restore (similar to CRIU -- Checkpoint/Restore In Userspace)
- Specialized hypervisor or container technology optimized for rapid state restoration
- Pre-warmed machine pool management
- Intelligent state compression and caching

If Dedalus has built proprietary technology around any of these primitives, it could create a meaningful technical lead. The speed advantage (50ms vs. seconds for naive approaches) requires genuine engineering innovation, not just good product design.

**Developer experience moat:** Once developers build agent workflows on Dedalus's APIs and tooling, switching requires re-engineering the infrastructure abstraction. This is similar to how Vercel created lock-in through its Next.js integration -- the product becomes part of the development workflow, not just a deployment target.

**Standard-setting potential:** If Dedalus's API design becomes the de facto standard for agent deployment (similar to how Kubernetes became the de facto standard for container orchestration), the network effects compound significantly. First-mover advantage in setting the agent infrastructure API standard is the highest-value outcome.

---

## 10. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Hyperscalers build native persistent agent compute | High | Move fast on developer experience and API standards; become the "Vercel layer" above cloud primitives |
| Speed advantage (50ms) erodes as competitors optimize | High | Continuously invest in state restoration R&D; expand differentiation into agent-specific features |
| Developer tool land-and-expand requires significant marketing | Medium | Focus on high-value agent builders; developer community investment |
| Business model dependent on agent adoption acceleration | Medium | Agent adoption is clearly accelerating -- this is a timing risk not a directional risk |
| Thin founding team credential depth | Medium | Due diligence on technical backgrounds; reference checks with Amazon colleagues |
| Infrastructure margins can be thin at early scale | Low-Medium | Focus on enterprise ACV to improve margin profile |

---

## 11. Investment Thesis and Recommendation

**Bull case:** Dedalus becomes the default compute substrate for AI agent deployments -- the Vercel of agent infrastructure. As the agent economy scales from thousands to millions of deployed agents across enterprise, the company captures infrastructure spend proportional to the total agent economy. In this scenario, Dedalus could generate hundreds of millions in ARR and exits at 10-20x revenue as an infrastructure platform.

**Bear case:** AWS releases "Lambda with persistent state" or a similar product, commoditizing the core value proposition. Without a developer experience or ecosystem advantage sufficient to overcome the hyperscaler distribution, Dedalus struggles to maintain its market position. The company becomes a small niche infrastructure player acquired below expectations.

**Verdict: POSITIVE -- Recommend investment with follow-up diligence on technical depth and early customer traction.**

Dedalus is operating in exactly the right market at exactly the right time. The agent infrastructure problem is real, the technical approach is sound, and the "Vercel for agents" positioning is strategically brilliant. The TechCrunch Demo Day recognition and six open job postings are encouraging signals. Key diligence items: founder technical credentials (specifically around the state snapshot technology), any early customer or revenue data, and a technical deep-dive on the cold-start architecture to validate the 50ms claim and its defensibility.

---

## 10 Key Questions for the Founders

1. **What is the underlying technical mechanism for sub-50ms cold start on a full Linux machine -- are you using CRIU, a custom hypervisor, pre-warming, or something proprietary?** This is the core technical claim and we need to validate its durability against a well-resourced competitor.

2. **What is your current customer count, MoM growth rate, and any revenue metrics you can share?** Demo Day recognition is encouraging, but we need to see actual customer adoption data to underwrite the investment.

3. **Who are your first 10 customers, what are they using Dedalus for, and what feedback have you gotten on the product?** Early customer profiles tell us whether the product-market fit hypothesis is validated in the real world.

4. **How do you think about the AWS Lambda with snapshot restore scenario -- specifically, if AWS launched "persistent Lambda" tomorrow, what would be your response?** We want an honest, prepared answer on the hyperscaler risk.

5. **What does your API look like for agent developers, and how does it compare to Modal's or E2B's developer experience?** The developer experience moat depends on the quality and depth of the API abstraction.

6. **Windsor -- walk me through your Princeton work and Amazon experience as it relates to the technical problem Dedalus is solving.** We need to validate the technical credibility of the founding team before committing capital.

7. **What is your gross margin profile at current scale, and what does the margin trajectory look like as you grow?** Infrastructure margins can be thin -- we want to understand the economics at scale.

8. **How are you thinking about the build vs. buy decision on the underlying compute layer -- are you running on AWS/GCP/Azure, building on bare metal, or something else?** This affects both your cost structure and your strategic dependencies.

9. **What is your current burn rate, the capital raised to date, and your runway?** Post-YC, we need to understand the funding situation and the timeline to the next milestone.

10. **What does your vision look like in three years -- are you an infrastructure layer that other products build on, or do you see Dedalus eventually owning the agent orchestration and logic layer as well?** The answer shapes how we think about the long-term competitive positioning and exit scenarios.
