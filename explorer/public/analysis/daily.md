# Investment Memo: Daily

**Batch:** YC W16 | **Stage:** Growth / Series C+ | **Location:** San Francisco, CA | **Date:** August 2026

---

## 1. Executive Summary

Daily is a real-time voice, video, and AI infrastructure company that has evolved from a WebRTC platform (founded as Pluot in 2016) into the primary infrastructure layer and open-source tooling for conversational AI agents. The company is the team behind Pipecat -- the leading open-source framework for building real-time voice and multimodal AI agents -- and offers Pipecat Cloud and Daily Infrastructure as its commercial products. With 126 employees, $40M+ in raised capital, ten years of WebRTC infrastructure expertise, enterprise HIPAA and compliance certifications, and a rapidly growing open-source developer community around Pipecat, Daily is uniquely positioned at the intersection of real-time communications infrastructure and the AI agent wave. This is a category-defining infrastructure bet with strong developer love and network effects.

**Recommendation: High priority for Growth stage evaluation. Pipecat open-source community and infrastructure moat represent a durable competitive position.**

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Daily (formerly Pluot Communications) |
| Website | https://daily.co |
| Founded | 2016 |
| Team Size | 126 |
| YC Batch | Winter 2016 |
| Location | San Francisco, CA |
| Industries | Developer Tools, Open Source, AI, AI Assistant |
| Notable Funding | $40M (November 2021, TechCrunch) |

Daily provides WebRTC-based real-time voice and video infrastructure and, through its Pipecat open-source framework, a vendor-neutral orchestration layer for building conversational AI agents. The company serves both traditional human-to-human video call use cases and the rapidly growing AI agent real-time communication market.

---

## 3. Problem

Building production-grade real-time voice and video experiences -- and increasingly, real-time AI agent experiences -- is extraordinarily difficult:

1. **WebRTC is complex:** The WebRTC protocol stack involves codecs, STUN/TURN, ICE negotiation, media servers, and signaling -- a multi-year implementation effort for any engineering team attempting to build from scratch.

2. **Global infrastructure is expensive to operate:** Ultra-low-latency real-time communication requires a globally distributed network of media servers with intelligent routing. This is a capital-intensive infrastructure problem most product teams cannot solve independently.

3. **AI agent voice experiences have new real-time requirements:** Conversational AI agents require sub-200ms response latency to feel natural. Standard cloud infrastructure (HTTP APIs, batch processing) cannot achieve this. Voice AI needs specialized WebRTC transport, audio pipeline management, turn-taking logic, and interruption handling.

4. **Framework fragmentation:** Before Pipecat, developers building voice AI agents had to assemble components from multiple vendors (STT, LLM, TTS, transport) with no standard orchestration layer, leading to duplicated engineering effort and brittle integrations.

5. **Compliance in regulated industries:** Healthcare, financial services, and government applications require end-to-end encryption, HIPAA compliance, and data residency controls -- difficult to achieve without purpose-built infrastructure.

---

## 4. Solution and Product

Daily's product portfolio spans three interconnected layers:

**Pipecat (Open Source Framework):**
A vendor-neutral, open-source Python framework for building real-time voice and multimodal AI agents. Pipecat abstracts the complexity of assembling STT to LLM to TTS pipelines, handles turn-taking and interruption, manages audio transport, and integrates with dozens of AI providers (Anthropic, OpenAI, ElevenLabs, Deepgram, etc.). The framework is 100% open source with an active GitHub community and is rapidly becoming the standard toolkit for voice AI developers.

Key Pipecat capabilities:
- Multi-provider AI integration (any STT, LLM, TTS provider)
- Real-time audio pipeline management
- Turn-taking, interruption, and barge-in handling
- Multimodal support (voice + vision)
- WebRTC transport via Daily infrastructure

**Pipecat Cloud:**
A managed cloud service for deploying Pipecat-built AI agents at scale. Pipecat Cloud handles infrastructure provisioning, scaling, and session management -- the AWS for voice AI agents.

**Daily Infrastructure (WebRTC):**
The underlying global mesh network for real-time voice and video transport. Daily's infrastructure handles:
- Ultra-low latency WebRTC sessions (optimized connection establishment and routing)
- Multi-cloud architecture with geographic redundancy
- End-to-end encryption
- HIPAA BAA compliance (signed)
- EU-US Data Privacy Framework adherence
- Support for human-to-human video calls alongside AI agent sessions

