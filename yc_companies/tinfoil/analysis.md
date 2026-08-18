# Investment Memo: Tinfoil

**Batch:** YC Spring 2025 (P25)
**Stage:** Early-stage (post-YC)
**Headquarters:** San Francisco, CA
**Analyst Date:** August 2026

---

## 1. Executive Summary

Tinfoil makes AI workloads provably private through confidential computing on NVIDIA Hopper and Blackwell GPUs. Unlike conventional privacy solutions (data processing agreements, PII redaction, on-premises deployment), Tinfoil uses hardware-enforced secure enclaves and cryptographic attestation to give users verifiable proof that their data cannot be seen by anyone -- not Tinfoil, not the cloud provider, not anyone. The founding team is exceptionally credentialed: a Cloudflare systems engineer who built Internet security protocols used by billions, and two MIT PhDs specializing in secure hardware and cryptography who worked at NVIDIA and Microsoft Research. The company draws an explicit analogy to TLS: just as TLS unlocked e-commerce by securing credit cards on the network, Tinfoil aims to unlock deeper AI adoption by securing prompts and data in the cloud.

**Verdict:** High conviction. Tinfoil is addressing a real and growing enterprise blocker with a technically differentiated solution built on top of NVIDIA's latest hardware. The team is among the strongest technical founding teams in this cohort. The key risk is market education and sales cycle -- privacy-as-a-feature must become a buying criterion before Tinfoil can grow at scale.

---

## 2. Company and Product Overview

Tinfoil offers three products:

- **Private Chat (tinfoil.sh/chat):** A consumer-facing AI chatbot ($20/month) where all data is kept end-to-end encrypted. Supports Kimi, Gemma, GLM, and other open-source models. Provides web and iOS access, document upload, web search, and speech-to-text -- all with cryptographic privacy guarantees.
- **Private Inference API:** A developer-friendly API for building AI applications where all user data stays private and Tinfoil as the inference provider cannot see any prompts. OpenAI-compatible (drop-in replacement). SDKs in multiple languages that automatically verify and enforce security measures before sending a single byte of data.
- **Tinfoil Containers:** An advanced confidential computing platform that allows companies to deploy any Docker application inside a secure enclave. Enables attested workloads and publicly verifiable privacy policies for sensitive applications. This is the enterprise product -- companies can prove to the world what code is running inside their application.

The key technical claim: We can't see and don't log your queries -- and this is verifiably true, not a contractual promise. Cryptographic attestation allows clients (and their clients) to verify the claim independently.

---

## 3. Problem

AI adoption is bottlenecked by data privacy concerns across three categories of users:

- **Enterprises with sensitive IP:** Companies cannot send proprietary code, trade secrets, or competitive strategy to OpenAI, Anthropic, or other cloud AI providers without risking data exposure.
- **Healthcare and legal professionals:** HIPAA-covered data, attorney-client privilege, and other regulated information cannot be processed by standard cloud AI systems.
- **Consumer trust:** Users who interact with AI assistants are uncomfortable with the idea that their private conversations are stored, analyzed, or used for training.

Existing solutions are inadequate: Data processing agreements (DPAs) are contractual, not technical -- they require trusting the provider's claims. PII redaction does not work for many use cases. On-premises deployment is expensive, slow, and does not scale.

---

## 4. Solution and Technology

Tinfoil's solution is built on NVIDIA's Confidential Compute mode, available on Hopper (H100) and Blackwell (B100/B200) GPUs. This hardware feature creates a trusted execution environment (TEE) where code and data are encrypted even from the GPU driver, the host OS, the hypervisor, and the cloud provider.

Tinfoil's software stack integrates:
- **Hardware attestation:** Each computation produces a cryptographic certificate proving exactly what code ran and what security properties were in effect. This certificate can be verified by anyone independently.
- **End-to-end encryption:** Data is encrypted on the client device, transmitted encrypted, and decrypted only inside the secure enclave. Not even Tinfoil's own operators can access it.
- **OpenAI-compatible API:** Drop-in replacement for existing OpenAI integrations. No code rewrites required for standard deployments.
- **Tinfoil SDKs:** Automatically verify all security properties before sending data, ensuring developers cannot accidentally break privacy guarantees.

