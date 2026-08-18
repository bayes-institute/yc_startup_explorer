# Cerebrium — VC Analyst Investment Memo

**YC Batch:** W22 | **Location:** New York City, NY | **Category:** AI Infrastructure / Serverless GPU Cloud
**Team:** 4 | **Founded:** 2021 | **Website:** cerebrium.ai
**Data Confidence:** Medium-High — The company has publicly disclosed funding ($8.5M led by Gradient, July 2025), named enterprise customers (Tavus, CivitAI, Twilio, Distil Labs, bitHuman, Creatium, Lelapa AI), a detailed public pricing page with per-second GPU rates, and a SOC 2 Type II certification. The team size of 4 is unusually small for this funding level and customer base, which may indicate lean operations or potential underreporting.

---

## Industry Reality and Underlying Pain

Running AI workloads in production is a fundamentally different infrastructure problem from running traditional web applications. The compute requirements are sporadic and bursty (traffic spikes by 100x within minutes), the hardware is exotic and scarce (GPUs vs. CPUs), the software stacks are fragile (CUDA, driver versions, model framework compatibility), and the economics are punishing — idle reserved GPUs are expensive even when serving zero requests.

Traditional cloud providers (AWS, GCP, Azure) were built for stateless web services and persistent databases. Their GPU offerings (SageMaker, Vertex AI, Azure ML) bolt ML capabilities onto this foundation — resulting in complex pricing, long provisioning times (minutes to hours for GPU instances), high minimum commitments (reserved instances, dedicated clusters), and infrastructure management overhead that requires dedicated MLOps headcount.

The result: AI teams spend 30-50% of their engineering capacity managing infrastructure rather than building product. Startups pay for GPU capacity whether they use it or not. The effective GPU utilization rate across cloud tenants is estimated below 30% because workloads are too bursty for reserved capacity models to be efficient.

## Why This Problem Deserves a Company Now

The infrastructure gap in serverless GPU has never been wider or more expensive:

1. **Voice AI and real-time AI workloads have exploded.** The emergence of production voice agents (built on LiveKit, Pipecat, Twilio) requires sub-500ms end-to-end latency across a STT to LLM to TTS pipeline. This is a hard real-time constraint that traditional cloud infrastructure fails — cold starts of 5-10 minutes on SageMaker are incompatible with a phone call that must answer in half a second.

2. **AI startup density has created a massive long-tail market.** There are now tens of thousands of teams building AI-powered applications. Most are pre-scale, need GPU compute, but cannot justify the engineering headcount or minimum spend required by enterprise cloud ML services.

3. **GPU scarcity has made right-sizing critical.** With GPU hardware in short supply, teams that over-provision waste scarce resources. Pay-per-second pricing with true elasticity is the economically correct model, and it was not technically feasible until advances in containerization, memory snapshotting, and orchestration made sub-5-second cold starts achievable.

## What Customers Did Before

AI teams working before Cerebrium had three options:

- **AWS SageMaker / GCP Vertex AI:** Enterprise ML platforms with deep integration into the broader cloud stack. Complex pricing, long setup times, minimum reservations, significant MLOps overhead. Effective for large teams with dedicated infrastructure engineers. Overkill for startups.

- **Raw GPU instances (EC2 p3/p4, GCP A2/A3):** More flexible than managed ML services, but require teams to build their own orchestration, autoscaling, and deployment pipelines from scratch. Kubernetes expertise required. Cold starts are slow.

- **Hugging Face Inference Endpoints / Replicate:** Simpler deployment experience, but limited GPU selection, less control over inference stack, and not designed for production-grade SLAs or real-time applications.

- **On-premises GPU clusters:** Capital-intensive, slow to provision new hardware, and impossible to scale elastically.

## Product Mechanics

Cerebrium is a serverless GPU platform with five core technical capabilities:

