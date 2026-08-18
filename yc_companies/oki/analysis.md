# Investment Memo: Oki (YC W25)

**Company:** Oki
**Slug:** oki
**Batch:** Winter 2025
**Stage:** Pre-product-market-fit (2-person team, pivoting)
**Location:** San Francisco, CA
**Website:** https://okihome.ai
**Tagline:** The digital home for your personal memories that grows with you

---

## 1. Industry Reality and Underlying Pain

Personal data is fragmented across dozens of services — photos in iCloud, messages in Signal and WhatsApp, documents in Google Drive, health data in Apple Health, financial records in bank apps. None of these silos talk to each other meaningfully, and the companies that host them have structural conflicts of interest: they monetize user data through advertising, move data to the cloud regardless of user preference, and use it to train AI models without granular consent. The result is that individuals have less ownership and control over their personal data than at any point in computing history, at precisely the moment when AI could make that data genuinely useful.

At the same time, a growing segment of consumers — particularly in tech-forward demographics — has become deeply skeptical of cloud-based AI assistants. The revelation that major AI providers use conversations for model training, combined with high-profile privacy incidents, has created latent demand for an AI that processes data locally and never sends it to a server.

On the B2B side (where Oki launches suggest the current focus may be), engineering teams at growing companies face a different but related pain: understanding what is actually happening across dozens of ongoing projects without sitting in status meetings all day. Tools like Jira, Linear, and GitHub provide raw data but no synthesis. Engineering managers spend significant time in weekly standups extracting information that should be automatically surfaced.

---

## 2. Why This Problem Deserves a Company Now

The local AI hardware moment has arrived. Apple Silicon (M1 through M4) is powerful enough to run 7B-13B parameter models at useful inference speeds on consumer hardware. Projects like Ollama and LM Studio have made local model deployment accessible to non-engineers. The privacy-first AI consumer segment is growing as awareness of cloud data practices increases and regulations raise the stakes for data mishandling.

On the B2B side, AI-powered project tracking is a natural extension of the tools developers already adopt. GitHub Copilot success demonstrated that developers will adopt AI that integrates directly into their workflow. The leap from AI that completes code to AI that synthesizes project state is short and logical.

The tension between these two directions — consumer local AI vs. B2B project tracking — is the central strategic question for Oki at this stage.

---

## 3. What Customers Did Before

For the consumer local AI use case: users relied on cloud AI assistants (ChatGPT, Claude, Gemini) with data privacy concerns, or forewent AI assistance entirely for sensitive personal data. Photos were organized manually or through iCloud limited AI features. Personal memory management was done through note-taking apps (Notion, Obsidian) requiring significant manual effort.

For the B2B engineering leader use case: engineering managers relied on weekly standups and written status updates, periodic Jira and Linear report generation, and direct Slack pings to engineers for status. The golden source of truth for project status existed nowhere in synthesized, current form. Most engineering managers describe their status-gathering process as a significant tax on their time and their teams time.

---

## 4. Product Mechanics

Oki appears to have undergone at least one significant pivot since founding. The company YC profile describes a consumer product: a local AI that stores photos, files, app integrations, and AI chats locally, accessible on the go with full privacy. However, the two YC launch announcements indicate a B2B pivot:

- "Oki AI - Personalized Updates on Company Progress"
- "Oki AI - Automated Project Tracking for Engineering Leaders"

The current apparent product for engineering leaders likely works by:
- Integrating with GitHub, Linear, Jira, Slack, and similar engineering tools
- Aggregating commit history, PR status, issue tracking state, and team communications
- Synthesizing this into natural-language status summaries or structured dashboards for engineering managers
- Sending personalized, automated updates rather than requiring manual status collection

The local AI consumer product, if still active, works by:
- Running a local language model on the user device (leveraging Apple Silicon or similar hardware)
- Indexing local files, photos, messages, and app data with user consent
- Providing a conversational interface to personal data without any data leaving the device

---

## 5. Key Wedge and Differentiation

For the consumer local AI angle: genuine on-device processing is a meaningful technical and trust differentiator. If Oki can deliver a compelling AI experience without any cloud dependency, the privacy story is unambiguous and verifiable — not just a marketing claim. This contrasts with competitors who offer privacy while still sending data to servers for processing.

For the B2B engineering leader angle: the differentiation is less clear. The insight that engineering managers want automated status synthesis is correct but not proprietary. The wedge may be integration depth (pulling from more data sources than competitors) or personalization (learning each manager specific information preferences over time).

The founders backgrounds are relevant to both directions: Luofei Chen dual Berkeley engineering and business degree provides product and commercial capability, while Aayush Tyagi five years as Android developer on the options team at Robinhood brings mobile engineering depth and experience shipping high-stakes consumer products.

---

## 6. Customer Profile

