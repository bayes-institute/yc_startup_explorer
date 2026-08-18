import os

BASE = r'C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies'

def write_memo(slug, content):
    path = os.path.join(BASE, slug, 'analysis.md')
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Written: {path}')

# --- OLLAMA ---
write_memo('ollama', """# Ollama -- VC Investment Memo

**Batch:** W21 | **Status:** Active | **Location:** San Francisco, CA
**Founders:** Jeffrey Morgan, Michael Chiang
**Raised:** $65M (July 2026) | **Users:** ~9M

---

## 1. Industry Reality and Underlying Pain

The enterprise and developer AI market bifurcated sharply between 2023 and 2026: on one side, hosted APIs from OpenAI, Anthropic, and Google dominate for convenience and capability; on the other, a rapidly growing cohort of engineers, enterprises, and regulated industries cannot or will not route sensitive data through third-party API endpoints. The open-source LLM ecosystem has closed the capability gap dramatically, but running these models locally has historically required deep ML infrastructure knowledge: CUDA setup, quantization decisions, memory management, batching, and model-format wrangling. The gap between wanting to run a model and actually having it serve requests was, for most developers, measured in days of lost time and configuration pain.

Simultaneously, AI regulation in the EU, financial services data residency requirements in the US and UK, healthcare HIPAA obligations, and growing corporate concern about training data leakage through API providers have created a structural pull toward self-hosted, on-premise AI -- but enterprises lack the tooling to do it efficiently.

## 2. Why This Problem Deserves a Company Now

Three forces converged to make 2023-2026 the right window: (1) Open-weight models reached production-grade quality -- Llama 3, DeepSeek, and Mistral variants are genuinely competitive with GPT-3.5 and approaching GPT-4 on many benchmarks; (2) Consumer and enterprise hardware improved dramatically -- Apple Silicon M-series chips made running 7B-70B parameter models viable on a MacBook Pro without a discrete GPU; (3) The developer tooling layer for local inference was still fragmented, manual, and hostile to non-ML-specialists. Ollama arrived precisely at this intersection: high-quality open models, accessible hardware, and a missing abstraction layer.

The business case for on-premise LLMs strengthened further as enterprises calculated the total cost of API-based AI at scale. At sufficient token volumes, self-hosted models running on owned or leased GPU infrastructure become dramatically cheaper than pay-per-token API pricing.

## 3. What Customers Did Before

Before Ollama, running local LLMs required: manually downloading model weights from Hugging Face, installing llama.cpp or text-generation-inference, configuring GPU layers, managing GGUF or safetensors file formats, and wiring up a REST interface manually. Developers spent hours to days on setup per model, and updating to a new model version meant repeating the process. Enterprise teams relied on DevOps specialists to build and maintain internal inference servers. Smaller teams either accepted API dependency or skipped local inference entirely. The Docker analogy is apt: just as containers commoditized application packaging and deployment, Ollama commoditized model packaging and local serving.

## 4. Product Mechanics

Ollama is a CLI-first tool and local inference server that wraps open-source LLMs in a unified interface. A single command (ollama run llama3) downloads a quantized model, configures optimal hardware settings, and starts serving requests through a local API endpoint that mirrors the OpenAI API schema. This API compatibility is critical: developers can swap api.openai.com for localhost:11434 in existing code with minimal changes.

Key technical features include automatic model quantization selection based on available VRAM, multi-model management, an open model registry (Ollama.com/library), Modelfile configuration for custom system prompts and parameters, and native integrations with LangChain, LlamaIndex, Open WebUI, and dozens of other AI frameworks. The product has evolved from purely local execution to include cloud inference (US, Europe, Singapore) -- allowing the same API to route to cloud-hosted open models when local resources are insufficient. This cloud offering extends the total addressable use case from hobbyists to teams and enterprises that need horizontal scalability without giving up the open-model ethos.

## 5. Key Wedge and Differentiation

Ollama's wedge is developer experience parity with Docker: zero-configuration model deployment, a model hub with versioned artifacts, and an API that existing tooling already speaks. Differentiation from competitors (LM Studio, Jan.ai, LocalAI) lies in (1) CLI-first design integrating into developer workflows; (2) OpenAI API schema compatibility, reducing integration friction to near zero; (3) a curated, versioned model library; (4) the managed cloud offering extending the same interface to fleet-scale inference; and (5) network effects from the Ollama model ecosystem. With 9M users and 302K+ model pulls on individual models, Ollama has established a significant distribution moat that would be expensive and slow to replicate.

## 6. Customer Profile

Primary users are software engineers and AI developers who want to run open models for prototyping, agentic systems, or production inference without API dependency. Secondary users include enterprises in regulated industries (finance, healthcare, legal, government) that require on-premise model hosting for data residency or compliance. A third segment is researchers and hobbyists experimenting with model fine-tuning and evaluation. Enterprise customers likely include Fortune 500 technology, financial services, and healthcare companies building private AI stacks.

## 7. Business Model and Pricing

Ollama's core tool is open source and free (MIT license), which drives the 9M user base and community flywheel. Monetization layers on top through: (1) managed cloud inference with pay-per-use or subscription pricing for teams and enterprises; (2) potential enterprise support and SLA contracts for on-premise deployments; (3) possible registry and model hosting services. The $65M raise in July 2026 suggests investors are backing a platform play -- the open-source user base as a distribution engine for a cloud inference business, analogous to HashiCorp, Elastic, or MongoDB's open-core models.

## 8. Competitive Landscape

**Direct competitors:** LM Studio (GUI-focused, stronger consumer appeal but weaker developer tooling), Jan.ai (open-source desktop app), LocalAI (Docker-based, more DevOps-oriented), Llama.cpp (lower-level, no UI or model hub). None have achieved Ollama's developer adoption scale.

**Adjacent threats:** Cloud hyperscalers (AWS Bedrock, Azure AI Foundry, GCP Vertex) offering hosted open models reduce the incentive to self-host for enterprises that trust their cloud provider. Hugging Face's Inference Endpoints offer self-hosted open models in cloud VPCs.

**Structural advantage:** Ollama's combination of local-first design, CLI ergonomics, API compatibility, and community scale gives it a developer loyalty that cloud-hosted alternatives structurally cannot replicate for the privacy-first and offline-capable use cases. Every new open-weight model release strengthens Ollama's platform value rather than competing with it.

## 9. Expansion Path

Near-term: deepen the managed cloud offering, add fleet management for enterprise teams running Ollama at scale across many machines, and expand the model registry with fine-tuning and custom model publishing capabilities. Medium-term: enterprise contracts with SLA guarantees, compliance certifications (SOC 2, HIPAA BAA), and professional services for on-premise deployment at large regulated institutions. Long-term: Ollama becomes the de facto runtime layer for private AI infrastructure -- analogous to what Docker/Kubernetes became for containers -- capturing value through compute, model hosting, and enterprise tooling rather than the open-source core.

## 10. What Is Missing from Public Data

- Revenue figures and growth trajectory for the managed cloud product
- Enterprise customer names and contract sizes -- is ARR driven by many small teams or a handful of large enterprise contracts?
- Gross margin structure -- what do cloud inference economics look like at scale vs. API-provider margins?
- Founder background details -- what did Jeffrey Morgan and Michael Chiang build before Ollama, and what is the YC W21 original company context given that Ollama launched publicly in mid-2023?
- Competitive win/loss data against LM Studio and LocalAI in enterprise evaluations
- Details of the $65M use of proceeds -- GPU infrastructure capex vs. engineering headcount vs. go-to-market
- Whether Ollama has a path to becoming a model provider itself (fine-tuning, training) or remains purely an inference runtime

## 11. Founder Interview Questions

1. The YC batch is listed as W21 but Ollama's public product launched in mid-2023 -- what was the company building in 2021-2022, what did you learn, and what precipitated the pivot or evolution to the current product?
2. You now have ~9M users and an open-source codebase. What percentage of usage converts to the managed cloud product, and what does the typical enterprise conversion journey look like?
3. The OpenAI API compatibility layer is a key feature -- how do you think about the risk that OpenAI changes its API schema in ways that create maintenance burden, and what is your API stability strategy?
4. Cloud hyperscalers (AWS Bedrock, Azure AI Foundry) are aggressively adding hosted open models. What is the specific customer profile that stays on Ollama's cloud rather than migrating to their existing cloud provider's open model offering?
5. What are the unit economics of managed cloud inference -- compute costs per token, gross margin, and how does it compare to what OpenAI or Anthropic charge for equivalent capability?
6. The $65M raise is substantial. What is the primary use -- GPU infrastructure capex, engineering, or go-to-market? What milestone does this capital fund you to?
7. Open source projects historically struggle to monetize the long tail of users who never pay. What is your strategy for converting developer users into paying cloud customers at scale, and what does that funnel look like today?
8. How are you thinking about model curation and trust on the Ollama registry? As the model hub grows, how do you prevent malicious or poorly-performing models from degrading trust in the platform?
9. Fine-tuning and custom model training are adjacent capabilities that many enterprise customers want alongside inference. Is this on your roadmap, and how do you think about the build vs. partner decision?
10. What is the competitive moat five years from now -- if Hugging Face, LM Studio, or a well-funded new entrant copies the CLI experience and model hub, what makes Ollama the winner?
""")