**Broad GPU Catalog:** 12+ GPU types from T4 (lowest cost, $0.000164/s) through L4, A10, A100 (40GB and 80GB), L40s, RTX PRO 6000, H100, H200, up to B200 ($0.00167/s) — covering the full spectrum from cost-sensitive inference to demanding training runs.

**Fast Cold Starts (2-4 seconds with snapshots):** GPU memory snapshotting allows containers to resume from a checkpoint rather than initializing from scratch. This is the key technical differentiator for real-time workloads — a 2-4 second cold start is compatible with burst traffic on an API; a 10-minute cold start is not.

**Bring-Your-Own-Code Deployment:** Customers point to an entry point or Dockerfile. No custom SDKs, decorators, or framework rewrites required. This dramatically lowers migration cost and avoids framework lock-in.

**Co-Located Compute for Voice:** STT, LLM, and TTS containers can be co-located on the same GPU/CPU infrastructure, eliminating cross-network latency. This is architecturally critical for voice applications where each network hop adds 20-100ms.

**End-to-End Observability:** OpenTelemetry-native logging, metrics, and scaling event visibility. Plugs into existing monitoring stacks (Datadog, Grafana).

## Key Wedge and Differentiation

Cerebrium structural wedge is the combination of fast cold starts plus pay-per-second pricing plus code-agnostic deployment. Individually, none of these is unique. Together, they eliminate the three biggest reasons AI teams stay on traditional cloud:

- "Our cold starts are too slow for real-time" — GPU snapshotting solves this
- "We cannot predict traffic so we over-provision" — pay-per-second eliminates idle cost
- "Migration would require rewriting our inference code" — Dockerfile-based deployment removes this barrier

The voice AI use case is a particularly strong beachhead: it is high-frequency (every voice call is a real-time inference event), latency-critical (sub-500ms is a hard constraint), and cost-sensitive. The Distil Labs case study illustrates the economics: 50% inference cost reduction, 83% to 92% accuracy improvement, and the ability to handle 150 requests/second/model under burst without pre-provisioning.

## Customer Profile

**Primary buyer:** CTO or Head of Infrastructure at an AI-native startup building production AI applications (voice agents, LLM APIs, image/video generation, embeddings services).

**Secondary buyer:** ML engineering teams at mid-size companies (100-1,000 employees) that have outgrown simple cloud ML services but cannot justify building and maintaining their own GPU orchestration stack.

**Named customers:** Tavus (AI video), CivitAI (image generation), Twilio (voice communications), Distil Labs (SLM training and inference), bitHuman (digital humans), Creatium (AI tutoring), Lelapa AI (African language AI).

**Deal pattern:** Typically starts with a developer on the Hobby tier (free), demonstrates value on a specific workload, then converts to Standard ($100/month platform fee plus consumption) or Enterprise (custom).

## Business Model and Pricing

Cerebrium uses a consumption-based model layered over a platform tier:

**Platform tiers:**
- Hobby: Free (3 deployed apps, 5 GPU concurrency, 7-day logs, community support)
- Standard: $100/month (unlimited apps, 30 GPU concurrency, 30-day logs, private Slack)
- Enterprise: Custom pricing (unlimited everything, HIPAA/GDPR/ISO 27001, ML Engineering Service)

**Compute pricing (pay-per-second):**
- T4: $0.000164/s (~$0.59/hour equivalent)
- A100 (80GB): $0.000583/s (~$2.10/hour equivalent)
- H100: $0.000944/s (~$3.40/hour equivalent)
- B200: $0.00167/s (~$6.01/hour equivalent)

These rates are competitive with or below spot instance pricing on major cloud providers, with the added value of true elasticity and no minimum commitment.

**Revenue structure:** The platform tier provides a predictable base; the per-second consumption pricing scales with customer growth and creates natural revenue expansion without additional sales effort.

## Competitive Landscape

