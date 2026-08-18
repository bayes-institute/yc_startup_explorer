# Investment Memo: Epsilla

**Date:** August 2026
**Batch:** YC S23
**Stage:** Seed
**Sector:** AI Infrastructure / Enterprise SaaS / AI Agents
**Location:** San Francisco, CA
**Total Raised:** Not disclosed
**Team Size:** 3
**YC Partner:** Diana Hu

---

## 1. Company Overview

Epsilla is an all-in-one platform for building, deploying, and managing AI agents powered by enterprise private knowledge and data. The platform is designed to be accessible for domain professionals without engineering backgrounds (via a no-code drag-and-drop interface) while remaining deeply customizable for technical AI teams, and enterprise-grade in its security, scalability, and integration capabilities.

Founded in 2023 and selected for YC Summer 2023, Epsilla's three founders share a common background: all are former leaders at TigerGraph, where they built the DBaaS offering, cloud portal, and cloud infrastructure for TigerGraph's graph analytics platform. The company began as a high-performance vector database, pivoted to a full AI agent platform, and has since launched multiple product iterations including HarnessRouter (AI agent routing) and ClawTrace (agent observability).

---

## 2. Problem and Market Opportunity

Enterprises across every vertical want to deploy AI agents that can answer questions, automate workflows, and assist employees using the organization's own documents, databases, policies, and institutional knowledge. The problem is that building these systems requires expertise in multiple technical domains:

- **Vector database infrastructure:** Setting up, tuning, and scaling a vector database for RAG requires dedicated infrastructure expertise.
- **RAG pipeline engineering:** Designing document ingestion, chunking, embedding, retrieval, and reranking pipelines requires MLOps capability that most enterprise IT teams do not possess.
- **Agent orchestration:** Connecting a language model to tools, memory systems, and retrieval pipelines in a reliable, production-grade way is a non-trivial engineering problem.
- **Security and compliance:** Enterprise deployments require SOC 2 compliance, data residency controls, role-based access controls, and audit logging, none of which are provided by open-source frameworks like LangChain out of the box.

The total addressable market for enterprise AI agent platforms is enormous. Gartner estimated the conversational AI market at $14B in 2023, growing to over $40B by 2028. For a platform that captures a meaningful share of mid-market and enterprise AI agent deployments, the revenue opportunity is substantial.

---

## 3. Solution and Product

Epsilla offers an integrated stack covering the full lifecycle of enterprise AI agent deployment:

**No-Code AI Agent Builder:** A drag-and-drop interface for creating AI agents without writing code. Domain professionals (HR managers, compliance officers, customer service leads) can assemble agents by selecting knowledge sources, tools, and behavior configurations through a visual interface.

**RAG as a Service:** Epsilla manages the entire Retrieval-Augmented Generation pipeline: document ingestion, chunking, embedding generation, vector storage, retrieval, and reranking, as a managed service. Enterprise customers connect their knowledge bases and Epsilla handles the infrastructure.

**Agent and Chatbot Management:** A comprehensive dashboard for monitoring agent performance, analyzing conversation quality, identifying failure modes, and optimizing agent behavior over time.

**Scalable Infrastructure:** Multi-tenant infrastructure designed to handle enterprise scale: high query throughput, large knowledge base sizes, and concurrent users, without customers managing the underlying compute.

**Enterprise Multi-Tenancy:** Granular role-based access controls, permission management, and audit logging enable enterprises to deploy multiple agents across departments with appropriate data isolation.

**Flexible Deployment Options:** Managed SaaS (fastest time to value), on-premise installation (maximum data control), or private cloud deployment (balance of managed service and data residency). This flexibility is critical for financial services, healthcare, and government customers with strict data sovereignty requirements.

**Vertical AI Agent Solutions:** Pre-built agent templates for manufacturing, research management, inbound sales and customer support, construction, media, and financial services.

**HarnessRouter:** An API that routes AI agent requests to the best available AI agent for a given task, a meta-orchestration layer allowing enterprises to use multiple AI agents through a single API.

**ClawTrace:** An observability and optimization tool for AI agents (built on OpenClaw), providing tracing, evaluation, and cost optimization for agent deployments.

---

## 4. Business Model

Epsilla operates a multi-tier SaaS model:

- **Free tier / developer tier:** Self-service access for individual developers and small teams, serving as the primary acquisition vehicle
- **Professional SaaS:** Managed platform access with higher usage limits, additional features, and standard support, priced per seat or per agent deployment
- **Enterprise:** Annual contracts with security compliance (SOC 2), dedicated infrastructure, on-premise or private cloud deployment, and enterprise support. Contract values likely $50K-$500K annually depending on deployment scale.

The no-code interface broadens the buyer persona beyond technical AI teams to department heads and IT managers, enabling bottom-up adoption rather than requiring top-down IT procurement.

