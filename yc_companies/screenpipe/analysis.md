# Investment Memo: screenpipe

**Batch:** S26 (Summer 2026)
**Date of Analysis:** August 2026
**Analyst:** Senior VC Analyst
**Recommendation:** BUY

---

## 1. Executive Summary

screenpipe is a local-first, open-source platform that continuously captures a user's screen and audio, transforming everything they have seen, said, or heard into a searchable AI memory layer and agent context store. Founded in 2024 by Louis Beaumont and entering YC S26, the company sits at the intersection of two powerful macro trends: the explosion of personal AI agents that need persistent user context, and growing enterprise demand for privacy-preserving productivity infrastructure. The product runs on macOS, Windows, and Linux; stores data locally by default; and exposes a developer API that positions screenpipe as infrastructure rather than just an application. The open-source strategy (GitHub presence, Claude MCP integration, Ollama compatibility) drives developer adoption that converts to enterprise deals. The founder's profile -- survived leukemia at 13, French intelligence background, turned down early-stage OpenAI, Cursor, and Mercor -- signals extraordinary resilience and pattern recognition. The category is about to be validated at scale by Microsoft Recall, making now the right moment to back the open-source, privacy-preserving alternative.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | screenpipe |
| Website | https://screenpipe.com |
| GitHub | https://github.com/screenpipe |
| YC Batch | S26 (Summer 2026) |
| Founded | 2024 |
| HQ | San Francisco, CA |
| Team Size | 2 |
| YC Partner | Gustaf Alstromer |
| Tagline | AI powered by everything you've seen, said or heard |

screenpipe records and learns how users work, turning that data into searchable memory, documents, and AI agents. Data is stored on the user's device or where their team chooses. The platform is open-source and cross-platform (macOS, Windows, Linux).

---

## 3. Problem and Market Opportunity

**The Problem**

AI assistants are powerful but amnesiac. Every session with ChatGPT, Claude, or Cursor starts from a blank slate. Users spend enormous cognitive energy re-establishing context -- explaining their codebase, their workflow, their decisions -- before getting to actual work. This context re-establishment tax grows worse as AI becomes more embedded in daily work.

For enterprises, this is compounded: knowledge about how work actually happens (what was discussed in that meeting, what the screen showed when the bug appeared, what the customer said on the call) lives in no structured system. It evaporates.

Existing solutions fall short:
- Cloud-based screen recorders (Rewind) send sensitive data to third-party servers -- unacceptable for enterprise, healthcare, and legal
- Meeting note tools (Otter.ai, Fireflies) capture only meetings, not the full work context
- Traditional search indexes documents but not lived work experience
- AI context systems have no access to what actually happened on the user's screen

**Market Opportunity**

Addressable markets converge here:
- AI productivity tools: $50B+ and growing
- Enterprise knowledge management: $30B+ (Atlassian, Notion, Confluence)
- Meeting intelligence: $3B+ (Otter.ai, Fireflies, Gong)
- Healthcare AI documentation: $5B+ (ambient clinical intelligence)
- Developer tools with AI context: rapidly expanding

If screenpipe establishes itself as the AI context layer that all agents plug into, the TAM is not a single vertical -- it is foundational infrastructure capturing value across every category where AI agents operate.

---

## 4. Product and Technology

**Core Platform**

screenpipe runs as a background service on any device, continuously capturing:
- Screen content (via OCR and visual processing)
- Audio (microphone and system audio)
- App context and metadata

All capture, OCR, search, and transcription run locally by default. The result is a timestamped, queryable database of everything the user has seen, said, and heard -- accessible via a local REST API at localhost:3030.

**Key Technical Capabilities**
- 24/7 continuous capture with configurable exclusion rules (apps, windows, URLs, sensitive field redaction)
- Local OCR and audio transcription using Whisper large-v3 (95%+ accuracy for English)
- Speaker diarization -- identify who said what in meetings
- AI-powered search across screen, audio, and app context combined
- Scheduled agents that trigger on events in the captured history
- Multi-backend AI support: local (Ollama with Llama, Mistral, Qwen) and cloud (Claude, GPT-4o)
- Claude MCP integration: Claude Desktop can search screen history directly

**Developer Infrastructure**

screenpipe exposes a documented local REST API with an SDK, enabling developers to build AI applications with rich desktop context. Integration examples include Claude MCP server, Obsidian, HubSpot, and Slack.

**Privacy Architecture**

In local-only mode, no data leaves the device. This makes screenpipe viable for healthcare (HIPAA-compatible), legal (attorney-client privilege considerations), and enterprise environments with strict data residency requirements. The open-source core allows IT and security teams to audit before enterprise deployment.

---

## 5. Business Model and Go-to-Market