**Enterprise Capabilities:**
- True end-to-end encryption
- HIPAA Business Associate Agreements
- EU-US Data Privacy Framework compliance
- SLA-backed uptime guarantees
- Documented performance advantages vs. Agora in real-world network tests

---

## 5. Technology and Differentiation

Daily's technical moats are layered:

**Infrastructure Moat:**
Ten years of WebRTC infrastructure operation is not easily replicated. Daily's team includes authors of WebRTC standards, video technology pioneers, and engineers with deep experience in codecs, realtime networking, and infrastructure. Membership in the W3C WebRTC Working Group provides influence over the future direction of the standard itself.

**Open Source Community Moat (Pipecat):**
Pipecat is vendor-neutral -- it works with any AI provider -- making it the natural standard for voice AI developers who do not want to be locked into a single AI vendor's real-time offering. This mirrors how React became the standard UI framework. A strong open-source standard creates:
- Community contribution reducing R and D costs
- Ecosystem of integrations and plugins
- Developer mindshare and talent affinity
- Upsell path to Pipecat Cloud (managed hosting)

**Standards Contribution:**
Active contributions to Mediasoup and GStreamer -- two critical open-source media infrastructure projects -- create positive reciprocal relationships with the broader WebRTC and media processing communities.

**The WebRTC plus AI combination:**
Most AI infrastructure companies (LangChain, LlamaIndex) focus on LLM orchestration for text/API use cases. Daily is uniquely focused on real-time audio/video -- a harder technical problem with higher barriers to entry.

---

## 6. Market Opportunity

- **WebRTC / Real-Time Communications infrastructure market:** $8B in 2024, growing at 15%+ CAGR
- **AI agent infrastructure market:** Emerging, estimated $2-5B by 2027 (voice AI infrastructure specifically)
- **Voice AI application market:** $5B in 2024, growing at 35%+ CAGR (customer service bots, AI assistants, tutoring, healthcare)
- **Developer Tools / Infrastructure market:** $25B+ with strong multiple expansion for open-source-led companies

The more interesting market framing: every enterprise deploying conversational AI agents -- call center AI, healthcare virtual assistants, sales dialers, educational tutors -- needs real-time voice infrastructure. Daily is positioning to be the picks-and-shovels provider for the entire voice AI agent economy.

---

## 7. Business Model

Daily operates a multi-tier commercial model:

**Usage-based infrastructure pricing:**
- Per-minute pricing for Daily WebRTC sessions (AI agent + human-to-human)
- Volume discounts for enterprise customers

**Pipecat Cloud (managed hosting):**
- Subscription or usage-based pricing for hosted Pipecat agent deployment
- Infrastructure managed by Daily; developers ship application logic only

**Enterprise contracts:**
- Custom pricing for dedicated infrastructure, HIPAA compliance, SLA guarantees, and premium support
- Higher ACV with MSA/BAA agreements for regulated industries

The open-source Pipecat framework serves as the primary developer acquisition channel -- dramatically reducing CAC for Pipecat Cloud and Daily Infrastructure. This is the classic open-source infrastructure company playbook (MongoDB, Elastic, HashiCorp).

---

## 8. Traction and Milestones

- Founded 2016 as Pluot Communications; pivoted and rebranded to Daily
- YC Winter 2016 cohort
- $40M raised (TechCrunch, November 2021)
- 126 employees -- significant operational scale
- Launched Pipecat open-source framework with active community as of 2026
- W3C WebRTC Working Group member
- Active contributions to Mediasoup and GStreamer
- HIPAA BAA capability in production
- EU-US Data Privacy Framework compliance
- Documented performance advantages versus Agora in real-world network tests

The pivot from general-purpose video conferencing (competing with Zoom, Twilio Video, Agora) to AI agent infrastructure is strategically sharp -- it moves Daily from a crowded commodity market into a differentiated infrastructure position at the exact moment voice AI is taking off.

---

## 9. Team

**Kwindla Hultman Kramer -- Founder/CEO**
Built Daily from a video conferencing startup into an AI infrastructure platform over ten years. Led the strategic pivot from general WebRTC infrastructure to AI-specific voice infrastructure -- a decision that required conviction ahead of the market. Long-tenured founder with deep technical and go-to-market credibility in the real-time communications space.