Jules Drean (CTO) worked directly on NVIDIA's confidential compute team during his PhD, giving Tinfoil uniquely deep understanding of the hardware's capabilities and limitations.

---

## 5. Market Opportunity

The TAM is defined by the gap between potential AI users and current AI users, where the gap is caused by privacy concerns. This is large and growing:

- **Healthcare:** The US healthcare market spends $4T/year. AI adoption in healthcare is significantly constrained by HIPAA and data sensitivity concerns. Even 1% of healthcare AI spend flowing through a privacy-preserving inference layer represents a $40B+ opportunity.
- **Legal and financial services:** Law firms, investment banks, and financial advisors handle some of the most sensitive data in the economy. AI tools that can be used with privileged client data represent a massive unlock.
- **Enterprise SaaS with sensitive customer data:** Any B2B SaaS company whose AI features touch customer data that cannot leave their clients' control.
- **Government and defense:** AI for classified or sensitive government workloads.

---

## 6. Business Model and Monetization

Three revenue streams at different price points:

- **Consumer chat:** $20/month per user. High-volume, low-ACV. Primarily serves as a brand-builder and proof-of-concept for enterprise buyers.
- **Inference API:** Usage-based, priced competitively with standard inference providers. The privacy premium is built into the offering rather than charged as a surcharge.
- **Tinfoil Containers (enterprise):** Custom pricing for organizations deploying arbitrary workloads in secure enclaves. Expected ACV $50K-$500K based on comparable enterprise security products.

The long-term moat is not pricing but certification and trust: once Tinfoil is the certified privacy infrastructure for a healthcare system or financial services firm, replacement requires a lengthy re-validation process.

---

## 7. Traction and Key Metrics

- Team size: 5 (very lean)
- Founded: 2024
- YC: Spring 2025 cohort; group partner Diana Hu (former AR/VR technology lead)
- Consumer product: Live at chat.tinfoil.sh; free tier available
- Developer API: Live with SDKs and documentation
- Tinfoil Containers: Available
- GitHub: Active (github.com/tinfoilsh)
- Open job postings: 0

No public revenue figures. The company is pre-growth at this stage. The 5-person team is appropriate for a company that has shipped all three products but has not yet entered the enterprise sales phase.

---

## 8. Team

**Tanya Verma (Co-Founder):** Systems engineer at Cloudflare, where she built Internet security protocols used by billions and contributed to the Workers AI platform. Degree from UIUC in computer science. The combination of Internet-scale security protocol engineering and AI infrastructure experience is exactly the right background for this product.

**Jules Drean (Co-Founder):** PhD from MIT in secure hardware and confidential computing. Worked at Microsoft Research and NVIDIA on the specific technologies underlying Tinfoil. Built secure enclaves from the ground up during his PhD and studied microarchitectural attacks against them. Also worked on FHE and MPC deployments in trusted hardware. Arguably one of the world's leading experts on NVIDIA's confidential compute technology.

**Sacha Servan-Schreiber (Co-Founder):** PhD from MIT in cryptography. Research in advanced cryptographic primitives. Complementary to Jules hardware-side expertise.

This is an exceptionally strong founding team for a security/privacy infrastructure company. The combination of Internet-scale systems engineering (Cloudflare), deep hardware security (NVIDIA confidential compute), and cryptography theory (MIT) is rare and directly relevant to what Tinfoil is building.

---

## 9. Competitive Landscape

**Conventional cloud AI providers (OpenAI, Anthropic, Google):** These are the reference alternatives. They offer DPAs and security certifications but no cryptographic proof. Tinfoil's differentiation is verifiability, not just contractual assurance.

**On-premises AI deployment:** Ollama, local LLM deployment. Provides true privacy but requires hardware investment and limits model quality/scale. Tinfoil offers cloud-scale models with on-prem privacy guarantees.

**Other confidential computing platforms:** Anjuna Security, Edgeless Systems (Constellation), Fortanix. These are general confidential computing platforms not specifically optimized for AI inference on NVIDIA hardware. Tinfoil's NVIDIA-specific expertise and inference focus is a differentiation.

**Opaque Systems, Blindsight:** Focused on analytics and ML training rather than inference. Different use case.

