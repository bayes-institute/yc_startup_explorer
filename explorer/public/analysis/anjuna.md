# Anjuna — VC Analyst Investment Memo

**YC Batch:** W18 | **Location:** San Francisco, CA | **Category:** Cloud Security, Confidential Computing
**Team:** 55 | **Founded:** 2018 | **Website:** anjuna.io
**Data Confidence:** Medium — website crawl returned high-level positioning but limited product mechanics detail; company description from YC is detailed

---

## Industry Reality and Underlying Pain

Enterprise data security has a fundamental architectural flaw that has persisted through every generation of cloud adoption: encryption protects data at rest and in transit, but data must be decrypted to be processed, which means it is exposed in memory during computation. The attack surface that this creates is not theoretical. Insiders with access to cloud infrastructure can extract data from running workloads. Malicious hypervisors or compromised host operating systems can read memory across virtual machine boundaries. Cloud providers themselves, while contractually bound not to access customer data, are technically capable of doing so. For organizations handling financial data, healthcare records, classified government information, or proprietary intellectual property, this is not an acceptable risk profile.

The traditional response to this exposure has been to refuse cloud migration entirely for sensitive workloads — keeping them in on-premises data centers where the physical infrastructure is under organizational control. This is an increasingly untenable position. The operational, cost, and agility advantages of cloud computing are now so significant that organizations which refuse cloud migration for sensitive workloads are creating a two-tier architecture that is expensive to maintain and increasingly difficult to staff. The personnel who understand on-premises infrastructure operations are aging out of the workforce. The tooling ecosystem has decisively shifted to cloud-native.

The second traditional response — software-based isolation approaches like containers and virtual machines — provides process isolation but does not address the fundamental problem of memory exposure to the underlying host. A compromised hypervisor or a privileged insider at a cloud provider can bypass software-based isolation.

## Why This Problem Deserves a Company Now

Hardware-based secure enclaves — also called Trusted Execution Environments (TEEs) — have emerged as the technically correct answer to the memory exposure problem. Intel SGX, AMD SEV, and ARM TrustZone provide hardware-level memory encryption that prevents even the host operating system or hypervisor from reading the contents of an enclave. AWS Nitro Enclaves, Azure Confidential Computing, and Google Cloud Confidential VMs have made enclave hardware available at scale in the major public clouds. The technology exists and is production-available.

The problem, until Anjuna, was that using enclave technology required significant application rearchitecting. Intel SGX in particular originally required developers to rewrite application code to explicitly designate which portions ran inside the enclave and which ran outside, using a complex programming model that was incompatible with most existing enterprise software. The security technology was sound but the deployment cost was prohibitive for the enterprise IT use case, where "lift and shift" of existing applications is the operational reality.

Anjuna's timing insight is that the hardware has matured to the point where a software layer can make enclave protection transparent to applications — no recoding required. The confluence of mature hardware, cloud availability, and enterprise cloud adoption pressure creates the right market conditions for an enclave-as-a-service company that can make confidential computing accessible to IT teams without requiring security engineering expertise.

## What Customers Did Before

Organizations handling sensitive data either refused cloud migration for those workloads (maintaining on-premises infrastructure with attendant cost and operational burden), or accepted the residual risk of cloud deployment with software-only isolation, typically combined with contractual and audit-based controls. A third workaround was to engage cloud providers for dedicated or private cloud environments — AWS Outposts, Azure Stack, Google Distributed Cloud — which partially addressed the physical control concern but at significant cost premium and with limited geographic flexibility.

For some use cases, particularly data analytics and machine learning on sensitive datasets, organizations built elaborate anonymization and synthetic data pipelines to allow cloud processing of data that was sufficiently de-identified to reduce risk. This approach worked for some analytics use cases but was technically complex and did not address the full spectrum of application workloads.

## Product Mechanics

Anjuna's core product is a software layer that allows IT teams to deploy existing applications into secure enclaves without modifying the application code. The described workflow is a "lift and shift" model: an existing containerized or virtual machine-based application is moved into an Anjuna-managed enclave environment on supported hardware (Intel, AMD, and ARM chip variants, major cloud providers, and on-premises systems). The Anjuna software handles the enclave provisioning, key management, and attestation processes that would otherwise require the application itself to be rewritten.

The more recent positioning on the website — "Cloud Data Security for Agentic AI" with runtime supervision and unauthorized data exposure blocking — suggests the company has extended its core enclave capability toward the AI workload use case. This is a smart evolution: agentic AI systems that process sensitive enterprise data (customer records, financial information, healthcare data) face exactly the same memory exposure problem as traditional workloads, but with higher stakes because AI agents can exfiltrate data at scale and with less obvious behavioral signatures than traditional data access patterns.

The "Runtime Supervision" white paper referenced on the crawled website positions Anjuna as an active policy enforcement layer for AI agents, not just a passive memory isolation tool. This is a meaningful product evolution beyond the original enclave lift-and-shift story.

## Key Wedge and Differentiation