# --- OMANTA ---
write_memo('omanta', """# Omanta -- VC Investment Memo

**Batch:** S26 | **Status:** Active | **Location:** San Francisco, CA
**Founders:** Alfredo Gonzalez (CEO), Ranad Humeidi (CSO)
**Team Size:** 4 | **Founded:** 2026

---

## 1. Industry Reality and Underlying Pain

Modern oncology and rare disease care operates on population-level evidence applied to individual patients. Clinical guidelines, drug approvals, and treatment protocols are built from trials that exclude the very edge cases they are supposed to help. A patient with metastatic colorectal cancer with an unusual genomic co-mutation, a rare sarcoma subtype with fewer than 50 described cases in the literature, or an undiagnosed syndrome that has evaded three years of workup is, by definition, outside the scope of standard evidence. Oncologists and rare disease specialists are brilliant clinicians but cannot maintain simultaneous mastery of the molecular biology, emerging trial data, biotech pipeline, and novel diagnostic modalities relevant to every unusual case on their panel.

The result is a structural gap: complex patients whose cases demand the most sophisticated scientific attention receive the least, because the healthcare system has no mechanism for delivering personalized, sustained, PhD-level research to individual patients. Tertiary academic medical centers offer tumor boards and subspecialty consultation, but these are episodic events, not continuous programs. Patients who can afford it sometimes engage patient advocates or direct-to-consumer genomics, but these lack the scientific depth and operational capacity to run a real research program.

## 2. Why This Problem Deserves a Company Now

Three forces converged to make this moment the right one: (1) Multiomic profiling costs have collapsed -- whole genome sequencing, RNA-seq, spatial transcriptomics, and proteomics are now accessible at price points that make per-patient molecular programs economically feasible; (2) AI-assisted literature synthesis and bioinformatics pipelines have dramatically reduced the time required to analyze complex molecular data and connect it to therapeutic hypotheses; (3) The FDA's accelerated approval pathways, basket trials, and n-of-1 approaches have legitimized personalized therapeutic strategies at the regulatory level.

The founders have direct, recent proof that this model works operationally: Ranad Humeidi (CSO) personally built and directed a multimillion-dollar rare cancer research program for a single patient, coordinating researchers, physicians, biotechs, and drug developers. This is not a theoretical product -- it is a commercialization of a capability the founders have demonstrated in practice.

## 3. What Customers Did Before

Patients with exhausted standard options had three paths: (1) enroll in whatever clinical trial they could qualify for, regardless of molecular fit -- essentially a lottery; (2) engage a patient advocate who could search ClinicalTrials.gov and make introductions to academic centers, but without scientific depth; (3) seek a second opinion at a major cancer center like MD Anderson, Mayo, or Memorial Sloan Kettering, which provides an expert clinical opinion but not a sustained, coordinated research program. None of these alternatives deliver what Omanta promises: a team of PhD scientists dedicated to one patient's case, running new diagnostics, synthesizing the literature continuously, and building a therapeutic strategy that evolves as data comes in.

## 4. Product Mechanics

Omanta operates as a scientific services firm embedded in the care pathway of individual patients. The core offering includes: (1) team assembly -- PhD scientists matched to the specific biology and questions of each case; (2) records integration -- collecting and organizing clinical records, imaging, pathology, and all prior molecular data; (3) diagnostic gap identification and coordination -- identifying what additional testing would be informative; (4) multiomic analysis -- going beyond clinical-grade sequencing to include cutting-edge genomics, transcriptomics (RNA analysis showing active programs per cell type), and spatial proteomics; (5) therapeutic strategy development -- connecting disease biology to the strongest evidence base; (6) clinical interface -- providing clinicians with a living roadmap that evolves as new data and literature emerge.

The product is positioned as a collaborative partner for clinicians, not a replacement. The output to the physician is a structured, evidence-based briefing that informs real clinical decisions -- not a consumer-facing diagnosis.

## 5. Key Wedge and Differentiation

Omanta's wedge is founder credibility and demonstrated capability in an area where reputation is everything. The CSO's personal track record of building a multimillion-dollar, single-patient research program with documented results is the most powerful sales asset in this market. Differentiation from existing services: clinical genomics labs (Foundation Medicine, Tempus, Guardant) provide sequencing reports and limited interpretation, not coordinated research programs. Patient advocacy organizations provide community and basic navigation, not scientific depth. No existing commercial service delivers what Omanta describes: a full operational research program -- tissue logistics, multiomic profiling, literature synthesis, biotech outreach, therapeutic strategy -- coordinated by PhD scientists for one patient.

## 6. Customer Profile

Primary customers in the near term are likely high-net-worth patients or their families who have exhausted standard options, are preparing for potential recurrence, or have unresolved diagnoses -- and who have both the financial means and the sophistication to understand what Omanta offers. A secondary customer is the clinician or clinical team who wants a scientific partner for complex cases. Academic medical centers, patient foundations, and disease advocacy organizations could be institutional customers. International patients from markets where cutting-edge US-based cancer expertise is scarce represent a segment with high willingness to pay.

## 7. Business Model and Pricing

No pricing is disclosed publicly, consistent with a high-touch, premium service model. Based on the operational scope (PhD scientists, multiomic diagnostics, months-long engagements), pricing likely runs from $50,000 to $250,000+ per patient engagement, making this a B2B or high-net-worth B2C offering. The business model at this stage is high-margin scientific services -- the founders' intellectual capital and scientific network are the primary production inputs. Future monetization could include data licensing (aggregate multiomic data with appropriate consents), biotech partnership fees, or institutional subscriptions from academic medical centers.

## 8. Competitive Landscape

No direct commercial competitor operates at this level of personalization. N-of-1 Therapeutics and similar companies operate in adjacent spaces but with narrower scope. Tempus, Foundation Medicine, Guardant Health, and Caris Life Sciences offer advanced molecular profiling and some interpretation services but stop well short of coordinated research program management. The closest analog is personalized medicine programs at academic medical centers, but these are not commercially structured or broadly available. The scarcest resource in this market is not technology but scientific talent -- PhD scientists with the rare combination of deep disease biology expertise, clinical context fluency, and operational capacity to run complex programs for individual patients.

## 9. Expansion Path

Near-term (1-2 years): establish 10-20 high-profile case studies in oncology, build clinical partnerships with oncologists and cancer centers who will refer complex cases, and validate the operational model at small scale. The founders' Harvard, Broad Institute, and UCLA networks are the initial referral source. Medium-term (2-5 years): systematize the scientific program through AI-assisted literature synthesis and bioinformatics pipelines, expand the scientist team, and potentially partner with biotech companies to accelerate access to experimental therapeutics. Long-term: institutional sales to health systems, disease foundations, and insurers -- turning what is currently a premium concierge offering into a reimbursable or institutionally covered benefit.

## 10. What Is Missing from Public Data

- Pricing structure and whether any patients are currently enrolled -- how many cases have been completed, and what were the outcomes?
- Business model details: are patients paying directly, through philanthropic funds, or through clinical research budgets?
- Typical engagement duration and operational cost structure per case -- what are the gross margins?
- Whether the company plans to partner with or embed within academic medical centers or operate independently
- IP strategy around any novel therapeutic approaches identified for patients -- does Omanta retain any rights?
- Regulatory considerations -- at what point does the diagnostic and therapeutic strategy service trigger FDA oversight?
- How the founders plan to scale the PhD scientist team without diluting quality

## 11. Founder Interview Questions

1. You have described building a multimillion-dollar research program for a single patient -- how does that experience map to a repeatable, scalable business? What was the hardest part to operationalize?
2. What does pricing look like today, and who is actually paying -- patients out of pocket, family members, disease foundations, or clinical research budgets?
3. How do you manage the emotional and ethical complexity of working with patients who have exhausted standard options? What does a case outcome that falls short of the patient's hopes look like for the business relationship and team morale?
4. At what point in the engagement does Omanta's work reach the physician, and how do you navigate the clinical team's potential skepticism of an external scientific partner recommending changes to the care plan?
5. The CSO's track record is clearly your most powerful sales asset. How do you ensure the quality of scientific work as you hire additional PhD scientists and reduce the founders' direct involvement in each case?
6. Pharmaceutical and biotech companies pay enormous sums for access to molecularly characterized patient cohorts. Are you thinking about the data asset you're building, and how do you plan to handle consent and commercialization of aggregate insights?
7. How do you think about regulatory risk -- specifically the boundary between providing scientific information to a physician versus providing a medical recommendation, and whether the FDA could characterize any part of your offering as a regulated diagnostic or therapy selection service?
8. What is the referral pathway today -- are oncologists coming to you, are patients coming to you first, or are disease foundations making introductions?
9. Rare disease and oncology are very different scientific and clinical contexts. Which are you prioritizing first, and what dictates that sequencing?
10. If you prove out the model in high-net-worth oncology, what does the path to making this accessible to patients who cannot pay $100K+ look like -- is that through institutional partnerships, insurance reimbursement, or a different product tier?
""")