Tinfoil's moat is a combination of technical depth (Jules NVIDIA confidential compute expertise), first-mover advantage in verifiable private inference, and the trust built through the consumer chatbot (a live proof-of-concept that anyone can verify).

---

## 10. Key Risks and Mitigations

**Market education (High):** Most enterprise buyers do not yet know what attestation means or why cryptographic proof is superior to a DPA. Tinfoil must sell the concept before selling the product. Mitigation: The consumer chatbot creates a tangible demonstration; regulatory pressure (HIPAA enforcement, EU AI Act) is pushing buyers toward verifiable privacy.

**Regulatory tailwind uncertainty (Medium):** If regulators accept DPAs as sufficient for AI data processing, the urgency for cryptographic proof weakens. Mitigation: Privacy regulations are tightening globally; the trend is toward stronger requirements, not weaker.

**NVIDIA hardware dependency (Medium):** The product requires NVIDIA Hopper or Blackwell GPUs. If AMD or Intel gains significant GPU market share and does not implement equivalent confidential compute, Tinfoil's hardware support narrows. Mitigation: NVIDIA has dominant GPU market share in AI inference today; expanding support to Intel TDX is feasible as a secondary platform.

**Team size for enterprise sales (Medium):** 5 people cannot run a full enterprise sales motion and continue product development simultaneously. The company will need to hire enterprise sales leadership soon. Mitigation: YC network and technical credibility provide early access to decision-makers.

**Performance overhead (Low):** Confidential computing has some performance overhead vs. standard compute. Tinfoil claims negligible performance impact using NVIDIA hardware-accelerated confidential compute.

---

## 11. Investment Verdict

Tinfoil is a high-conviction investment at this stage. The problem is real and growing (enterprise AI adoption blocked by data privacy concerns), the solution is technically differentiated and verifiably correct (not just contractually correct), and the team is among the strongest technical founding teams in the YC Spring 2025 cohort. The TLS analogy is accurate and inspiring: TLS enabled e-commerce not by being marginally better than the alternative but by changing the nature of the trust guarantee. Tinfoil aims to do the same for AI.

The near-term investor priority should be enterprise pipeline development. The consumer chatbot and developer API are live proof-of-concepts; the company needs to convert that technical credibility into enterprise Tinfoil Containers contracts in healthcare, legal, or financial services.

**Conditions for strong investment:** Two or more signed enterprise Tinfoil Containers pilots; demonstrated sub-5% performance overhead vs. standard inference on standard benchmarks; initial engagement with healthcare or legal vertical buyer.

---

## 10 Founder Questions

1. **Enterprise pipeline:** Do you have any enterprise Tinfoil Containers contracts or active pilots today? What is the typical buyer profile, and what does the sales cycle look like?

2. **Verification UX:** How does a customer actually verify your privacy claims? Walk me through the technical steps an enterprise buyer or their security team would take to independently verify that their data is protected.

3. **NVIDIA relationship:** What is your current relationship with NVIDIA? Given Jules prior employment there, are you engaged with NVIDIA's confidential compute product team? Is there a partnership or reseller arrangement?

4. **Performance benchmarks:** What is the actual inference throughput overhead of running on NVIDIA confidential compute vs. standard compute for standard benchmark models? Do you have public data?

5. **Regulatory engagement:** Have you engaged with HIPAA compliance officers, FTC, or EU data protection authorities about whether Tinfoil's attestation model satisfies their requirements for AI data processing?

6. **Model support:** Which models are currently supported on your inference API? What is your roadmap for adding new models?

7. **Containers product go-to-market:** For Tinfoil Containers, which specific use cases are you prioritizing first, and why? What is the onboarding experience for a company deploying their Docker application in your enclaves?

8. **Consumer to enterprise conversion:** Are any of your consumer chatbot users ($20/month) becoming enterprise buyers? What is the conversion path from individual user to enterprise contract?

9. **AMD and Intel support:** Is there a roadmap for supporting AMD's SEV-SNP or Intel TDX for confidential compute, in addition to NVIDIA's implementation?

10. **Funding and milestones:** What does your current runway look like, and what specific milestones -- technical and commercial -- will you hit before your Series A?