The key differentiator is the no-recode deployment model. Every other approach to confidential computing requires either accepting software-only isolation (insufficient security), rewriting applications for enclave APIs (prohibitive cost), or maintaining on-premises infrastructure (operational burden). Anjuna's software layer eliminates the application rewrite requirement while delivering hardware-grade protection. This is the technical moat — maintaining compatibility across Intel SGX, AMD SEV, and ARM TrustZone variants while exposing a consistent management interface requires significant engineering investment that is difficult to replicate quickly.

The enterprise-readiness of the platform — spanning memory, storage, networks, and clouds — addresses a gap in the point solutions that preceded Anjuna. Earlier enclave solutions focused on memory protection only, which was insufficient for enterprise applications that also needed protection for data at rest and in network transit within the enclave boundary.

## Customer Profile

The buyer is the enterprise security architect or CISO at organizations with stringent data protection requirements — financial services, healthcare, government, defense contractors, and regulated industries more broadly. The Israel Ministry of Defense case study mentioned in the news (ZDNet, March 2022) is a signal customer profile: a highly security-conscious organization that needed to move workloads to public cloud but faced regulatory and operational barriers to accepting standard cloud security models.

The evaluating team includes both IT operations (who must deploy and manage the platform) and security engineering (who must validate the security properties). The buying process is long and involves significant technical validation, which is appropriate given the sensitivity of the use case. The team size of 55 at the time of the YC profile suggests meaningful enterprise revenue to support that headcount.

## Business Model and Pricing

Anjuna's revenue model is (inferred) enterprise software licensing or subscription, likely structured around workload capacity or number of protected applications. Given the enterprise security buyer profile and the complexity of deployment, the sales motion is almost certainly direct, with long sales cycles and significant contract values. No pricing data is available from the crawled website. The company has not disclosed funding rounds publicly in recent press, suggesting it may be operating with existing capital rather than actively raising.

## Competitive Landscape

The confidential computing market includes several competitors operating at different layers. Intel itself offers SGX as a hardware capability but does not productize the application deployment layer. Fortanix is the most direct competitor — also based in Silicon Valley, also targeting enterprise confidential computing with a software layer on top of Intel SGX, and also claiming a no-recode deployment model. Edgeless Systems focuses on confidential cloud-native applications with an open-source component (Marblerun). Microsoft Azure provides Confidential Computing as a managed cloud service, which is partially competitive for organizations fully committed to Azure. Evervault offers encrypted computation at the API level for specific use cases.

The competitive question for Anjuna is whether cloud providers themselves will build sufficient management tooling around their confidential computing offerings to eliminate the need for a third-party software layer — which would be a classic infrastructure-gets-commoditized scenario. Anjuna's multi-cloud positioning is a hedge against this risk.

## Expansion Path

The evolution toward AI agent security is the most important expansion path available. As enterprises deploy agentic AI systems that process sensitive data, the question of what the agent can access, what it can exfiltrate, and whether its computation environment can be trusted will become critical compliance and security questions. Anjuna's runtime supervision positioning puts it in the path of this wave. The company can expand from protecting existing applications to certifying and enforcing the security properties of AI agent deployments — a market that did not exist when Anjuna was founded but is now growing rapidly.

Geographically, the government and defense market — evidenced by the Israel MoD case study — represents a distinct expansion opportunity, particularly given increasing sovereign cloud requirements in Europe and security-conscious government markets globally.

## What Is Missing from Public Data

The crawled website returned high-level product positioning but limited technical detail on product mechanics and deployment workflow. Revenue, ARR, and customer count are not publicly disclosed. The specific terms and pricing of the platform are not available. It is unclear how the transition from the original SGX-focused product to the broader agentic AI security positioning has affected the customer mix or whether the original enterprise enclave use case continues to grow. No recent funding news was found, making it difficult to assess financial runway.

## Founder Interview Questions

1. Your website now leads with agentic AI security and runtime supervision — what percentage of your current pipeline is AI-related versus traditional enterprise workload protection?
2. Fortanix is the most direct competitor in enterprise confidential computing — in deals where you compete head-to-head, what is your win rate and what is the primary decision factor?
3. The major cloud providers are building more managed confidential computing offerings — at what point does Azure Confidential Computing or AWS Nitro become a sufficient substitute for Anjuna, and how are you building against that risk?
4. The Israel MoD case study is a compelling anchor customer — what does your government and defense vertical look like today in terms of revenue concentration?
5. Your no-recode deployment claim is the core value proposition — what is the actual deployment process for a new customer and how long does it take from contract to protected production workload?
6. With 55 team members, you are at a scale that implies significant revenue — can you share a revenue range or growth rate that would help us understand whether the business is on a healthy trajectory?
7. How does your pricing model work — per workload, per compute capacity, per enclave instance?
8. The SGX/SEV/TrustZone compatibility claim requires ongoing engineering work as Intel, AMD, and ARM update their implementations — how large is the team maintaining that compatibility layer?
9. What does your go-to-market motion look like — direct enterprise sales, cloud marketplace, or channel partners?
10. The runtime supervision white paper for agentic AI suggests a new product direction — is this a repositioning of existing technology or a genuinely new product that required new engineering?
