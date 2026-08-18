# Investment Memo: Inventive AI

**Batch:** Summer 2023 (S23)
**Stage:** Seed / Series A
**Location:** San Francisco, CA
**Team Size:** 15
**Website:** https://www.inventive.ai
**Analyst:** Internal | Date: August 2026

---

## 1. Executive Summary

Inventive AI is an AI-native RFP and questionnaire response platform that automates the most labor-intensive, high-stakes step in enterprise sales cycles. The company claims 90% faster response times, 50% higher win rates, and 95% response accuracy -- metrics validated by named enterprise customers including Insider, AssetWorks, Ripple, Druva, Cushman & Wakefield, and HiBob. The founding team is exceptional: a serial SaaS CEO with a successful acquisition (Viewics/Roche), a Stanford-trained ML researcher from Ambient AI, and a former Google Brain PM who was first PM on LaMDA. The competitive differentiation -- AI agents across the full RFP lifecycle including go/no-go scoring, draft generation, compliance review, and content governance -- is meaningful against legacy tools (Loopio, Responsive) that bolt on LLMs without architectural rethinking. At 15 people and three years post-founding, this is a company with visible customer traction and a strong team executing in a well-defined, growing market. Conviction: high.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2023 |
| Batch | YC Summer 2023 (S23) |
| Sector | AI, SaaS, Sales Enablement, B2B |
| Team | 15 (San Francisco, CA) |
| Key Product | AI agents for RFP, RFI, DDQ, security questionnaire response |
| YC Partner | Nicolas Dessaigne (co-founder of Algolia) |
| Revenue Stage | Revenue-generating, enterprise customers |

Inventive AI automates the response to RFPs, RFIs, DDQs, portal questionnaires, and security questionnaires using a suite of specialized AI agents. The platform integrates with existing enterprise knowledge sources (SharePoint, Google Drive, Confluence, Notion, Salesforce, Slack), maintains a self-updating content library, and generates submission-ready responses in PDF, Excel, PPTX, or portal-native formats.

---

## 3. Problem

Responding to RFPs and compliance questionnaires is among the most painful and high-value activities in enterprise sales:

**Scale of the problem:** A single enterprise might receive dozens to hundreds of RFPs per year. Each can contain 50-500 questions requiring accurate, tailored, and strategically positioned responses. A 100-question RFP takes 4-5 hours of a sales engineer or proposal specialist's time to complete -- before Inventive. For companies competing aggressively for enterprise contracts, this is a direct constraint on deal velocity and win rate.

**Current process is broken:** Most organizations rely on a shared Q&A spreadsheet (which becomes stale), manual search across internal documents, and copy-paste editing by subject matter experts. This approach is slow, error-prone, inconsistent across responses, and consumes highly paid technical and sales resources on rote work.

**Stakes are high:** RFPs are often the final qualifying step before a significant contract award. A slow, low-quality response is a direct revenue loss event. A compliance gap or factual error can disqualify an otherwise strong vendor.

**Content decay problem:** Even organizations with a proper response library find it quickly becomes stale -- product claims become outdated, compliance certifications lapse, competitive positioning changes. No one has time to continuously audit and update the library. The content rot is systematic and invisible until it becomes a problem.

---

## 4. Solution

Inventive AI has architected a suite of specialized AI agents designed to handle every stage of the RFP lifecycle:

**Go/No-Go Agent:** Evaluates incoming RFPs for strategic fit before committing resources. Scores fit, flags risk, identifies timeline and capacity conflicts.

**Response Agent:** Generates first-draft responses from the company's knowledge sources, achieving claimed 90% faster response times and 95% accuracy. Outputs in multiple formats (PDF, Excel, PPTX, text, portal submissions).

**Review Agents:** Automated compliance checking, requirement gap analysis, and contradiction detection within the draft response.

**Content Governance Agent:** Continuously scans connected knowledge sources for outdated, conflicting, or stale content. Flags issues proactively before they contaminate a response. This is the key product differentiator against legacy tools.

**AI Context Engine:** Proprietary technology that delivers 2x higher response quality by deeply understanding complex enterprise knowledge structures -- not just keyword matching but semantic understanding across documents.

**Self-Updating Knowledge Base:** AI maintains the content library without requiring manual curation -- a direct solution to the content decay problem.

