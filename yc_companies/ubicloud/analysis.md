# Ubicloud -- Investment Memo

**Batch:** YC W24 | **Stage:** Early | **Location:** San Francisco, CA | **Team:** 15

---

## 1. Industry Reality and Underlying Pain

The public cloud market is dominated by three hyperscalers -- AWS, Azure, and GCP -- who collectively control roughly 65% of global cloud infrastructure spending. This creates a structural pricing problem: customers rent compute at margins that routinely exceed 60-70% gross profit for the providers. A standard AWS EC2 instance is marked up 3-5x over bare metal costs on providers like Hetzner or Leaseweb. Egress fees alone consume 5-15% of a company's cloud bill with no engineering value delivered in return.

Beyond cost, the hyperscalers have engineered deep lock-in through proprietary APIs, managed services, and identity layers. Switching costs are enormous -- not because the underlying technology is irreplaceable, but because the proprietary glue holding it together is. There has never been a credible open-source alternative to the cloud control plane itself.

GitHub Actions is a particularly visible pain point. For teams running thousands of CI/CD minutes monthly, GitHub's hosted runner pricing becomes a six-figure annual line item with no differentiation beyond the markup.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces make this the right moment. First, bare metal providers (Hetzner, Leaseweb, OVH) have matured significantly in reliability and API accessibility. Second, the open-source ecosystem -- Postgres, KVM, Linux networking, Kubernetes -- now allows a small team to assemble enterprise-grade cloud primitives without inventing foundational technology. Third, AI workloads have dramatically increased cloud bills across the industry. A 3-10x cost reduction is no longer a nice-to-have; it is an existential budget line for growth-stage startups.

The open-source angle provides a community flywheel, a trust mechanism for security-conscious enterprises, and a distribution channel through developers already skeptical of hyperscaler lock-in.

---

## 3. What Customers Did Before

Customers had three flawed options: pay hyperscaler prices and accept lock-in; attempt DIY bare metal requiring dedicated infrastructure engineering headcount most companies lack; or use managed bare metal providers like Equinix Metal that offer raw hardware but none of the cloud abstractions modern applications require.

For GitHub Actions specifically, customers either absorbed GitHub's hosting costs, paid for third-party runners through Buildjet or Namespace, or built homegrown self-hosted runner infrastructure -- each option carrying either cost or maintenance overhead.

---

## 4. Product Mechanics

Ubicloud's core product is an open-source cloud control plane that provisions IaaS services on top of bare metal providers. The architecture mirrors what AWS built internally but exposes it as open source. Key components:

- **Elastic Compute:** KVM-based virtual machines with encryption at rest and in transit, provisioned through a developer-friendly API and CLI.
- **Virtual Networking:** Full L2/L3 networking stack including public/private subnets, IPv4/IPv6, firewall rules, and a network load balancer.
- **Block Storage:** NVMe-backed block devices with encryption at rest.
- **Managed PostgreSQL:** Latest Postgres versions with automatic backups, PITR, and high availability -- at 3-5x lower cost than RDS or Cloud SQL. Built by the team that invented the Citus distributed Postgres extension.
- **GitHub Actions Runners:** A single-line workflow change redirects CI jobs to Ubicloud-managed runners at 0.0010 USD/min (standard) or 0.0016 USD/min (premium), versus GitHub's 0.008 USD/min. Runners use AMD EPYC Genoa or Ryzen 9 CPUs at 7x lower cost with fully ephemeral per-job VMs.
- **IAM/ABAC:** Attribute-based access control for multi-team environments.

Delivery is dual-mode: self-hosted (open source, free) for teams with infrastructure engineering capacity, or a managed service for teams that want the economics without the operational burden.

---

## 5. Key Wedge and Differentiation

The GitHub Actions runner product is Ubicloud's sharpest wedge. It requires a one-line change to adopt, delivers immediate quantifiable ROI (7x cost reduction), and reaches engineering teams directly. Once a team is running CI on Ubicloud, the door opens to compute and managed Postgres.

The open-source nature is a genuine moat amplifier. Ubicloud's code is auditable on GitHub, which matters enormously for security-conscious enterprises and for developers who distrust vendor lock-in. The repo also functions as a continuous marketing channel.

Founder-market fit is exceptional. The team built distributed Postgres at Citus Data, ran the PostgreSQL product team at Azure after the Microsoft acquisition, and has experience building cloud control planes at Heroku and Crunchy Bridge. This is not a team learning cloud infrastructure from scratch.

---

## 6. Customer Profile

Ubicloud's current sweet spot is engineering-led companies with meaningful cloud bills comfortable adopting open-source infrastructure tooling:

- **Growth-stage startups** (Series A-C) where cloud costs represent 20-40% of COGS and where an engineer can champion the migration without a multi-quarter procurement cycle.
- **Developer tooling and SaaS companies** with heavy CI/CD usage -- the GitHub Actions entry point is tailor-made for this segment.
- **European-headquartered companies** with natural affinity for Hetzner and GDPR data residency requirements.
- **AI inference workload operators** who are acutely sensitive to GPU and compute costs.

