# Archil — VC Analyst Investment Memo

**YC Batch:** F24 (Fall 2024) | **Location:** San Francisco, CA | **Category:** Developer Tools, Machine Learning, Infrastructure, AI
**Team:** 6+ people (Hunter Leath — CEO/Founder, multiple additional engineers visible from about page) | **Founded:** 2024 | **Website:** https://archil.com
**Data Confidence:** High — detailed product documentation, use case pages, investor list, and two news articles available; no revenue or customer metrics disclosed publicly

---

## Industry Reality and Underlying Pain

AI and ML workloads have a structural storage problem. Training runs, fine-tuning jobs, genomics pipelines, and data analytics workloads all share a common pattern: they maintain petabytes of data in object storage (Amazon S3, Google Cloud Storage, Azure Blob Storage) because object storage is cheap, durable, and infinitely scalable, but they need to read that data at high throughput from GPU instances and compute clusters that are built around local disk or network-attached block storage. The impedance mismatch between "where data lives" and "where data needs to be for computation" forces every team running data-intensive workloads into a painful, manual bridging process.

The standard approach is local SSD caching: engineers provision EBS volumes or local NVMe drives on each compute instance, write sync scripts to stage the relevant dataset from S3 onto that instance's local disk before computation begins, and manage a fleet of volumes across the cluster. This approach has compounding problems. First, you pay for peak capacity on every instance independently — if you have 100 GPU instances and each one needs a 10TB local disk, you are paying for 1 petabyte of provisioned storage even when many instances are idle. Second, cold start latency is brutal: a new instance must download its portion of the training dataset before it can begin computing, creating minutes to hours of wasted GPU time every time capacity scales out. Third, containerization and portability are compromised because containers cannot carry locally-attached disks, forcing workloads to be pinned to specific availability zones and specific instance configurations. Fourth, data versioning and sharing are ad hoc — if two researchers want to work from the same dataset version, each team independently stages its own copy, creating storage cost duplication and version drift.

For AI training teams specifically, these problems manifest as elevated training costs (wasted GPU time waiting for data hydration, over-provisioned storage across the fleet), slower iteration cycles (the overhead of managing data pipelines slows experiment turnover), and operational complexity that consumes ML engineer time that should be spent on model development.

## Why This Problem Deserves a Company Now

The convergence of several trends makes 2024 the right moment for Archil. The AI training and fine-tuning market has scaled to the point where data staging costs are materially visible in team budgets — at $3–10 per GPU-hour, even modest improvements in GPU utilization translate to significant savings. The object storage market has become highly standardized around the S3 API, meaning a file system layer built above S3 can serve any cloud and any workload without vendor lock-in. POSIX-compatible distributed file systems have a long academic history (Lustre, GPFS, Ceph), but building one that is cloud-native, infinitely scalable, and optimized specifically for the read-heavy, high-throughput patterns of ML workloads rather than the read-write-modify patterns of general-purpose filesystems is a genuinely novel engineering challenge.

Hunter Leath brings nine years of cloud storage product experience at AWS and Netflix to exactly this problem — he has seen both the S3 product from the inside (AWS) and the scale of ML training data pipelines at Netflix. This is the credentialing that makes the technical ambition credible. The investor list (Standard Capital, Felicis, General Catalyst, Peak XV, Y Combinator, plus angels from Anthropic, Sequoia, Render, Modal, and Clay) reflects conviction from top-tier infrastructure investors who have diligenced the technical approach.

## What Customers Did Before

ML teams staging data for training did what Archil's use case page describes precisely: provision EBS or local NVMe on every instance, maintain sync code that hydrates the right data onto the right disk before each job, track thousands of volumes across the fleet, size instances around the disks they carry, and pin workloads to a single availability zone to maintain locality to their volumes. When a new instance came online, it sat idle hydrating its own local copy — the "cold start tax" that ML teams implicitly accepted as unavoidable.

Researchers working with datasets and model version histories used a combination of S3 directly (slow, no POSIX semantics), DVC (a data version control tool that adds Git-like versioning on top of S3 but still requires explicit staging), and shared EFS mounts (NFS-based, with latency and throughput characteristics that are inadequate for high-bandwidth training reads). None of these approaches delivered both the infinite capacity of object storage and the local-disk-like performance and POSIX compatibility that ML code actually expects.

## Product Mechanics

Archil presents itself to the user as a standard POSIX filesystem mount — a directory on the compute instance that behaves like a local disk but draws its data from S3 buckets. The core technical mechanism is a shared SSD cache layer that sits between the compute instances and S3: rather than each instance maintaining its own local copy of the dataset, a shared cache pool serves the entire fleet. When an instance reads a file, Archil checks the shared cache first; if the data is there (cache hit), it is served at local-SSD speed; if not (cache miss), it is fetched from S3 and written into the cache for subsequent requests. Because the cache is shared across all instances in a region, data staged for one job remains in the cache for the next job that needs the same files — eliminating cold start latency for warm workloads.

The POSIX compatibility means existing ML code, training frameworks (PyTorch, JAX, TensorFlow), and data pipelines work with Archil without modification — any code that reads from a local file path works identically when that path is an Archil mount. The system supports unlimited capacity (the backing store is S3, which is effectively infinite), and pricing is per-read rather than per-provisioned-capacity, aligning cost with actual usage rather than peak provisioning needs. Archil also enables shareable, local storage of dataset and model versions with no capacity limit, addressing the data versioning and collaboration use case for research teams.

The more recent product positioning — "real data for every agent" and "composing agentic context" — suggests the company is expanding from the pure training data use case toward serving AI agents at inference and evaluation time, providing governed, per-customer, per-agent data access without data copies or cold starts.

