# Investment Memo: Lilac

**Batch:** S25 | **Stage:** Seed | **Team:** 4 | **Location:** San Francisco, CA
**Website:** https://getlilac.com | **YC Profile:** https://www.ycombinator.com/companies/lilac

---

## 1. Industry Reality and Underlying Pain

The GPU compute market is defined by a persistent structural paradox: enterprises and hyperscalers continuously over-provision GPU capacity to ensure workload headroom, while AI startups and researchers are priced out of or rationed from the same resource they desperately need. The result is a two-sided waste problem. On one side, enterprise data centers and cloud providers run GPUs that sit idle 20-60% of the time outside peak inference or training windows — capacity that is fully powered, cooled, depreciated, and leased, but generating zero revenue. On the other side, early-stage AI companies pay premium on-demand rates or scramble through spot markets with unreliable availability, fundamentally constraining their ability to iterate on models or scale inference workloads.

The pain is acute for both parties. Enterprises absorb the cost of idle silicon as a cost center with no clear path to monetization. Startups and researchers either pay through the nose on AWS, GCP, or Azure, or accept the operational burden of managing unreliable spot instances. This is a classic two-sided market inefficiency waiting for a coordinated intermediary.

---

## 2. Why This Problem Deserves a Company Now

Three concurrent forces have made this the right moment. First, the generative AI wave has created explosive, heterogeneous demand for GPU inference — not just from large labs but from tens of thousands of startups building on top of open-weight models. Second, the enterprise GPU procurement cycle from 2022-2024 created a large installed base of reserved capacity that routinely sits underutilized as training jobs complete, batches shift, or weekend demand drops. Third, Kubernetes-native orchestration tooling has matured to the point where idle capacity can be dynamically identified, provisioned, and returned without disrupting the primary workload owner.

These forces converge to create a window where an automated marketplace — one that can match idle supply to spot demand in near-real time — is both technically buildable and commercially viable. The alternative for enterprises (leaving GPUs idle) is increasingly indefensible in an environment where CFOs are scrutinizing AI infrastructure ROI.

---

## 3. What Customers Did Before

**Demand side (startups/researchers):** They paid standard on-demand rates from AWS, Azure, or GCP — typically $2-$8/hour per H100 with no guarantee of availability — or joined a waitlist for reserved capacity. Many used CoreWeave or Lambda Labs as somewhat cheaper alternatives, but still faced capacity constraints and rigid commitment structures. Some accessed spot instances that were unreliable and required significant engineering effort to handle preemption gracefully.

**Supply side (enterprises/cloud providers):** There was no structured mechanism to monetize idle capacity externally without exposing internal infrastructure. Enterprises absorbed idle time as cost; some cloud providers offered spot pricing themselves but did so unilaterally, without a marketplace dynamic that would let on-prem enterprise capacity participate.

---

## 4. Product Mechanics

Lilac operates a four-product GPU network:

1. **Dedicated GPU Infrastructure:** Direct reservation of H100 through B300 GPU VMs, bare-metal nodes, and multi-node clusters with Lilac handling capacity, access, and support. Reserved commitments include a "Lilac Flex" feature that automatically monetizes eligible idle windows within the commitment by matching them to approved spot workloads, crediting the commitment holder for the usage.

2. **Serverless Inference:** An OpenAI-compatible API over a live catalog of open-weight models (Kimi K2.6, MiniMax M3, Gemma 4, GLM 5.2) running on the idle GPU network. Pay-per-token, no minimums, no cold starts, zero data retention. Priced at rates that reflect the lower underlying cost of idle capacity (e.g., Kimi K2.6 at $0.70/M input tokens).

3. **Inference Subscriptions:** Monthly flat-fee credit pools for personal or recurring inference usage with a dynamic pricing mechanism — credits stretch further (up to 4x) when GPU supply on the network is highest. Three tiers: Basic, Pro, Max.

4. **Batch GPU Jobs:** Container image submission with per-second pricing for completion-oriented workloads. Private beta.

The underlying differentiation is Kubernetes integration enabling automated idle-window detection and workload matching without requiring the enterprise to manually list or manage their capacity.

---

## 5. Key Wedge and Differentiation

Lilac's wedge is the supply-side automation layer. Unlike traditional spot markets where enterprises must actively list and manage idle capacity, Lilac's Kubernetes-native Flex mechanism works passively: the enterprise enables it once, and Lilac handles the matching, workload scheduling, and billing reconciliation automatically. This passive monetization model dramatically lowers the friction barrier for enterprises to participate as GPU suppliers.

The secondary wedge is the commitment transferability feature — the ability to relist an eligible portion of a Lilac GPU commitment to another verified Lilac customer. This addresses one of the core objections to long-term GPU reservations (getting trapped) and makes Lilac commitments function more like liquid instruments, similar to Reserved Instance marketplaces in traditional cloud.

Together, these create a structurally different supply dynamic than a simple spot marketplace. Lilac is building a managed GPU exchange, not just a brokerage.

---

## 6. Customer Profile

**Ideal demand-side customer:** AI startup or research team (5-50 engineers) running inference on open-weight models, burning $5K-$100K/month on GPU compute, sensitive to cost, and willing to accept some variability in availability in exchange for meaningfully lower prices. Secondary profile: enterprise AI teams running batch inference or fine-tuning workloads that can tolerate best-effort scheduling.