**Integration layer:** Live syncs from SharePoint, Google Drive, Confluence, Notion, Salesforce, and Slack. Supports direct document upload and Q&A pair import from legacy tools.

---

## 5. Market Size

**TAM:** The global RFP management software market is estimated at $2-3B today. Expanding to include broader sales response, proposal automation, and compliance questionnaire management (DDQ, SecQ), the market is $5-8B. Including the adjacent content governance and sales intelligence markets Inventive is entering, the TAM is $15B+.

**SAM:** Enterprise and mid-market companies with a formal sales response function -- companies with $50M+ ARR or 200+ employees competing for enterprise contracts. Globally, 50,000-100,000 companies. At ACV of $15K-100K, this is a $750M-10B SAM.

**SOM:** The legacy RFP tool market is dominated by Loopio and Responsive, which have established but technically limited customer bases. The upgrade opportunity from legacy tools, plus greenfield customers with no dedicated tool, represents a near-term SOM of $500M-1B.

**Tailwinds:** Enterprise procurement increasingly requires security questionnaires, DDQs, and ESG questionnaires from vendors, expanding the response volume beyond traditional RFPs. SOC 2, ISO 27001, GDPR compliance questionnaires are becoming standard procurement requirements, creating a new questionnaire category (SecQ) that Inventive is explicitly targeting.

---

## 6. Business Model

Inventive AI operates a B2B SaaS model with usage-based elements:
- **Base subscription:** Per-seat or per-team pricing for access to the platform and AI agents
- **Usage components:** Volume-based pricing for AI generation credits, number of RFPs processed, or knowledge source connections
- **Enterprise contracts:** Custom pricing with SLA, SSO, dedicated customer success, and advanced security features

Claimed metrics suggest strong unit economics: 422% ROI for AssetWorks (1.5-2 FTE savings, $105K net savings), 90% reduction in RFP completion time for Insider (from 4-5 hours to 20-30 minutes per 100-question RFP). These ROI figures support premium pricing and create a clear economic justification for procurement approval.

---

## 7. Competitive Landscape

| Competitor | Approach | Weakness vs. Inventive AI |
|---|---|---|
| Loopio | Legacy RFP content library + LLM layer bolted on | Architecture not AI-native; content governance gap; weaker AI accuracy |
| Responsive (RFPIO) | Similar to Loopio, larger enterprise footprint | Same structural weaknesses; heavy implementation lift |
| Ombud | Mid-market RFP automation | Narrower feature set; less AI depth |
| Glean / internal search | Enterprise knowledge retrieval | Not RFP-specific; no lifecycle management |

Inventive's key differentiation: (1) AI-native architecture from inception; (2) Content Governance Agent -- the only tool proactively managing content freshness without manual curation; (3) Full lifecycle coverage -- go/no-go through post-submission; (4) G2 number 1 Easiest to Use rating.

The legacy incumbents (Loopio, Responsive) have significant installed bases and enterprise relationships but face a classic innovator's dilemma: their core architecture is not AI-native, and retrofitting AI capabilities is structurally difficult.

---

## 8. Team Assessment

**Dhiren Bhatia -- Co-founder & CEO**

Bhatia brings directly relevant operating experience:
- Founded Viewics, a SaaS analytics platform for health systems/clinical labs -- successfully acquired by Roche
- MBA (UC Berkeley Haas), MS (Texas A&M), BE (University of Mumbai)
- Prior successful exit demonstrates ability to build and sell an enterprise SaaS company -- a rare and credible signal at this stage

**Vishakh Hegde -- Co-founder & CTO**

Hegde is a technically elite co-founder with directly relevant AI expertise:
- Led ML efforts at Ambient AI (YC S17 / a16z -- computer vision for security)
- ML/AI research at Stanford; published papers in top venues
- Authored a book on deep learning
- The combination of research depth and production ML experience is ideal for building a technically differentiated product

**Gaurav Nemade -- Co-founder**

Nemade's Google Brain background is directly relevant to the core product:
- Product Manager at Google AI and Google Brain
- First PM on LaMDA (the foundation for Google Bard/Gemini) -- direct experience building large language model products at scale
- CS from IIT Roorkee