## Key Wedge and Differentiation

Archil's primary technical differentiation is the shared SSD cache architecture over existing S3 buckets — customers do not need to migrate data or change their storage strategy, they simply point Archil at their existing buckets. This dramatically lowers the adoption barrier: there is no data migration project, no new storage architecture to design, and no behavioral change required from engineers who already read from S3-compatible paths. The 30x speed improvement claim (versus direct S3 reads at high concurrency) reflects the combination of caching, request coalescing, and POSIX read-ahead optimization that the Archil layer provides. The POSIX compatibility is the other key differentiator versus object storage solutions that require code changes to adopt.

The investor base is particularly telling: angels from Anthropic, Modal, Render, Clay, Benchling, and Stripe reflect domain-expert validation from people who understand ML infrastructure deeply and have seen the data staging pain firsthand.

## Customer Profile

Archil's primary users are ML engineers, data scientists, and AI researchers at companies running large-scale training, fine-tuning, or inference workloads. The economic buyer is an ML infrastructure lead or Head of Engineering who controls the cloud bill and cares about GPU utilization efficiency. The use case page explicitly names model training, genomics, and data analytics as target workloads, suggesting a broad data-intensive computing audience beyond just AI training. The research team use case (shareable dataset and model version storage) targets academic labs and industry research teams where multiple researchers work from common datasets and need version management. Given the investor composition (Anthropic angel, Modal angel), the company likely has early customer traction with AI-native startups and research-oriented organizations.

## Business Model and Pricing

Archil's pricing model is described as "pay for what you read, not what you provision" — a consumption-based model where charges are tied to data read volume rather than provisioned cache capacity. Specific pricing rates are not disclosed publicly (the Archil website links to a pricing page but the rate specifics were not captured in the scraped data). This model aligns well with ML training economics: teams with large datasets but intermittent training jobs pay only during active computation, while teams running continuous inference workloads pay proportionally to their throughput. The per-read model also creates a natural usage expansion dynamic as teams run more experiments and process larger datasets.

## Competitive Landscape

Archil competes against several categories of existing solutions. Direct S3 access is the default baseline — teams that accept the latency and throughput limitations and do not stage data locally. AWS EFS (Elastic File System) and Azure Files provide managed POSIX filesystems but with NFS-level latency and throughput that is inadequate for training workloads at scale. Lustre-based solutions (AWS FSx for Lustre, WEKA.io, Vast Data) offer high-performance filesystems designed for HPC and ML, but they require provisioning dedicated storage clusters, involve significant infrastructure complexity, and do not sit in front of existing S3 buckets — they are parallel storage systems that require data migration. DVC and LakeFS provide data version control over object storage but do not address the performance gap or the POSIX compatibility requirement. Archil's closest architectural relative is probably JuiceFS (open source) or Alluxio (enterprise), but neither is specifically optimized for the ML training use case or priced per-read.

## Expansion Path

Archil has already signaled an expansion from the training data use case toward agentic AI inference — "real data for every agent" and the multi-agent context composition framing on the website suggest the product is moving toward serving inference-time data access for agent pipelines. This is a large additional market: as AI agents increasingly need access to large, customer-specific knowledge bases, the same performance and cost problems that plague training data access arise again at inference time. The security and governance layer (per-agent, per-customer permissions with no data copies) represents a different value driver than the cost/performance story for training — it is a data governance and compliance story that resonates with enterprise customers who cannot use shared data stores for multi-tenant AI applications.

## What Is Missing from Public Data

- Current ARR, customer count, and data volume processed
- Specific pricing rates ($/GB read or similar)
- Detailed technical architecture — how the shared SSD cache is deployed (managed service? customer VPC? dedicated hardware?)
- Cache eviction policies and behavior under high concurrency from many simultaneous training jobs
- SLA commitments for cache performance and availability
- Whether genomics and data analytics verticals are active versus aspirational customer segments

## Founder Interview Questions

1. The core technical claim is 30x faster than S3 — under what conditions is that benchmark measured, and what does the performance look like for common ML training access patterns (large sequential reads versus random small file access)?
2. The shared SSD cache architecture means multiple customers' workloads share the same cache infrastructure — how do you handle cache thrashing when one customer's large dataset evicts another customer's hot data?
3. The recent repositioning toward "real data for every agent" suggests you are expanding from training to inference — how much of your current revenue is training workloads versus inference/agent use cases, and where is growth faster?
4. Your investor base includes angels from Anthropic, Modal, and other AI-native companies — are any of them paying customers, and what does adoption look like within those organizations?
5. AWS, Azure, and Google Cloud all have strong incentives to keep ML workloads running on their native storage products (FSx for Lustre, Azure Files, GCS) — have you encountered cloud provider friction in selling to teams heavily committed to a single cloud, and how do you respond to it?
6. The per-read pricing model means revenue scales with customer usage — what does the revenue trajectory look like as customers go from occasional training to continuous fine-tuning and production inference?
7. Hunter's nine years at AWS and Netflix is a strong credential — are former colleagues from those organizations among your early customers or design partners?
8. The POSIX compatibility promise is critical for the "no code changes required" adoption story — are there edge cases where ML frameworks behave differently on Archil than on a true local filesystem, and how are you handling those?
9. Data governance and security become critical when enterprises put customer data in an ML pipeline — what is your multi-tenancy isolation model, and what compliance certifications (SOC 2, HIPAA) have you achieved or are planning?
10. The competitor most threatening to Archil's training data use case is probably AWS FSx for Lustre, which AWS actively bundles into SageMaker workflows — how do you win against native AWS storage when the customer is already deep in the SageMaker ecosystem?