**Ideal supply-side customer:** Mid-to-large enterprise with on-premises GPU clusters or significant reserved cloud GPU capacity, facing idle periods during off-hours, weekends, or between training runs. Early signal from the Saturn Cloud partnership (enabling Token Factory model serving on Lilac capacity) suggests model serving companies with contracted excess capacity are a natural early supply partner.

---

## 7. Business Model and Pricing

Lilac takes a margin on the spread between what it pays supply-side partners and what it charges demand-side customers. Given idle GPU economics, this spread can be significant — the GPU owner is already paying fixed costs (power, depreciation, leases) and any incremental revenue from idle time is near-pure margin, allowing Lilac to price demand-side customers at a meaningful discount to AWS on-demand while still retaining a healthy take rate.

Additional revenue streams:
- **Dedicated GPU infrastructure margins** from the reservation brokerage business
- **Subscription ARR** from the personal/team inference subscription tiers
- **Future:** Premium placement, SLA tiers, and enterprise invoicing arrangements

The business inherently has two-sided network effects: more supply lowers prices for demand-side customers, more demand creates better economics and more participation incentive for supply-side partners.

---

## 8. Competitive Landscape

| Competitor | Model | Lilac Differentiation |
|---|---|---|
| AWS Spot / GCP Preemptible | Hyperscaler spot pricing, single cloud | Multi-source, enterprise on-prem included |
| CoreWeave | Dedicated GPU cloud | Lilac adds idle monetization and spot dynamics |
| Lambda Labs | GPU cloud for AI | Lilac has broader supply and flex commitment features |
| Vast.ai | Consumer/prosumer GPU marketplace | Enterprise supply quality and Kubernetes integration |
| Together AI / Fireworks AI | Inference API | Lilac is infrastructure-agnostic and adds supply network |
| Crusoe Energy | Sustainable GPU cloud | Lilac does not require proprietary data center build-out |

Lilac's most direct competition is Vast.ai in the marketplace model, but Vast.ai skews toward individual GPU owners rather than enterprise on-prem clusters, creating a different supply quality and reliability profile. Lilac's Kubernetes-native passive monetization for enterprise is its most defensible moat.

---

## 9. Expansion Path

Near-term: Expand the supply-side network to include more enterprise on-prem clusters and cloud-reserved GPU partners. Grow the serverless inference catalog with more models as supply increases.

Medium-term: The Lilac commitment transfer market could become a secondary market for GPU contracts, analogous to the AWS Reserved Instance Marketplace. This would allow Lilac to take fees on contract transfers and create a proprietary liquidity layer for GPU capacity.

Long-term: As AI inference demand continues to grow and enterprises accumulate more GPU infrastructure, Lilac could expand into full GPU FinOps tooling — capacity planning, multi-cloud GPU arbitrage, and automated workload routing to minimize cost across the Lilac network and third-party clouds.

Geographic expansion into Europe and Asia-Pacific enterprise GPU clusters represents a natural next step once the North American model is proven.

---

## 10. What Is Missing from Public Data

- **Actual supply-side signed agreements:** How many enterprises have enabled Flex? What is the current idle GPU capacity on the network in aggregate H100-hours/day?
- **Demand-side revenue traction:** Monthly inference API revenue, number of paying customers, and whether any are on committed spend arrangements.
- **Take rate:** The margin Lilac captures between supply-side payment and demand-side billing is the core business metric and is not disclosed.
- **Churn and reliability metrics:** What percentage of idle windows are successfully matched? What is the SLA the demand side actually experiences vs. a traditional cloud provider?
- **Enterprise supply pipeline:** Are the enterprise supply-side deals inbound or does Lilac require direct sales effort? What is the sales cycle length?
- **Regulatory and security considerations:** Enterprises running sensitive workloads may face compliance objections to routing traffic through idle capacity on third-party infrastructure.

---

## 11. Founder Interview Questions

1. What is the current idle GPU capacity under contract or agreement on the Lilac network, in H100-equivalent hours per day, and what has been the utilization rate of that supply by demand-side customers?

2. Walk me through a specific enterprise supply-side deal: how did you identify the prospect, what was the legal and security review process, and how long did it take from first conversation to Flex being enabled?

3. The Lilac Flex model assumes enterprises are comfortable routing external workloads through their own infrastructure during idle periods — what objections have you encountered most frequently and how do you handle them?

4. What is the take rate you are capturing on idle GPU inference, and how does that differ between the supply-side deals you have today vs. what you aspire to achieve at scale?

5. How do you technically guarantee data isolation between the enterprise's own workloads and the spot demand workloads you are running on their idle capacity?

6. The commitment transfer/relisting feature is strategically interesting — have you had any actual transfers complete, and do you see this becoming a meaningful revenue line or is it primarily a sales tool to reduce commitment objection?

7. Ryan has an AWS background in cloud and networking — how does that translate into specific supply-side relationships or technical advantages that a typical startup founder would not have?

8. Vast.ai has been operating a GPU marketplace for years and has meaningful scale. Where specifically do enterprises or demand-side customers tell you Lilac is better, and where does Vast.ai still win?

9. What does the path to $10M ARR look like — is it more supply contracts, more inference volume, subscriptions, or something else — and what is the current revenue run rate?

10. If a large hyperscaler decided to actively partner with enterprise customers to monetize their on-premises idle GPU capacity through a managed program, how would Lilac compete, and what is the defensibility of your position over a 3-5 year horizon?