---

## 5. Traction and Milestones

Epsilla's publicly available traction signals are limited, but the product history reveals important context:

**Launch history (chronological):**
1. Epsilla - A 10x faster open source vector database (original product)
2. Epsilla - Ship production-ready AI agents on day 1 (pivot to full agent platform)
3. ClawTrace - Make Your OpenClaw Agent Better, Cheaper, and Faster (observability tooling)
4. HarnessRouter: Bring the World's Best AI Agents Into Your App, With One API (agent routing)

This iteration history shows a team aggressively adapting to market signals: from infrastructure (vector DB) to application (agent platform) to ecosystem (routing and observability). The pace of pivots is both a sign of market responsiveness and a potential concern about focus.

**Team size:** 3 founders, no listed employees. This is very lean for a company operating for 3 years. No job postings suggests either lean-by-design or difficulty hiring, which warrants discussion.

**GitHub presence:** github.com/epsilla-cloud suggests open-source activity that may be driving developer community engagement.

---

## 6. Competitive Landscape

| Competitor | Category | Epsilla Advantage |
|---|---|---|
| LangChain / LlamaIndex | Developer frameworks | Epsilla provides managed infrastructure and no-code, not just framework code |
| Flowise / Botpress | No-code agent builders | Epsilla adds enterprise-grade infrastructure, multi-tenancy, flexible deployment |
| Stack AI | No-code AI workflows | Similar no-code positioning; competitive differentiation is unclear |
| Pinecone / Weaviate | Vector databases | Epsilla provides full agent stack, not just vector storage |
| Microsoft Azure AI / Copilot Studio | Enterprise AI platform | Microsoft has distribution advantage; Epsilla can be deployed on-premise or in any cloud |
| AWS Bedrock | Managed AI platform | AWS focuses on model hosting; Epsilla focuses on agent management |
| Salesforce Einstein / ServiceNow AI | Enterprise vertical AI | Domain-specific platforms; Epsilla is horizontal |

The primary competitive challenge is that the no-code AI agent builder space has become crowded with well-funded alternatives, and the managed RAG infrastructure space is being commoditized by hyperscalers. Epsilla's most defensible position is the flexible deployment option: many enterprises (financial services, healthcare, regulated industries) cannot use a pure SaaS RAG platform and need on-premise or private cloud deployment.

---

## 7. Team Assessment

**Richard Song (Co-Founder and CEO):** Former Senior Director of Cloud Engineering at TigerGraph, where he led the team that built TigerGraph's DBaaS offering. Building a managed database platform for enterprises requires exactly the combination of cloud infrastructure expertise, enterprise sales understanding, and developer tooling instincts that Epsilla needs.

**Ricki Qin (Co-Founder):** Former Engineering Manager in the Cloud team at TigerGraph, led the Cloud Portal team. Five years in the database industry building developer tools and dashboards for data engineers.

**Eric Yang (Co-Founder):** Former Architect of TigerGraph Cloud, 10+ years in cloud infrastructure with deep expertise in system reliability and scalability. This is Epsilla's primary infrastructure architect.

The TigerGraph alumni team is a coherent, experienced unit. They have built managed database infrastructure at enterprise scale together, which means they know how to work together under pressure and have the technical skills to build what Epsilla needs. The risk is not team competence but team speed and market positioning in an extremely competitive space.

**YC partner Diana Hu** brings hardware and production systems expertise (former Apple engineer). Her background in building production systems at Apple is relevant to the infrastructure quality standards Epsilla needs to meet.

---

## 8. Technology and Moat

**Managed RAG infrastructure:** Building reliable, scalable RAG pipelines as a managed service is a genuine engineering achievement. However, this capability is becoming commoditized as hyperscalers add RAG infrastructure to their AI platforms.

**Flexible deployment architecture:** Supporting managed SaaS, on-premise, and private cloud deployment from a single codebase is architecturally complex but creates access to a market segment (regulated industries) that pure-SaaS competitors cannot serve. This is a meaningful differentiator.

**Vertical agent templates:** Pre-built agent configurations for specific industries reduce time-to-value for new customers and create a library of templates that compounds with each customer deployment.

**HarnessRouter as an integration hub:** If HarnessRouter gains adoption, it becomes the integration layer through which enterprises manage multiple AI agents, a strategic choke point that creates switching costs even if underlying models change.

---

## 9. Risks and Mitigations

**Risk 1: The AI agent platform market is intensely competitive and hyperscalers are rapidly closing the capability gap.** Microsoft, AWS, and Google are all investing heavily in managed AI agent platforms. Their distribution advantages are formidable. Mitigation: Epsilla must win on flexibility (on-premise/private cloud deployment) and vertical depth where hyperscalers compete poorly.