# --- OMNARA ---
write_memo('omnara', """# Omnara -- VC Investment Memo

**Batch:** S25 | **Status:** Active | **Location:** San Francisco, CA
**Founders:** Ishaan Sehgal, Kartik Sarangmath
**Team Size:** 4 | **Founded:** 2025

---

## 1. Industry Reality and Underlying Pain

The shift from single-turn LLM calls to long-running, autonomous AI agents has created an infrastructure gap that the current developer tooling ecosystem is not equipped to fill. Building and deploying production-grade agents requires solving a cluster of non-trivial problems simultaneously: how to persist agent state durably across restarts and disconnects, how to manage human-in-the-loop workflows when agents need approval before taking consequential actions, how to allocate and manage compute resources across heterogeneous machines, how to stream and reconnect to live agent sessions, and how to wire access control and audit logging into a multi-agent system.

Teams building agents today are reinventing this infrastructure from scratch for every deployment. A team building a Slack bot that runs Claude Code on a GitHub repository spends weeks on state management, reconnection logic, approval workflows, and deployment automation before writing a single line of domain-specific agent logic. The same problem is being solved simultaneously at hundreds of companies, generating enormous duplicated engineering effort.

## 2. Why This Problem Deserves a Company Now

Agent deployment is growing from experimental to production at a pace that is outrunning available infrastructure tooling. The moment agents are trusted with consequential actions -- writing code to a production repository, sending emails, modifying databases -- the requirements for durability, observability, and human oversight become non-negotiable.

The model-agnostic moment also matters: enterprises are no longer locked into a single LLM provider. They need infrastructure that can route to OpenAI, Anthropic, Mistral, or a self-hosted model without rearchitecting their agent system. The open-source, self-hostable angle is particularly timely as enterprise security teams grow skeptical of sending agent logs and tool call histories to third-party SaaS providers.

## 3. What Customers Did Before

Teams building production agents before Omnara relied on a patchwork: LangChain or LangGraph for orchestration (workflow primitives but no managed infrastructure for durability, compute, or human-in-the-loop); custom databases for state persistence, hand-rolled reconnection logic, and bespoke approval queues; cloud VMs provisioned manually per agent deployment; and Datadog or CloudWatch for logging (captures raw events but no agent-native observability). The result was fragile, difficult to maintain, and heavily customized per team. When an agent worker crashed mid-task, the agent lost its place and had to restart -- or was lost entirely.

## 4. Product Mechanics

Omnara is an open-source, model-agnostic control plane for managed agents, accessible through a unified REST API and a web console. The object model: an organization owns shared resources (model provider keys, secrets, machines, machine pools); a project scopes agents and grants access to those shared resources; an agent is a durable conversation with its own event log, config, and tool permissions.

The core architectural innovation is the event log as the agent's source of truth. Rather than storing agent state in a running process, Omnara persists every event (agent input, model output, tool result, context checkpoint) to a durable log. This means: no single machine owns the agent -- if a worker crashes, another picks up from the last saved event; streams are resumable by sequence number; and archived agents remain fully inspectable. The control plane runs the agent loop in small steps, pausing for human approval or custom tool results when required. Compute is decoupled from agent state: machines provide environments for tools like run_command, not homes for agent state. Users connect their own machines for free or use Omnara-provisioned cloud machines at $10/month. Model keys can be BYO (no markup) or topped up through Omnara at provider list rates. The flagship use case -- a Slack bot running Claude Code on a real repository from an Omnara-provisioned cloud machine -- demonstrates the product's ambition: agents doing meaningful engineering work asynchronously, with human oversight wired in.

## 5. Key Wedge and Differentiation

Omnara's wedge is the combination of open-source credibility and enterprise-grade durability in a single product. The open-source codebase lets security-conscious engineering teams audit exactly what they're running before adoption. The pricing model is aggressively developer-friendly: no per-seat fees, no token markup, no credit card required to start. Differentiation: LangChain/LangGraph provides orchestration primitives but no infrastructure; Temporal provides durable workflow execution but is not agent-native or model-aware; LangSmith provides observability but not execution or compute. Omnara is the only product integrating state, compute, human oversight, and multi-provider model routing into a single, open-source control plane. Ishaan Sehgal built Kaito (GPU deployment automation for Kubernetes at Microsoft), giving direct insight into enterprise AI infrastructure decision-making.

## 6. Customer Profile

Primary customers today are engineering teams building production agent systems who have hit the scaling limits of hand-rolled infrastructure: teams building coding agents (Claude Code-style workflows), customer support automation with escalation to humans, data pipeline agents, and research/analysis agents. The ideal early customer is a 10-50 person engineering team that has already validated an agent use case and is now productionizing it. Secondary targets are enterprises with stringent security requirements who need on-premise or VPC-deployed agent infrastructure with SSO, RBAC, and SIEM integration.

## 7. Business Model and Pricing

Omnara has a freemium, usage-based model: (1) Platform -- open source and free (or use hosted version free); (2) Machines -- flat $10/machine/month for Omnara-provisioned cloud machines, unlimited BYO machines free; (3) Model credits -- topped up at provider list rates with no markup, credits never expire. This pricing is deliberately developer-first. The enterprise tier (Custom) adds on-prem/VPC deployment, SSO/OIDC, RBAC, SIEM wiring, queryable Postgres ownership, versioned releases, security review support, custom branding, and direct founder access with committed response times. The business model depends on converting free developer users to paying cloud machine customers and, most lucratively, landing enterprise contracts -- analogous to the GitLab, HashiCorp, or Elastic open-core model.

## 8. Competitive Landscape

No single product occupies the exact same space. The closest are: Temporal (durable workflow execution, but not agent-native or model-aware), LangSmith/LangGraph Platform (agent observability and orchestration but single-provider-friendly and not self-hostable in the same way), AgentOps (monitoring, not execution), and Helicone/Braintrust (LLM observability, not agent infrastructure). OpenAI Assistants API and Anthropic's Agent SDK offer managed agent infrastructure for their own models, with tight provider lock-in. The market is moving toward multi-provider architectures, and Omnara's model-agnostic stance is a structural advantage as long as the LLM provider landscape remains fragmented.

## 9. Expansion Path

Near-term: grow the open-source community, land 5-10 design-partner enterprise customers on the custom tier, and expand the managed compute pool. Medium-term: build out agent observability features (performance analytics, cost attribution per agent, replay and debugging), a marketplace of pre-built agent skills/profiles, and integrations with GitHub, Jira, and Slack as first-class citizens. Long-term: Omnara becomes the AWS of agent infrastructure -- the opinionated, production-grade runtime that teams build on, with the open-source core driving adoption and the managed cloud and enterprise tiers capturing revenue.

## 10. What Is Missing from Public Data

- Current paying customer count and monthly revenue -- is there meaningful ARR, or is the product still in the free developer adoption phase?
- Compute economics at scale -- what is the margin on Omnara-provisioned machines at $10/month?
- Whether the open-source community is growing at a pace consistent with meaningful commercial funnel development (GitHub stars, contributor count)
- Details on enterprise pilot customers and what their use cases revealed about product gaps
- How a team of 4 plans to prioritize between deepening core infrastructure and building the ecosystem
- The specific technical architecture -- what database, streaming system, worker orchestration -- and whether it is mature enough for enterprise-grade SLAs
- Competitive intelligence on whether larger players (Temporal, LangChain, Databricks) are moving into this exact space

## 11. Founder Interview Questions

1. The event-log-as-agent architecture is elegant -- what are its practical limits? At what agent conversation length or tool call volume does the log approach create latency or storage problems, and how have you addressed that?
2. You describe the flagship use case as Claude Code running from a Slack bot on a cloud machine. How many teams are actually using this in production today, and what have they taught you about what needs to be more robust?
3. Open-source projects succeed commercially when community adoption creates a funnel for the paid product. What is your current GitHub trajectory (stars, contributors, forks), and what is the conversion rate from free hosted user to paying machine customer?
4. The enterprise custom tier requires on-prem deployment, SSO wiring, and SIEM integration -- substantial professional services work for a team of 4. What does onboarding look like operationally, and how do you avoid PS work consuming all of your engineering bandwidth?
5. Model agnosticism is a core feature, but each model provider has subtly different API behaviors, rate limits, and failure modes. How do you abstract those differences cleanly, and what has broken in practice when a provider has an outage or changes their API?
6. Human-in-the-loop is listed as a key feature -- what does the approval UX actually look like for a developer whose agent is paused waiting for approval at 2am on a long-running task? How do you handle time-sensitive agent decisions?
7. Temporal is the dominant durable workflow platform for enterprises. Many enterprise engineering teams already have it deployed. How do you compete when they ask why not just use Temporal for agent workflows?
8. The machine pricing is $10/month flat -- how do you think about GPU machine pricing, and is there a path to offering GPU compute through Omnara as inference costs for open models continue to fall?
9. What is the biggest technical failure you have had in production with an agent running through Omnara, and what did it reveal about gaps in the control plane?
10. Where do you see Omnara in three years -- a developer tool with a strong OSS community and modest ARR, or a genuine infrastructure platform with large enterprise contracts? What metrics will determine whether this is a Series A story?
""")