**Revenue Model**

Classic open-source SaaS progression:
- Free tier: local-only, open-source, individual use
- Pro: cloud AI integrations, advanced search, enhanced agents
- Team and Enterprise: device management, MDM rollout, identity, admin policies, audit trails, storage management

**GTM Strategy**

The open-source strategy enables a bottom-up motion:
1. Developer adoption via GitHub -- CLI-first, API-exposed, community-driven
2. Individual professional adoption via productivity use cases (meeting notes, recall, ADHD workflow support)
3. Bottom-up enterprise expansion via team deployments
4. Healthcare vertical via HIPAA-compatible local-only mode

Integration with Claude MCP and Ollama positions screenpipe in the AI developer ecosystem -- wherever new AI tools emerge, screenpipe is positioned as the context provider that gives those tools memory.

---

## 6. Traction and Validation

Available signals at S26 stage:
- GitHub repository with open-source codebase (community adoption measurable via stars, forks, contributors, weekly downloads)
- Product integration with Claude MCP, Obsidian, HubSpot, Slack -- enterprise workflow tools
- Multiple published use cases: healthcare, meeting notes, developer tooling, ADHD support, local AI assistant
- Cross-platform delivery: macOS, Windows, Linux -- maximally broad accessibility
- YC S26 acceptance with Gustaf Alstromer as partner (former head of growth at Airbnb, highly relevant network for B2B SaaS)

The absence of disclosed revenue metrics is typical at this stage. For an open-source distribution model, GitHub metrics (stars, forks, contributors) are the leading signal of product-market fit and eventual enterprise pipeline.

---

## 7. Team Assessment

**Louis Beaumont (Founder)**
- "Previously French CIA" -- intelligence services background implies operating under adversarial conditions, handling sensitive data securely, and systems thinking at a high level of consequence
- Turned down offers from OpenAI, Cursor, and Mercor in their early days -- extraordinary pattern recognition for identifying category-defining companies before they were obvious
- Built a five-figure video game bots business at age 14 -- early technical entrepreneurship and monetisation instinct
- Survived leukemia at age 13 -- exceptional resilience under existential pressure

**Assessment:** Louis is a genuinely unusual founder. The intelligence background is directly relevant: screenpipe is fundamentally about capture, storage, retrieval, and analysis of operational data -- precisely the domain intelligence services operate in. The ability to identify OpenAI, Cursor, and Mercor as winners before they were obvious demonstrates exceptional market judgment. Gustaf Alstromer (YC partner, former Airbnb growth) brings a strong enterprise GTM network that partially compensates for the solo-founder configuration.

**Team Risk:** The company lists 2 team members but appears to be led by a single founder. Building cross-platform infrastructure software with enterprise aspirations requires a multi-person team. This is the primary execution risk and the key hire to monitor.

---

## 8. Competitive Landscape

| Competitor | Key Differentiator | Weakness vs. screenpipe |
|---|---|---|
| Rewind AI / Limitless | First-mover in personal AI recall | Closed-source, privacy concerns, macOS-only initially |
| Otter.ai | Meeting transcription | Meeting-only, not full desktop context |
| Fireflies.ai | Meeting intelligence and CRM integration | Meeting-only, no screen capture |
| Microsoft Recall | OS-level integration on Windows | Windows-only, open-source auditability unavailable |
| Notion / Confluence | Knowledge management | Document-centric, not work-context-centric |
| Generic voice AI (Otter, Fathom) | Meeting note focus | Single-modality, no screen context |

**Critical Competitive Threat -- Microsoft Recall:** Microsoft has announced Windows Recall, an AI-powered activity history built into Windows. This is an existential threat for the Windows consumer market segment. screenpipe mitigations: (1) cross-platform -- macOS and Linux where Recall does not exist, (2) open-source auditability that enterprise IT requires, (3) agent infrastructure beyond simple recall, (4) enterprise management and MDM capabilities Microsoft cannot yet match for heterogeneous environments.

**screenpipe's Moat:** Open-source community trust, developer API ecosystem, local-first privacy architecture, cross-platform coverage, and agent infrastructure rather than simple recall create a differentiated position.

---

## 9. Risks and Mitigations

**Microsoft Recall Competition**
Microsoft's OS-level integration is a structural advantage on Windows. If Recall becomes comprehensive and privacy-compliant, screenpipe's Windows consumer market erodes.
Mitigation: Focus on cross-platform (macOS, Linux), enterprise (requires auditability and admin controls), and developer ecosystem (API, SDK, MCP integration). Become the context provider that multiple AI systems pull from, not just an end-user recall tool.