Enterprise customers with existing AWS contracts and heavy use of proprietary services (Lambda, SQS, DynamoDB) are a longer-cycle sale.

---

## 7. Business Model and Pricing

Ubicloud operates a usage-based model on its managed service:

- **Compute:** Starting at 0.01 USD/hr for VMs -- approximately one-third of comparable AWS pricing.
- **GitHub Actions Standard Runners:** 0.0010 USD/min (vs. GitHub's 0.008 USD/min -- 87% lower).
- **GitHub Actions Premium Runners:** 0.0016 USD/min (vs. GitHub's 0.008 USD/min -- 80% lower).
- **Managed PostgreSQL:** 3-5x less than comparable RDS or Cloud SQL pricing, with NVMe-backed storage.
- **Egress:** 96% lower than AWS egress fees, or free within provider networks.

The open-source self-hosted version is free, creating a traditional open-core dynamic. Unit economics are viable because Ubicloud layers its control plane margin on top of bare metal providers offering infrastructure at commodity rates.

---

## 8. Competitive Landscape

- **AWS/Azure/GCP:** The primary incumbents. Their moat is ecosystem depth, enterprise contracts, and switching costs. Ubicloud competes on price and openness -- a viable wedge that requires patience.
- **Buildjet / Namespace / Actuated:** Narrower competitors focused exclusively on CI runner economics. Ubicloud subsumes this use case within a broader platform.
- **Render / Railway / Fly.io:** Developer-friendly cloud platforms with similar cost positioning but built on top of AWS/GCP rather than bare metal, limiting their cost advantage.
- **Crunchy Bridge:** A direct competitor on managed Postgres. Daniel Farina was a founder there before Ubicloud -- a relationship worth probing for non-compete concerns.
- **OpenStack:** The prior generation attempt at open-source cloud. Failed due to complexity and poor UX. Ubicloud is architecturally simpler and product-first.

---

## 9. Expansion Path

The natural expansion sequence: GitHub Actions runners (lowest friction) then Compute VMs then Managed PostgreSQL (high ARPU, sticky) then Kubernetes then AI inference (GPU-backed bare metal for LLM workloads).

Geographically, European expansion is a natural priority given Hetzner's footprint and GDPR tailwinds. APAC with Leaseweb or similar is a medium-term opportunity.

Long term, Ubicloud could become infrastructure for regional cloud providers -- offering white-label cloud capabilities to telcos, ISPs, and sovereign cloud initiatives that want AWS-equivalent services with data residency control.

---

## 10. What Is Missing from Public Data

- **Revenue and ARR:** No public revenue figures. Unknown whether current customers are primarily free-tier startups or paying managed service customers.
- **Bare metal provider dependency risk:** The degree of exposure to pricing changes or reliability issues at Hetzner and Leaseweb is unclear.
- **Enterprise pipeline:** No visibility into whether large enterprise prospects are in the funnel or whether growth is entirely self-serve.
- **Managed service margins:** The actual gross margins on the managed service are unknown.
- **Open-source community health:** GitHub star counts and contributor activity are not disclosed. Community momentum is a leading indicator for open-core companies.
- **AI inference traction:** The AI inference service is listed in the product catalog but no customer examples or pricing detail are available.

---

## 11. Founder Interview Questions

1. What is your current monthly recurring revenue on the managed service, and what is the revenue split across GitHub Actions runners, compute, and managed Postgres?

2. GitHub Actions runners appear to be the sharpest acquisition wedge -- what percentage of managed service customers started through that entry point, and what is the conversion rate to adopting a second product?

3. Your open-source repo is a major distribution channel -- what does contributor and star growth look like, and have any enterprise contracts originated from self-hosting evaluations?

4. You are currently on Hetzner and Leaseweb. What is your strategy for multi-provider redundancy, and how exposed are you if either provider changes pricing terms or has a major outage?

5. The previous generation open-source cloud (OpenStack) failed. What specific lessons from that failure are baked into your architecture and GTM approach, and where do you think they went wrong?

6. Daniel Farina co-founded Crunchy Bridge, which competes with your managed Postgres offering. How do you think about that prior relationship, and does it affect how you position Postgres to potential customers?

7. What does your enterprise sales motion look like today -- is this primarily self-serve PLG or do you have outbound sales, and which enterprise deals are closest to closing?

8. Many customers have committed spend contracts with AWS that make switching expensive. How do you handle that objection in your sales conversations?

9. For AI inference workloads, which bare metal GPU providers are you partnering with, and what is your differentiated value proposition against providers like CoreWeave or Lambda Labs?

10. What is your 18-month hiring plan, and how are you attracting infrastructure engineers who could otherwise work at AWS, Azure, or well-funded infra startups?