# --- ONCACTUS (Cactus) ---
write_memo('oncactus', """# Cactus (Oncactus) -- VC Investment Memo

**Batch:** P25 (Spring 2025) | **Status:** Active | **Location:** San Francisco, CA
**Founders:** Ajith Govind (CEO), Avinash Joshi (CTO)
**Team Size:** 2 | **Founded:** 2024
**YC Partner:** Tom Blomfield

---

## 1. Industry Reality and Underlying Pain

The home services industry -- HVAC, plumbing, roofing, electrical, general contracting -- is a $150B US market defined by a paradox: companies spend heavily to generate leads but systematically destroy value at the moment of conversion. A roofing company spending $10,000/month on Google ads, Angi, and Thumbtack generates inbound calls. But the technician is on a roof, the dispatcher is handling two other calls, and after-hours inquiries hit voicemail. The majority of callers who reach voicemail never leave a message -- they call the next company on the search results page. Industry data suggests 10-20% of leads go to voicemail and are lost entirely, and after-hours calls (which represent a disproportionate share of emergency-driven demand for HVAC and plumbing) are particularly vulnerable.

The operational reality of trades businesses compounds this: the owner-operator or small management team handles estimating, job scheduling, crew management, and customer relations simultaneously. Adding a full-time receptionist or answering service was historically expensive, unreliable, and required training on trade-specific vocabulary and qualification criteria.

## 2. Why This Problem Deserves a Company Now

AI voice technology reached the quality threshold required for natural-sounding, context-aware phone conversations in 2023-2024. Earlier conversational AI was obviously robotic and would have increased caller abandonment. Today's voice AI can handle dynamic conversations -- answering caller questions, qualifying leads, booking appointments, and escalating to a human -- in a manner that most callers cannot distinguish from a human receptionist.

The window for building the category-defining brand in trades AI voice is likely 18-36 months before the space becomes crowded. Cactus's recognition by TechCrunch and Forbes as among the most promising P25 startups suggests strong early Demo Day traction.

## 3. What Customers Did Before

Home services businesses used a patchwork of inadequate solutions: (1) Voicemail -- the default, free, and responsible for the bulk of lead loss; (2) Traditional answering services (PatLive, Ruby Receptionist, MAP Communications) -- human operators with no trade knowledge, often slow to answer (average 2-3 minutes), and expensive at $0.75-$2.00/minute; (3) Internal dispatch -- a dedicated person on the phones, typically only during business hours, costing $35-55K/year in salary; (4) CRM-native scheduling bots -- tools like Housecall Pro's booking widget, which capture inbound web traffic but cannot handle phone calls. None delivered the combination of immediate response, trade-specific qualification, CRM integration, bilingual capability, and 24/7 coverage that Cactus promises.

## 4. Product Mechanics

Cactus is a voice AI platform that serves as an always-on answering service and outbound revenue engine for home services businesses. On the inbound side: every call is answered in under 60 seconds, the AI qualifies the caller with trade-specific questions, captures the lead, and books directly into the customer's CRM -- Housecall Pro, Jobber, FieldEdge, or ServiceTitan. The AI answers in English and Spanish, switching automatically mid-call.

On the outbound side: Cactus proactively contacts warm leads (estimates sent but not converted), dormant customers (last job 12+ months ago), and unworked leads from the CRM. This transforms the product from a call-handling tool into an active revenue generation engine -- a differentiation that most competitors in the answering service space do not offer.

Setup takes 48-72 hours, handled entirely by the Cactus team. Month-to-month contracts reduce adoption friction. The reported customer outcomes are striking: a NC roofing company ($299K collected in 10 weeks, 199x ROI), a UT plumbing and HVAC company ($180K in 4 months, 90x ROI), a general contractor (555% job growth in one month, $2.09M invoiced).

## 5. Key Wedge and Differentiation

Cactus's wedge is the ROI guarantee embedded in the value proposition: if we don't add revenue, we don't stay. This performance-oriented framing lowers the perceived risk of adoption and creates a self-selecting customer base of businesses with sufficient call volume to generate visible ROI quickly. The month-to-month contract reinforces this -- customers stay because it works, not because they're locked in.

Differentiation from traditional answering services: AI-native (no human labor cost per call, consistent quality at any volume), trade-specific training, CRM-native integration, bilingual out of the box, and outbound capability. Differentiation from generic AI voice tools (Bland.ai, Retell, Vapi): Cactus is a vertical-specific product tuned to trades, not a horizontal developer tool. CEO Ajith Govind's background as a 2x YC founder (Turing Labs W20, raised $20M, delivered $65M in impact to top CPGs) provides both operational credibility and investor confidence.

## 6. Customer Profile

Ideal customer is an owner-operator or small management team running an HVAC, plumbing, roofing, or electrical business with annual revenue of $1M-$20M, existing ad spend on Google/Angi/Thumbtack, and a CRM (Housecall Pro or Jobber). These businesses have enough call volume to generate visible ROI but not enough administrative staff to handle overflow and after-hours calls reliably. The decision-maker is the owner or operations manager, who is highly ROI-focused and skeptical of technology that does not deliver measurable results quickly. The addressable market is large and fragmented: approximately 500,000 home services businesses in the US, the majority owner-operated or employing fewer than 20 people.

## 7. Business Model and Pricing

Pricing is not publicly disclosed but the performance orientation and month-to-month structure suggest a subscription model in the range of $300-$1,500/month depending on call volume and features. At the ROI levels cited (199x, 90x), even a $3,000/month price point would represent an extraordinary deal for the customer. The unit economics depend on AI voice infrastructure cost (per-minute charges from underlying providers) versus revenue per customer. As call volume scales, per-minute AI costs should decline while revenue per seat holds steady, improving gross margins.

## 8. Competitive Landscape

**Direct AI voice competitors for home services:** Signpost, Verse.ai (lead response, broader verticals), ServiceTitan's embedded AI features. No dominant player has locked up the trades vertical in AI voice.

**Traditional answering services:** PatLive, Ruby, MAP Communications -- human-staffed, higher per-minute cost, less trade-specific, no CRM integration depth.

**Platform risk:** Housecall Pro, Jobber, and ServiceTitan could theoretically build AI voice answering natively. Integration depth and switching cost management will be important as these platforms evolve.

**Tailwinds:** Google's local services ads infrastructure increasingly rewards businesses with high answer rates and fast response times. Cactus's core product improves those metrics, creating a virtuous cycle.

## 9. Expansion Path

Near-term: deepen HVAC, plumbing, and roofing penetration in the US, expand CRM integrations (FieldEdge, ServiceTitan for the mid-market tier), and add electrical and general contracting verticals. Medium-term: build out the outbound revenue engine into a more sophisticated revenue operations product -- automated follow-up sequences, customer lifetime value management, and cross-sell/upsell campaigns powered by job history data. Long-term: become the operating system for home services customer communications -- owning every touchpoint from first call through job completion, review solicitation, and repeat booking.

## 10. What Is Missing from Public Data

- Current customer count and monthly recurring revenue -- how many paying customers, and what is the average contract value?
- Churn rate -- month-to-month contracts are a retention risk; what is the actual monthly churn, and what drives cancellations?
- Unit economics in detail: AI voice infrastructure cost per call, gross margin per customer, LTV/CAC ratio
- Whether there is a defined pricing page or if pricing is fully sales-led
- Details on how outbound calling is positioned and priced -- and TCPA compliance approach for auto-dialers
- Ajith's rationale for pivoting from Turing Labs (CPG AI) to Cactus (trades voice AI)
- The technical stack powering the voice AI -- proprietary model or third-party (Bland, Retell, Vapi)

## 11. Founder Interview Questions

1. You pivoted from Turing Labs (CPG AI, Series A) to Cactus (trades voice AI) -- what drove that decision, and what did you learn from Turing Labs that you are applying here?
2. The ROI numbers in your description are extraordinary (199x, 90x, 555% job growth). Can you walk through the methodology on one of those case studies in detail -- what counts as Cactus-attributed revenue, and how do you prevent attribution inflation?
3. Month-to-month contracts reduce adoption friction but create churn risk. What is your actual monthly churn rate, and what are the top reasons customers cancel?
4. TCPA compliance for outbound calling is a significant regulatory risk. How have you structured the outbound calling product to ensure compliance, and have you had any customer complaints or regulatory inquiries?
5. Housecall Pro, Jobber, and ServiceTitan are your primary CRM integration partners -- but they are also potential competitors if they build native AI voice. How deep is your integration, and what is your strategy if one of them builds a competing product and deprecates your API access?
6. The bilingual (English/Spanish) capability is listed as a key feature. What percentage of your customers' call volume is in Spanish, and was this a customer-driven requirement or a product decision?
7. With 2 people on the team, how are you handling implementation, customer success, and iteration simultaneously? What does the onboarding and support workflow look like, and when do you need to hire?
8. What is the pricing structure -- flat subscription, per call, per minute -- and what is the average monthly revenue per customer today?
9. How does Cactus handle edge cases: an angry caller, a complex technical question about equipment compatibility, a request for a price quote that requires knowing job-specific details? Where does the AI fail, and what happens then?
10. The home services market is your current focus, but the core product (AI voice answering + CRM integration + outbound) is applicable to many other SMB verticals. What is your intentional strategy -- go deep in trades and own that vertical, or use trades as a wedge into a broader SMB platform?
""")