**Privacy and Trust**
A tool that captures everything a user does requires extraordinary trust. Any data breach or misuse would be catastrophic for the brand.
Mitigation: Local-first default architecture means no company-level data breach is possible for most users. Open-source core allows independent audit. Configurable exclusion rules give users control over what is captured.

**Single-Founder Execution Risk**
Building cross-platform infrastructure software with enterprise aspirations is a multi-person endeavour.
Mitigation: YC network and Gustaf Alstromer's connections help with recruiting. Open-source community can contribute to the platform. Co-founder or strong early technical hire is a key near-term milestone.

**AI Model Commoditisation**
As frontier AI models develop better native memory, the perceived need for a separate context layer may diminish.
Mitigation: The problem is not model memory -- it is desktop and work context capture. Models cannot natively capture screen content and audio from the operating system. screenpipe solves the capture and structuring problem that model providers cannot solve.

**Enterprise Sales Complexity**
Bottom-up open-source to enterprise is a proven but difficult GTM motion.
Mitigation: Healthcare, legal, and regulated enterprise use cases have strong pull from privacy compliance needs. Gustaf Alstromer brings enterprise GTM expertise from Airbnb's B2B expansion.

---

## 10. Financial Outlook and Valuation Considerations

**Stage:** Early / YC seed (S26)
**Expected Raise:** $2-5M seed round
**Revenue:** Pre-disclosed; open-source with freemium model

**Revenue Trajectory**
- Near-term: Individual Pro subscriptions ($10-20/month); team plans ($50-100/user/month)
- Medium-term: Enterprise contracts ($50K-$500K/year) via healthcare, legal, financial services
- Long-term: API platform revenue as AI agent context infrastructure layer

**Comparable Valuations**
- Rewind AI raised at approximately $350M valuation before product pivots
- Otter.ai: private, estimated $500M+ valuation
- For open-source infrastructure at seed: $10-20M post-money is typical

**Seed Valuation:** $10-20M post-money reasonable; premium warranted if GitHub traction and early enterprise POCs are strong.

---

## 11. Investment Recommendation

**Verdict: BUY**

screenpipe is building a genuinely novel category at an ideal moment. Open-source community trust, local-first privacy architecture, cross-platform coverage, and developer API infrastructure create a differentiated position in a market that Microsoft Recall is about to validate for the mainstream. The risks are real -- Microsoft competition, single-founder execution, enterprise GTM complexity -- but the positioning as privacy-preserving open-source infrastructure addresses each structurally.

The founder is unusually resilient with strong pattern recognition. Gustaf Alstromer as YC partner is an excellent fit. The key milestones to watch are GitHub traction, first enterprise contract (especially healthcare), and co-founder or CTO hire.

Recommended action: $250K-$500K allocation in seed round. Monitor GitHub stars and weekly active users, first enterprise contract, and team hire as investment de-risking milestones.

---

## 10 Questions for Founders

1. **Microsoft Recall Response:** Microsoft Recall is embedding similar functionality at the OS level on Windows. What is your specific response to this threat, and which customer segments are definitionally protected from Recall competition?

2. **GitHub Traction:** What are your current GitHub stars, active contributors, and weekly downloads? What is the growth trajectory over the last 6 months, and what has been the primary driver of any acceleration?

3. **Enterprise Pipeline:** Do you have any paying enterprise customers or active pilots? Which verticals are showing the strongest inbound pull, and what are the typical deal sizes and decision-maker titles?

4. **Healthcare Go-to-Market:** The HIPAA-compatible positioning is compelling. Have you engaged any hospital systems, clinical practices, or healthcare IT departments? What does the sales cycle look like and who is the economic buyer?

5. **Agent Infrastructure Vision:** You describe screenpipe as infrastructure for AI agents, not just a recall tool. What does the agent marketplace or platform layer look like in 2 years, and what is the revenue model for that layer?

6. **Privacy Incident Response:** If a security researcher found a vulnerability that could expose captured screen content, what is your incident response plan and how does your local-first architecture limit the blast radius versus a cloud-first alternative?

7. **Co-Founder and Team Plans:** You are currently a 2-person team. What is your hiring plan for the next 12 months, and are you actively seeking a co-founder or technical lead? What profile are you looking for?

8. **Open-Source vs. Revenue Tension:** How do you manage the tension between maximising open-source adoption (free, fully featured) and driving revenue to the enterprise tier? Where exactly is the paywall, and does it convert effectively?

9. **Retention and Engagement:** For individual users who install screenpipe, what is your D30 and D90 retention? What is the most common reason users churn after installation, and how are you addressing those failure modes?

10. **AI Model Dependency:** Your platform integrates with Claude, GPT-4o, and Ollama. If a major AI provider changes their API terms or pricing materially, how does that affect your product and unit economics?
