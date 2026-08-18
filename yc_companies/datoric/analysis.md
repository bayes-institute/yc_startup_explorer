# Investment Memo: Datoric

**Batch:** YC S26 | **Stage:** Pre-Seed / Seed | **Status:** Active
**Sector:** AI Training Data / Data Infrastructure
**Location:** San Francisco, CA | **Date of Analysis:** August 2026

---

## 1. Executive Summary

Datoric is an S26 YC company building security-first, licensed multimodal training data for frontier AI -- specifically targeting voice AI, robotics, physical AI, computer-use agents, and gaming AI. The company manages the full data collection lifecycle: contributor recruitment, task design, secure collection, quality control, rights management, and delivery. Founded in 2025 by two young founders (UChicago and NYU backgrounds), Datoric has a clear and differentiated thesis: training data quality and provenance are becoming the bottleneck for frontier model development, and the market lacks a specialized, security-first provider for multimodal modalities. The company product portfolio is already structured (computer-use traces, physical AI data, voice, gaming), and its 250,000-trace computer-use dataset is available today. The bet is on exceptional founders and a well-timed entry into a market that is heating up rapidly.

**Verdict:** Strong Interest. The thesis is timely and well-articulated. The founders are unconventional in a compelling way. The core risk is execution at scale and market education. Recommend a seed position at standard YC terms or near.

---

## 2. Company Overview

| Attribute | Detail |
|---|---|
| Founded | 2025 |
| YC Batch | Summer 2026 (S26) |
| Team Size | 2 |
| Website | datoric.com |
| YC Partner | Harshita Arora |
| Job Postings | 0 |
| Launch | Trustworthy data for the next generation of models |
| Available Dataset | Computer-Use Traces (250,000 traces) |

Datoric is among the most recent YC companies on this list -- S26 batch, founded in 2025. The company is two people (Nikhil Reddy, CEO; Jeffrey Lin, CTO) building the infrastructure and contributor networks to generate human-labeled, privacy-compliant, rights-cleared multimodal training data for frontier AI teams. The product is already structured across four modalities: computer-use agents, physical AI/robotics, voice AI, and gaming AI. The positioning -- security-first, provenance first, licensed at the source -- is a direct response to the litigation and regulatory scrutiny surrounding AI training data in 2024-2026.

---

## 3. Problem & Market Opportunity

**The Problem:** Frontier AI developers building computer-use agents, voice systems, robotics controllers, and world models face a critical data bottleneck. The specific data they need -- human demonstrations of GUI interactions, egocentric manipulation video, multilingual speech with structured transcripts, action-conditioned gameplay -- either does not exist in sufficient quantity, quality, or legal clearness. Publicly scraped data carries legal risk (copyright, consent), and internal collection efforts are slow and expensive to scale. Meanwhile, compliance and procurement requirements around AI training data are intensifying, with enterprise buyers and regulators demanding provenance records and consent documentation.

**The Opportunity:** The market for specialized AI training data is large and growing. Scale AI ($14B valuation), Appen, and Surge AI demonstrate the commercial viability of the data labeling and collection space. The modalities Datoric targets -- multimodal demonstrations for agentic AI, robotics, and physical AI -- are newer, more specialized, and less well-served by existing providers.

**Market Size:** AI training data services market: approximately $3-5B in 2025, growing to $10-15B by 2030. Physical AI and robotics training data is nascent but accelerating as humanoid robots and autonomous systems proliferate.

**Tailwinds:** Humanoid robotics (Figure, 1X, Boston Dynamics) and physical AI are major capital recipients, all requiring training data; computer-use agents (Anthropic Computer Use, OpenAI Operator, Google Project Mariner) are rapidly maturing; regulatory pressure on AI training data provenance (EU AI Act) creates structural demand for rights-cleared data.

---

## 4. Product & Solution

Datoric product architecture is modality-specific, which is a key design choice:

**Four Data Modalities:**
1. **Computer-Use Agent Data:** GUI trajectory data with screen recordings, timestamped UI action logs, structured context (DOM/accessibility tree snapshots), and outcome labels. Currently offers 250,000 traces.
2. **Physical AI / Robotics Data:** Egocentric video and multimodal human-manipulation datasets for physical AI and VLA (vision-language-action) model training, with calibration checks and QA.
3. **Voice AI Data:** Multilingual speech and synchronized audio-video datasets for TTS, ASR, and voice agent training, including interaction labels and QA.
4. **Gaming AI Data:** Action-conditioned gameplay data for world model and game-playing agent training, with synchronized video, inputs, game state, events, and rewards.