# --- ONECHRONOS ---
write_memo('onechronos', """# OneChronos -- VC Investment Memo

**Batch:** S16 | **Status:** Active | **Location:** New York City, NY
**Founders:** Stephen Johnson, Kelly Littlepage
**Team Size:** 35 | **Founded:** ~2016
**YC Partner:** Jared Friedman

---

## 1. Industry Reality and Underlying Pain

Institutional equity trading in the US operates across a fragmented landscape of approximately 50+ registered trading venues -- exchanges, dark pools, and Alternative Trading Systems (ATSs) -- with order matching mechanisms that have changed little since the 1990s. The dominant paradigm is the continuous limit order book: orders are matched on a first-come, first-served basis by price, with time priority as the tiebreaker. This mechanism was designed for a world where execution speed was the dominant constraint. In 2026, high-frequency traders have exploited time-priority matching to extract adverse selection from institutional order flow at scale, and the gap between what institutional traders need to accomplish (minimize market impact while achieving complex multi-leg execution objectives) and what venues offer (fast, simple order matching) has never been wider.

Institutional traders -- asset managers, hedge funds, pension funds -- have developed increasingly sophisticated algorithmic execution strategies to work around venue limitations, but these algorithms operate within a market structure not designed for them. Voice trading between institutional desks solves this problem for large blocks but is slow, non-scalable, and creates information leakage risk.

## 2. Why This Problem Deserves a Company Now

Three factors converged to make OneChronos's market timing viable: (1) Computational economics -- the combinatorial auction algorithms at the heart of Smart Markets require solving complex optimization problems in milliseconds; improvements in hardware and algorithm design made this feasible at financial market speed and scale for the first time in the 2015-2020 timeframe; (2) Academic validation -- the 2020 Nobel Prize in Economic Sciences awarded to Paul Milgrom and Robert Wilson for auction theory directly validated the combinatorial auction mechanisms that OneChronos employs, providing regulatory and institutional credibility; (3) Market structure fatigue -- institutional participants have grown increasingly frustrated with lit market fragmentation, HFT adverse selection in dark pools, and the failure of existing ATSs to deliver meaningful price improvement.

The regulatory environment is also supportive: SEC scrutiny of payment for order flow (PFOF) and the broader market structure reform agenda has created political will for innovation in how orders are matched.

## 3. What Customers Did Before

Institutional equity desks used a combination of: (1) lit exchange order books (NYSE, Nasdaq) -- efficient price discovery but significant market impact for large orders; (2) dark pools (IEX, Virtu MatchIt, Goldman Sigma X, Morgan Stanley MS Pool) -- reduced market impact but poor price improvement and liquidity uncertainty; (3) block trading networks (Liquidnet, BIDS Trading) -- designed for large block matching but limited to willing sellers at specific price levels; (4) algorithmic execution (VWAP, IS strategies from bulge bracket and agency brokers) -- sophisticated but cannot express complex conditional logic; (5) voice trading -- allows full expression of trading intent but is slow, expensive, and creates information leakage risk. No existing mechanism allowed an institutional trader to electronically express a complex, conditional trading preference and have that preference matched optimally against counterparties with complementary objectives.

## 4. Product Mechanics

OneChronos operates as a registered US equities ATS (Alternative Trading System), regulated by FINRA and the SEC. The core innovation is Expressive Bidding -- a mechanism that allows market participants to submit orders expressing complex, conditional trading preferences, not just price and quantity. These preferences are matched using combinatorial auction techniques: a mathematical optimization engine that finds the set of matches that maximizes total surplus across all submitted orders simultaneously, rather than matching orders one at a time.

The auction runs periodically (not continuously), accumulates orders with their full expressed preferences, solves the optimization problem, and executes the matched set. This Smart Market structure eliminates time-priority racing (HFT firms have no advantage from being first to submit an order evaluated in a batch), allows expression of complex conditional logic, and generates outcomes -- price improvement, liquidity, trade size -- that traditional order-matching cannot achieve.

OneChronos offers brokers a mechanism to enhance existing algorithms (VWAP, IS, liquidity-seeking, multi-objective execution) by adding Expressive Bidding as an additional routing destination. A notable recent development (July 2025): OneChronos partnered with Auctionomics to launch a GPU compute market using the same combinatorial auction mechanism.

## 5. Key Wedge and Differentiation

OneChronos's structural differentiation is the Expressive Bidding mechanism itself -- no other registered ATS or exchange offers comparable order expressiveness combined with combinatorial optimization matching. This is patentable intellectual property, and the regulatory barrier to launching a competing ATS (SEC registration, FINRA membership, systems testing, broker-dealer connectivity) is high enough to provide meaningful lead time. The Nobel Prize imprimatur on the underlying mechanism is a powerful sales tool with institutional customers who need to justify routing decisions to compliance and investment committees. The wedge with brokers -- offering Expressive Bidding as an enhancement to existing algorithms rather than a replacement -- reduces adoption friction significantly.

## 6. Customer Profile

Primary customers are institutional investors accessing the venue through their broker-dealers: asset managers (long-only and hedge funds), pension funds, and sovereign wealth funds with large equity orders where market impact and execution quality matter. The immediate sales relationship is with the broker-dealers (bulge bracket and agency brokers) who must integrate OneChronos as a routing destination in their algorithms. The typical use case is large institutional orders (100,000+ shares, $5M+ notional) where the execution quality difference between a traditional dark pool and an optimized Smart Market is material.

## 7. Business Model and Pricing

ATSs typically earn revenue through maker/taker or flat per-share transaction fees on matched volume. OneChronos's exact fee schedule is not public but would be competitive with dark pool pricing (typically $0.0010-$0.0025 per share for institutional dark pools). At institutional order sizes and volumes, even small per-share fees generate significant revenue. The key metric is matched volume -- the ATS only earns on trades that execute, creating strong alignment between venue quality and revenue. The GPU compute auction market may represent a second revenue stream and proof of concept for licensing Smart Market infrastructure in other asset classes.

## 8. Competitive Landscape

**Dark pools and ATSs:** IEX (known for speed bump/fairness), Liquidnet (block trading), BIDS Trading (block), Virtu MatchIt, Goldman Sigma X, Morgan Stanley MS Pool, JPMorgan JPMX -- the top dark pools collectively handle substantial institutional flow, but all use conventional order-matching mechanisms.

**Exchange innovation:** IEX's D-Limit order type and other exchange-level innovations have addressed some HFT adverse selection concerns but have not introduced Expressive Bidding.

**Regulatory moat:** Maintaining an ATS registration and FINRA membership creates a substantial barrier to entry for new competitors. The decade-long track record of operating a regulated venue is itself a competitive asset -- institutional compliance teams are deeply risk-averse about routing to unproven venues.

**Competitive risk:** If a large exchange (Nasdaq, NYSE) or a dominant dark pool operator (Goldman, JPMorgan) decides to implement combinatorial auction matching, they would have significant distribution advantages. The patent portfolio and first-mover market share are the primary defenses.

## 9. Expansion Path

Near-term: deepen institutional broker-dealer connectivity, grow matched volume in US equities, and expand Expressive Bidding order type coverage (options, ETFs, fixed income). The 6 active job postings suggest active team scaling, likely in technology and business development.

Medium-term: the GPU compute auction market is the most interesting expansion signal. If combinatorial auctions prove effective in allocating GPU compute resources -- a market characterized by complex, conditional demand (I need 100 A100s from 3am-6am, only if I can get them all simultaneously) -- the opportunity is enormous. Datacenter compute, cloud spot market optimization, and spectrum allocation are all markets where Expressive Bidding has theoretical advantages.

Long-term: OneChronos becomes a market design and operation company, not solely a US equities ATS. The core intellectual property could be licensed or deployed in derivatives, fixed income, foreign exchange, commodities, and digital assets.

## 10. What Is Missing from Public Data

- Matched volume data -- what is the actual trading volume on the OneChronos ATS, and how has it grown? This is the single most important indicator of product-market fit for a trading venue.
- Broker-dealer connectivity -- which brokers are currently routing flow to OneChronos?
- Revenue and growth trajectory -- as a regulated financial entity, some financial data may be available through FINRA/SEC filings, but public data is sparse.
- The GPU compute market details -- what is the mechanism design, who are the buyers and sellers, and is this live or still in development as of July 2025?
- Founder backgrounds in detail -- Stephen Johnson and Kelly Littlepage have limited public profiles; understanding their specific backgrounds in finance, technology, and auction theory is important for assessing team-market fit.
- Whether the company has been profitable or continues to require external capital -- S16 is a nearly decade-old company; the long gestation period for ATS businesses means the capital efficiency story is unusual.

## 11. Founder Interview Questions

1. You have been operating since S16 -- nearly a decade. What did the journey from idea to operating ATS look like, and what was the single hardest moment that almost killed the company?
2. Matched volume is the lifeblood of an ATS. What is your current average daily matched volume, how has it grown over the last 12 months, and what are the milestones you are targeting?
3. The Nobel Prize validation is a powerful narrative, but institutional investors are notoriously conservative about routing decisions. How do you break through compliance and execution committee skepticism to get a new broker to add OneChronos as a routing destination?
4. The GPU compute market with Auctionomics is a fascinating expansion. What was the genesis of that partnership, and what does the market design look like -- who are the buyers, who are the sellers, and how does the combinatorial auction mechanism address the specific dynamics of GPU spot markets?
5. If Goldman Sachs or Nasdaq decided to build a competing combinatorial auction ATS tomorrow, how long would it take them to get operational, and what is your sustainable competitive moat beyond first-mover and patent protection?
6. An ATS has a classic chicken-and-egg problem: liquidity attracts liquidity, but you need liquidity to attract liquidity. How did you solve this at launch, and are there any structural mechanisms you use to bootstrap liquidity in the early days of a new order type or market segment?
7. What is the Expressive Bidding order type that has been most adopted in production, and what does the actual usage data reveal about how institutional traders are expressing their preferences?
8. What markets beyond equities and GPU compute do you believe are most amenable to Smart Market mechanisms, and what is your timeline for entering those markets?
9. The SEC has been active on market structure reform. How has the regulatory environment -- particularly discussions around PFOF, exchange fees, and ATS transparency -- affected OneChronos's competitive positioning?
10. You have 6 open job postings -- what roles are you hiring for, and what does the organizational build-out over the next 18 months look like? Are you primarily investing in technology, market development, or regulatory and compliance capabilities?
""")

print('All 5 memos written successfully.')