**Consumer product:** Privacy-conscious, tech-forward individuals for whom local data sensitivity is high — health data, personal communications, financial documents. Early adopters who are already running local LLMs on their own hardware. Skews heavily toward developers and technical professionals.

**B2B product:** Engineering managers, VPs of Engineering, and CTOs at growth-stage startups (20-200 engineers) who have enough engineering complexity to justify a dedicated status-tracking tool but not enough process maturity to have already solved this with internal tooling.

---

## 7. Business Model and Pricing

No public pricing information is available. For the consumer product, likely models include:
- **Freemium with premium subscription**: free tier for basic local AI features, paid tier ($5-15/month) for advanced indexing, additional integrations, mobile sync
- **One-time purchase** if Oki pursues a dedicated local AI device strategy

For the B2B product:
- **Per-seat SaaS** charged to engineering managers or per-team pricing
- **Usage-based pricing** tied to the number of integrations or volume of data synthesized

Given the 2-person team and W25 batch timing (early 2025), the company is almost certainly pre-revenue or in very early pilot stage.

---

## 8. Competitive Landscape

**Consumer local AI:** Rewind AI (local AI memory for desktop), Mem (AI-powered notes), Notion AI, Apple on-device AI features, Microsoft Copilot+ PCs. The local AI market is nascent but Microsoft and Apple are investing heavily in on-device AI that could crowd out independent players.

**B2B engineering leader tracking:** LinearB, Jellyfish, Swarmia, Allstacks (engineering analytics), Graphite for code review insights. These are established companies with existing customer bases and integrations.

The risk in both markets is that platform companies (Apple, Microsoft, Google, GitHub) can ship native features that accomplish the same goal at zero marginal cost to users who already pay for those platforms.

---

## 9. Expansion Path

If Oki commits to the B2B path:
1. Land with engineering managers at growth-stage startups where pain of manual status collection is acute
2. Expand to product managers and cross-functional stakeholders who need engineering status without being embedded in engineering tools
3. Broaden to executive dashboards synthesizing engineering metrics for CEO and CFO audiences
4. Platform play: become the connective tissue between engineering execution tools and business intelligence tools

If Oki commits to the consumer path:
1. Hardware partnership: pursue OEM partnerships with device manufacturers to ship local AI capabilities pre-installed
2. Data integrations: build connectors to the most common personal data sources (Apple Health, Google Photos, banking apps)
3. Premium subscriptions: add features like cross-device sync with end-to-end encryption, advanced search, and AI-powered life journaling

---

## 10. What Is Missing from Public Data

- **Current product state**: The pivot history makes it unclear what Oki is actually building and selling today. The consumer vs. B2B question is fundamental and unresolved from public data.
- **Customer validation**: No public evidence of paying customers, user counts, or engagement metrics in either direction.
- **Local AI technical stack**: What model is being run locally? What are the hardware requirements? Is there a mobile component or only desktop?
- **Pivot decision rationale**: Why did the team move from consumer local AI to B2B project tracking, or are these running in parallel? Understanding the failure modes of the first direction would reveal significant information about the team decision-making quality.
- **Revenue**: No public ARR, pricing, or customer count.

---

## 11. Founder Interview Questions

1. Your YC profile describes a consumer local AI product, but your two launches are B2B engineering leader tools. Which is the company you are building today, and what did you learn that drove that decision?

2. The B2B engineering status tracking space has well-funded incumbents (LinearB, Jellyfish, Swarmia). What have you discovered about the problem that these companies are missing, and why do you win?

3. Aayush, your background is five years as an Android developer on the options team at Robinhood. How does that experience transfer to what Oki is building, and what parts of this problem are genuinely new to you?

4. Local on-device AI is a compelling privacy story, but Apple and Microsoft are both shipping on-device AI features natively. If Apple Intelligence expands to do what your consumer product does, what is your response?

5. What does your current user or customer base look like — how many users or customers do you have, what are they paying, and what does retention look like at 30 and 90 days?

6. The two-person team is going to be a constraint as you try to build integrations with GitHub, Linear, Jira, Slack, and other tools while also building the AI synthesis layer. Where do you make the cut on what you build vs. what you partner or buy?

7. Engineering managers are notoriously hard to convert as buyers — they have opinions about software quality that make them skeptical of early-stage tools. How are you selling to them, and what does your current conversion funnel look like?

8. If you had to choose today between the consumer local AI product and the B2B engineering leader product — and you could only build one — which would you choose and why?

9. What is the minimum viable privacy guarantee for your local AI product that a user would actually trust and verify, and how do you prove it to someone technically sophisticated enough to audit it?

10. In 18 months, what would have to be true about the product and the business for you to feel confident that Oki is on the right path? What are the specific metrics or milestones that would tell you that?