**Collection Infrastructure Design:** Separate applications and sites per modality (prevents contributor pool contamination); private customer workspaces (no public task listings or contributor APIs); consent and licensing established before collection begins (not retroactively); quality built into the collection workflow (pre-qualification, pilot before scale, per-sample provenance records).

**VidWork-Bench:** Datoric has published original research evaluating frontier video models on workplace task understanding -- a credibility signal that the team operates at a research level, not just as a data broker.

---

## 5. Business Model & Monetization

**Primary Revenue Model:** Project-based engagements with AI developers and enterprises.

- **Custom Dataset Programs:** Buyers specify modality, task types, coverage dimensions, and acceptance criteria; Datoric designs and executes the collection program; delivery includes provenance and license records. Typical ACV likely $50K-$500K per program.
- **Catalog Datasets:** Available datasets (e.g., 250K computer-use traces) sold with tiered access -- research vs. commercial licensing.
- **Pilot-to-Scale Model:** Sample validation before full program commitment reduces buyer risk and creates a natural funnel.

**Gross Margin Profile:** Data collection services carry lower gross margins than pure software (estimated 40-60%), but the proprietary infrastructure, quality systems, and rights management layer create value that justifies a premium over commodity annotation services.

---

## 6. Competitive Landscape

| Competitor | Positioning | Threat Level |
|---|---|---|
| Scale AI | Dominant data labeling for enterprise AI, massive workforce | High |
| Appen | Public market data annotation company, large contributor network | Medium |
| Surge AI | High-quality data labeling with researcher-grade contributors | Medium |
| Prolific | Academic-grade participant recruitment, ethical data collection | Medium |
| Synthesis AI | Synthetic data generation for computer vision and robotics | Medium |

**Datoric Differentiation:** Modality specificity (purpose-built for multimodal, agentic, and physical AI use cases); private security architecture (modality-isolated contributor pools); provenance-first design (rights established before collection); research credibility (VidWork-Bench and published buyer guides position Datoric as a knowledge leader).

**Scale AI Risk:** Scale AI enormous workforce and existing enterprise relationships mean they can pivot into any data segment Datoric targets. The question is whether Datoric can establish depth and quality leadership before Scale AI breadth advantages overwhelm them.

---

## 7. Team Assessment

| Founder | Role | Background |
|---|---|---|
| Nikhil Reddy | CEO | Math/Econ/CS at UChicago; Quant and SWE intern; bypassed Google OAuth 2.1 to automate 15,000+ hours on paid annotation sites |
| Jeffrey Lin | CTO | Math, CS, and Robotics at NYU; AI/ML and SWE intern |

**Strengths:** Nikhil origin story is remarkable -- the ability to bypass Google OAuth 2.1 and QA systems to automate 15,000+ hours on data annotation platforms demonstrates deep technical creativity, adversarial thinking about system vulnerabilities, and intimate first-hand knowledge of the data annotation industry weaknesses. Jeffrey robotics background (Math, CS, Robotics at NYU) is directly relevant to the physical AI and robotics data programs. YC partner Harshita Arora is a strong signal. The company website, research output (VidWork-Bench), and buyer guides reflect intellectual seriousness disproportionate to a 2-person team.

**Concerns:** Both founders are young with limited large-scale organizational management experience; running a data collection operation at scale requires significant operational management capabilities different from software engineering; two-person team means extreme key-person dependency.

**Team Score:** 8/10 on domain insight and technical creativity; 6/10 on operational scaling experience. The founders know this problem better than almost anyone and have the intelligence to figure out execution.

---

## 8. Traction & Milestones

YC S26 (current batch -- extremely early). Computer-Use Traces Dataset: 250,000 traces available (catalog product). VidWork-Bench research published and publicly available. Structured solution pages across 4 modalities suggest product design is complete. Buyer guides, schema inspector tool, and FAQ content suggest active go-to-market.

**Assessment:** This is a day-one investment with no revenue evidence. The product design, positioning clarity, and research credibility are positive leading indicators. The 250,000-trace dataset is a tangible asset that demonstrates the collection machine is working. Standard diligence for an S26 company centers on founder quality and market timing, not revenue.