**Extended Team:**
Daily's 126-person team includes stated expertise in WebRTC standards authorship, video technology, codec engineering, and real-time networking -- a rare concentration of real-time communications infrastructure talent.

**Assessment:** A single technical founder who has navigated a ten-year company journey including a major strategic pivot is a strong signal of founder quality and resilience. The team composition (WebRTC standards authors, codec engineers) represents a meaningful talent moat that is difficult to replicate quickly.

---

## 10. Competitive Landscape

| Competitor | Focus | Notes |
|---|---|---|
| Twilio | Communications APIs | Enterprise incumbent, legacy architecture |
| Agora | Real-time communications | Asia-centric, Daily claims performance advantage |
| Livekit | Real-time comms + AI | Direct competitor in voice AI infrastructure |
| Vonage (Ericsson) | Communications APIs | Enterprise-focused, slower AI adoption |
| Amazon Chime SDK | WebRTC infrastructure | AWS lock-in; enterprise distribution advantage |
| ElevenLabs | Voice AI (TTS/agents) | Partner/competitor in voice AI stack |
| Retell AI | Voice AI agents | Application layer, not infrastructure |

LiveKit is Daily's most direct competitor in the AI-native real-time communications space. The key differentiator is Pipecat's open-source community versus LiveKit's more proprietary stack, and Daily's decade-long infrastructure expertise versus LiveKit's more recent entry.

---

## 11. Risks and Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| LiveKit or other AI-native infrastructure players capture the Pipecat community | High | Open-source community momentum, vendor neutrality, Daily's infrastructure track record |
| AWS/GCP/Azure build native voice AI agent infrastructure | High | Developer community loyalty, HIPAA/compliance specialization, WebRTC expertise depth |
| Pipecat open source does not convert to Pipecat Cloud revenue | Medium | Monitor open-source to commercial conversion rate; enterprise compliance drives paid tier |
| General-purpose WebRTC market commoditization | Medium | AI agent specialization as the growth vector; infrastructure pricing pressure is manageable |
| Founder concentration risk (single founding team) | Low | 126-person team with deep domain expertise; knowledge base distributed |
| AI agent voice quality expectations rising faster than infrastructure can support | Low | Core infrastructure expertise is precisely about keeping up with real-time performance requirements |

---

## 10 Founder Questions

1. **Pipecat traction metrics:** What is the Pipecat GitHub star count, weekly downloads, and active contributor count? How many production voice AI applications are running on Pipecat today, and what is the estimated aggregate session volume?

2. **Pipecat Cloud conversion:** What percentage of Pipecat open-source users convert to Pipecat Cloud customers? What are the primary conversion drivers -- HIPAA compliance, scale, or managed infrastructure convenience?

3. **Revenue composition and growth:** What is current ARR, and how is it split between Daily WebRTC infrastructure, Pipecat Cloud, and enterprise contracts? What is the YoY growth rate, and how has the mix shifted since the AI agent pivot?

4. **AI vs. human session mix:** What percentage of Daily's infrastructure revenue comes from AI agent sessions versus human-to-human video call sessions? How does ACV differ between these customer types?

5. **LiveKit competitive dynamics:** In head-to-head developer evaluations, what are the top three reasons developers choose Pipecat/Daily over LiveKit? Where does Daily lose?

6. **Pipecat governance model:** Is Pipecat governed as a fully community-governed open-source project, or does Daily retain primary control? How does the governance model affect enterprise adoption and community trust?

7. **HIPAA healthcare pipeline:** How large is Daily's healthcare customer pipeline, and what is the typical deal structure and ACV for HIPAA-compliant voice AI agent deployments?

8. **Unit economics:** What is the cost of delivering one minute of Daily WebRTC infrastructure (AI agent session) versus what you charge? How does the margin compare to human-to-human sessions, and how do margins evolve with session volume?

9. **Platform roadmap:** Is Daily planning to build application-layer features (agent templates, no-code builders, analytics) on top of Pipecat, or is the strategy to remain pure infrastructure and let the ecosystem build on top?

10. **Fundraising plans:** With $40M raised in 2021 and 126 employees, what is the current runway and burn rate? Are you planning a Series C, and what milestones define the fundraising trigger? Is the path to profitability visible?