| Competitor | Strength | Gap vs. Cerebrium |
|---|---|---|
| AWS SageMaker | Deep AWS integration, enterprise relationships | Complex pricing, slow cold starts, heavy MLOps overhead |
| Modal | Fast cold starts, Pythonic SDK, developer-friendly | Python-decorator-based deployment creates some lock-in; less voice-specific optimization |
| Replicate | Simple API, good for experimentation | Limited GPU selection, not designed for production real-time workloads |
| RunPod | Very cheap GPU rental | Less automation, more DIY infrastructure, no managed autoscaling |
| Hugging Face Inference | Strong for transformers, large model hub | Limited to HF-compatible models; not production-grade for custom workloads |

Modal is the most direct competitor. The key differentiator is Cerebrium voice-specific co-location architecture and broader GPU catalog (including AMD MI300X and TPU v5e).

## Expansion Path

**Near-term (0-18 months):**
- Deepen voice AI partnership ecosystem (Deepgram, AssemblyAI, Rime, Resemble AI partnerships already in place)
- Push cold starts below 1 second through GPU memory snapshotting improvements
- Expand AMD MI300X and TPU availability for large-context-window LLM inference

**Medium-term (18-36 months):**
- Move into training workloads (not just inference) — the Distil Labs case study shows training is already happening on the platform
- Build "Cerebrium Flex" (mentioned on pricing page) — automatic hardware matching per workload — into a full optimization engine
- Enterprise security expansion (HIPAA, GDPR, ISO 27001) to unlock health tech and regulated industries

**Long-term:**
- Become the default inference platform for the open-source model ecosystem
- Potential acquisition target for a GPU cloud company (CoreWeave, Lambda Labs) seeking a managed inference layer, or a cloud provider adding AI-native infrastructure

## What Is Missing from Public Data

- Monthly recurring revenue (MRR) and growth trajectory — the $8.5M raise provides a funding anchor but not a revenue signal
- Gross margins on the compute business — this is the critical unit economics question; cloud arbitrage businesses need careful analysis of GPU buying cost vs. billing rate
- Whether the team of 4 is the full picture or if there is additional contractor/offshore headcount
- Churn and expansion rates — do customers grow on the platform, or graduate to building their own infrastructure?
- Revenue concentration — how dependent is the business on any single customer
- Customer count vs. revenue breakdown

## Founder Interview Questions

1. The team is listed at 4 people with $8.5M raised and named enterprise customers including Twilio and Tavus. Either you are unusually capital-efficient or the team count is understated. Walk me through the actual headcount including contractors and how you operationally support enterprise SLAs at this scale.

2. Modal is a direct competitor with a similar serverless GPU model and strong developer adoption. What is the practical difference in what a team deploying a voice agent experiences on Cerebrium vs. Modal, and where do you consistently win?

3. Your pricing shows per-second billing which implies you are absorbing the cost of GPU idle time between requests. What does your actual GPU utilization look like across your infrastructure, and at what utilization rate does the business become profitable?

4. The Distil Labs case study is compelling. Who initiated that relationship, how long did it take from first contact to production, and what does their monthly spend look like today?

5. GPU snapshotting is the technical innovation that enables your 2-4 second cold starts. Is this proprietary to Cerebrium, or is it something a larger cloud provider could implement relatively quickly if they chose to compete directly?

6. Voice AI is clearly your strongest beachhead. What percentage of your current revenue comes from voice workloads vs. LLM inference vs. image/video? And where is the growth rate fastest?

7. You have SOC 2 Type II and appear to be working on HIPAA/GDPR/ISO 27001. Who are your first healthcare or regulated-industry enterprise customers, and what compliance work was required to land them?

8. What is your GPU procurement strategy — are you running on-demand instances from AWS/GCP, do you have committed capacity contracts, or do you have any physical infrastructure? This directly determines your gross margin ceiling.

9. At $8.5M raised, what is the specific ARR milestone or capability milestone that defines success for this round and triggers the Series A conversation?

10. The open-source LLM ecosystem is evolving fast, with new architectures requiring different hardware optimization. How do you stay ahead of the hardware-model pairing problem as the model landscape changes every 6 months?