---

## 9. Financial Overview

Funding: YC S26 standard deal (approximately $500K). Team size: 2 (pre-revenue operational model). Burn rate: very low for a 2-person team; likely under $30K/month personal. Runway: 12-18+ months on YC capital; first project revenue could extend meaningfully. The business model requires capital for contributor payments (labor-intensive data collection) and infrastructure. Revenue from early programs should partially offset costs.

**Next Round:** Likely raising a seed round ($2-5M) concurrent with or immediately following YC Demo Day.

---

## 10. Key Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Scale AI entering multimodal agentic data aggressively | High | Build speed and quality reputation in S26 window; sign anchor customers before Scale AI organizes |
| Contributor quality and retention at scale | High | Modality-specific contributor qualification and fair compensation as core platform values |
| Legal/rights complexity in training data market | High | Provenance-first architecture is the core product design; legal review of consent frameworks |
| Synthetic data substitution | Medium | Human-generated data maintains quality edge for agentic tasks requiring naturalistic behavior |
| Operational scaling from 2 to 20+ people | Medium | Strategic first hires: head of operations, legal/compliance, and contributor program manager |
| Founder operational inexperience at scale | Medium | YC partner support; early hire of experienced operator |

---

## 11. Investment Thesis & Recommendation

**Bull Case:** The frontier AI development market creates massive demand for high-quality, licensed, multimodal training data over the next 3-5 years. Datoric security-first, provenance-documented approach becomes the industry standard that enterprise and government buyers require. The company builds a proprietary contributor network across all four modalities, accumulates QA infrastructure and collection tooling that constitutes a genuine moat, and becomes the Scale AI of agentic and physical AI training data. Exit potential: acquisition by a foundation lab (Anthropic, OpenAI) or a large data infrastructure company, or independent scale to $50M+ ARR.

**Bear Case:** Scale AI, with enormous workforce and enterprise relationships, pivots aggressively into agentic and physical AI data within 12 months. Synthetic data generation improves faster than expected, reducing demand for human-collected demonstrations. Datoric struggles to scale contributor operations and fails to compete on volume.

**Recommendation:** Strong Interest at seed terms. This is a high-conviction early bet on two technically exceptional founders with a differentiated market entry point and a timely thesis. The provenance-first positioning is forward-looking in a regulatory environment that is moving toward mandatory data licensing transparency. Recommend a $250-500K participation in the seed round. Monitor quarterly for: first anchor customer signed, revenue from first completed data program, and headcount beyond 2.

---

## 10 Founder Questions

1. **First Revenue:** Do you have any paying customers today? If not, who is the most advanced prospect in your pipeline and what is holding them back from signing?

2. **Contributor Network:** How large is your current contributor network across modalities, and how are you recruiting contributors? What is your strategy for scaling to 10,000+ qualified contributors in the next 12 months?

3. **Competitive Response:** Scale AI is the most likely competitive threat. Have you engaged with Scale AI customers? What do buyers who have used Scale AI say is missing from their offering that Datoric provides?

4. **Google OAuth Story:** You mention bypassing Google OAuth 2.1 to automate 15,000+ hours on paid annotation sites. Can you walk us through what you learned about the data annotation industry from that experience, and how it shapes Datoric product design?

5. **Physical AI Data:** Robotics and VLA model training data is highly specialized. Do you have partnerships with any robotics companies or academic labs that help you understand the collection requirements?

6. **Synthetic Data:** What is your honest view of synthetic data as a substitute for human-generated training data in your four target modalities? At what point does synthetic data make Datoric product unnecessary?

7. **Rights Architecture:** Walk us through how contributor consent and licensing works in practice for a computer-use data collection program. What rights does the buyer receive and has a lawyer reviewed the framework?

8. **VidWork-Bench:** You published original research on frontier video model evaluation. How does this research translate into a commercial advantage? Are potential customers aware of it and does it influence their purchase decisions?

9. **Computer-Use Market:** Anthropic, OpenAI, and Google DeepMind are all building computer-use agents internally. Are they potential customers for your data, or do they generate their own training data and are therefore more likely to be competitors?

10. **10-Year Vision:** If Datoric succeeds at scale, does it remain an independent data company or does it evolve into something larger -- a data infrastructure platform, a certification authority for AI training data, or something else?