**Risk 2: Multiple product pivots in three years suggest difficulty in finding and holding product-market fit.** The launch history represents four distinct product positioning moves in roughly three years. Mitigation: The current all-in-one agent platform positioning is broader and more durable than any single point product.

**Risk 3: Team of 3 with no listed employees raises questions about revenue, customer engagement, and growth.** Three years post-founding with a team that has not grown beyond the three founders is an unusual signal. Mitigation: Founders should explain the deliberate lean approach and provide revenue data.

**Risk 4: LLM commoditization eliminates the RAG premium.** As foundation models improve at reasoning over long contexts, the need for RAG infrastructure may diminish. Mitigation: RAG remains essential for knowledge bases exceeding model context windows, for private data that cannot be uploaded to third-party models, and for real-time updated data.

**Risk 5: No-code agent builders are proliferating and differentiating on UX, not infrastructure.** The no-code space is a UI/UX competition. If Epsilla's infrastructure depth is not matched by superior UX, the no-code positioning may not be defensible. Mitigation: Focus on enterprise capabilities (deployment flexibility, compliance, multi-tenancy) that pure UI-focused competitors lack.

---

## 10. Investment Thesis

Epsilla's TigerGraph alumni team is building a managed AI agent platform with genuine technical depth, a flexible deployment model that serves regulated enterprises, and a broad vertical coverage strategy. The combination of no-code UX for domain professionals and enterprise-grade infrastructure for IT teams addresses both the adoption barrier and the compliance requirement that large enterprise deployments face.

The team's prior experience building managed cloud infrastructure at TigerGraph means they understand the operational challenges of running multi-tenant database and AI infrastructure at enterprise scale, a critical competency that distinguishes them from software engineers without infrastructure backgrounds.

The primary concern is competitive positioning in an extremely crowded market with well-capitalized incumbents. The multiple product iterations over three years and the small team size are the most significant due diligence flags. A direct conversation about ARR, customer count, and the rationale for not hiring more aggressively is essential before committing capital.

---

## 11. Recommendation

**Verdict: Conditional consideration. Due diligence required on revenue, customer count, and competitive differentiation strategy.**

Epsilla has a credible team with relevant infrastructure experience and a real product addressing a genuine market need. However, three years post-founding with a team of 3 and no disclosed revenue or customer data represents a meaningful information gap. Investment should be contingent on revenue data, customer reference calls, and a clear articulation of the specific market segment where Epsilla wins and why.

If traction data is strong, a seed extension or Series A check is appropriate. If traction is limited, the team should focus on a narrower vertical where the on-premise deployment flexibility and domain-specific templates create a defensible position before seeking additional capital.

---

## 10 Founder Questions

1. **What is your current ARR and customer count, and how has each grown over the past 12 months?** Three years post-founding, we need to understand the revenue trajectory and whether recent product iterations have driven meaningful commercial traction.

2. **What is the on-premise and private cloud deployment mix vs. managed SaaS?** We believe the flexible deployment option is your most defensible differentiator. Understanding what percentage of customers actually use on-premise or private cloud would validate or challenge this hypothesis.

3. **Why is the team still 3 founders with no listed employees after 3 years?** Is this a deliberate capital efficiency decision with strong margins, or has growth been slower than expected? Understanding the cash position and burn rate is important context.

4. **Which vertical has shown the strongest product-market fit?** The vertical template strategy is promising, but success requires depth in at least one vertical before breadth. Which customer clusters have the best retention, expansion, and reference quality?

5. **How do you handle the competitive threat from Microsoft Copilot Studio and Azure AI Foundry?** Microsoft's enterprise relationships and identity and security integration make them formidable in any enterprise AI category. What is your honest assessment of when and where Microsoft wins vs. Epsilla?

6. **What is HarnessRouter's adoption trajectory and monetization model?** The AI agent routing concept is interesting as a meta-layer, but we want to understand whether this is a monetizable product or a feature. How many enterprises are using it?

7. **What is your customer acquisition motion: inbound, outbound, PLG, or partner-driven?** The no-code interface suggests a product-led growth motion, but enterprise contracts require outbound sales and customer success. How are you acquiring and expanding customers today?

8. **What technical standards do your regulated industry customers require for compliance?** Understanding the specific requirements (SOC 2 Type II, HIPAA BAA, FedRAMP, GDPR data residency) and which ones Epsilla has already achieved will clarify the regulated industry opportunity.

9. **What is the relationship between Epsilla's managed platform and the open-source work on GitHub?** Is there an open-source community converting to paid customers, or is the GitHub presence primarily a visibility play?

10. **How do you think about the long-context model risk to RAG?** If models with 10M+ token context windows become cheap enough that enterprises can load entire knowledge bases into a model context, what is Epsilla's value proposition? How does the product roadmap account for this scenario?