**Team assessment:** This is an unusually strong three-founder team. The CEO has an enterprise SaaS exit. The CTO has production ML depth. The third co-founder was literally the first PM on Google's foundational LLM. Together, they cover the full spectrum required to build, sell, and scale an AI-native enterprise SaaS product. The YC partner is Nicolas Dessaigne, who co-founded Algolia and understands developer/enterprise SaaS GTM deeply.

---

## 9. Traction & Go-to-Market

**Customer traction (disclosed):**
Named enterprise customers including: Ripple, Druva, Cushman & Wakefield, HiBob, Canary Technologies, MaxVal, Insider, Retell AI, Culture Amp, Spectro Cloud, Lendio, BrightPlan, PartsSource, and others -- 16+ named enterprise customers publicly listed.

**Case study metrics:**
- Insider: 100-question RFP from 4-5 hours to 20-30 minutes (90% reduction); win rate improved from approximately 30% to 50-70%
- AssetWorks: 422% ROI; 1.5-2 FTE reclaimed; $105K net savings
- MaxVal: 90% RFP time reduction; eliminated Sunday night panic
- RAD-AI: 2x more accurate than competing AI RFP tools

**G2 recognition:** Rated number 1 Easiest to Use in the RFP category.

**GTM:** Inbound sales motion driven by G2 reviews and word-of-mouth; outbound targeting VP Sales, VP Revenue Ops, and Sales Engineering roles; strong SEO presence across solution pages.

---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Loopio/Responsive incumbents entrench further | Medium | AI-native architecture creates durable differentiation; win on quality and ease |
| Microsoft Copilot/Google Workspace AI enter RFP space | Medium-High | Inventive wins on vertical depth and multi-agent workflow specialization |
| Win rate and accuracy claims need substantiation | Medium | Named case studies are specific; invite reference checks |
| Hallucination prevention mechanism needs validation | Medium | Technical architecture review required |
| Sales cycle length in enterprise procurement | Medium | Go/no-go agent reduces wasted effort; clear ROI accelerates procurement |

---

## 11. Investment Thesis & Recommendation

**Thesis:** Inventive AI is executing a well-defined disruption of a large, legacy enterprise software category (RFP management) with an AI-native architecture that is structurally superior to the incumbents. The team is exceptional -- combining enterprise SaaS operating experience, production ML depth, and foundational LLM product expertise. Named enterprise customers with verifiable ROI metrics demonstrate that the product delivers real business value at a price buyers will pay. The content governance angle -- autonomous maintenance of the knowledge library -- is the most defensible and differentiated product position.

**Recommendation:** Strong positive. Diligence priorities: (1) ARR and growth rate; (2) net revenue retention and churn; (3) win rate in competitive evaluations against Loopio/Responsive; (4) hallucination rate verification in production; (5) CAC and payback period.

---

## Founder Questions

1. What is your current ARR and monthly growth rate? What does the cohort analysis look like -- are early customers expanding, and what is net revenue retention?

2. You have 16+ named enterprise customers and strong case study metrics. What is the typical sales cycle length from first contact to contract, and what is your CAC payback period?

3. Loopio and Responsive are the incumbents. How do you win in a competitive evaluation against them -- is the win rate improving, and what is the most common objection you lose on?

4. The "95% accuracy" and "zero hallucinations" claims are specific and strong. Can you explain the technical mechanism by which you prevent hallucinations? What happens when the knowledge base lacks the answer?

5. Microsoft Copilot for Sales and Google Workspace AI are obvious adjacent threats. What is your view of their likely moves in the RFP space, and how does Inventive's depth of vertical specialization compete with their distribution advantages?

6. Your Content Governance Agent is described as proactively flagging outdated and conflicting content. How does this work technically -- is it an automated scheduled scan, a real-time trigger, or user-initiated? What is the false positive rate?

7. Dhiren has a prior successful acquisition (Viewics/Roche). How does that experience shape your current go-to-market and customer success approach?

8. Your customer list spans software, real estate, HR, and financial services. Are you verticalizing or staying horizontal? Which verticals show the highest win rates and fastest sales cycles?

9. The go/no-go agent is a novel feature -- evaluating whether to pursue an RFP before committing response resources. How do customers use this in practice, and what is the uptake rate relative to core response generation features?

10. What is your fundraising plan? What ARR and growth milestone would trigger your Series A process, and who are the investors you are targeting for that round?
