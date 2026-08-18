# Investment Memo: Gluetrail (YC W23)

**Company:** Gluetrail
**Batch:** Winter 2023
**Website:** https://www.gluetrail.com
**Location:** Paris, France
**Team Size:** 2
**Status:** Active
**Funding:** Not disclosed

---

## 1. Industry Reality and Underlying Pain

Every time a new software tool is deployed -- whether it is an internal CRM, a customer-facing portal, a support system, or a business process workflow -- the organization faces the same documentation problem: somebody needs to explain how to use it. The people who best understand how the tool works (often the team that selected it, implemented it, or uses it daily) are the same people least available to write documentation. The result is a chronic documentation deficit across organizations of every size.

The pain is especially acute in three contexts:

**Customer support and onboarding:** SaaS companies need to maintain extensive knowledge bases (on Zendesk, Intercom, Confluence, Notion) that walk customers through their product. Every feature release, every UI change, every new workflow requires updating or creating articles. Support teams are not writers, and writing takes time they do not have.

**Internal process documentation and training:** As companies adopt new tools or change processes, non-technical teams (ops, HR, finance, sales) need step-by-step guides for onboarding colleagues. The documentation is typically created by the person who configured the tool -- once -- and is immediately out of date.

**Sales and marketing enablement:** GTM teams need product demos, walkthroughs, and how-it-works content across multiple formats: website explainer videos, LinkedIn posts, YouTube tutorials, community forum replies. Creating this content from scratch for every channel is prohibitively time-consuming.

The common thread: documentation is always needed, always delayed, always expensive to create, and becomes outdated immediately.

---

## 2. Why This Problem Deserves a Company Now

Until 2022, automated documentation from screen recordings was technically possible but produced poor output -- screen captures were low quality, audio transcripts were inaccurate, and AI-generated descriptions were not usable without significant editing. The usability gap made automation impractical.

The confluence of high-quality speech-to-text (OpenAI Whisper, Google STT), vision-capable LLMs that can parse screenshots and UI states, and multi-platform publishing APIs (Zendesk, Confluence, Intercom, Notion, LinkedIn, YouTube) has changed this calculus. A system that can watch a screen recording, understand what is happening at each step, generate appropriate descriptive text, and format it for multiple publication targets -- in minutes -- is now buildable.

The timing also reflects a demand-side shift: companies are deploying more software than ever (the average company uses 100+ SaaS tools) and support teams are under pressure to contain costs with self-service knowledge bases. The appetite for faster documentation creation is real and growing.

---

## 3. What Customers Did Before

Organizations managing documentation before Gluetrail:

- **Manual documentation by subject matter experts:** The person who knows the process writes the article, manually taking screenshots, annotating them, sequencing steps, and formatting for the target platform. This takes 2-4 hours per article for a moderately complex workflow.
- **Screen recording tools (Loom, Camtasia):** Create video walkthroughs of processes. Videos are useful but not searchable, not easily updated, not platform-adaptable, and not the format required for structured knowledge base articles.
- **Dedicated documentation tools (Scribe, Guidde, Tango):** These tools auto-capture screenshots during a workflow and generate step-by-step articles. They are the most direct prior solution -- but they produce output that is limited to one format and typically do not handle audio narration, multi-platform publishing, or AI-generated summaries.
- **Outsourced content creation:** Some companies hire freelance technical writers or agencies to create documentation. This solves the quality problem but is slow and expensive.
- **No documentation:** The most common outcome. Teams defer documentation, rely on synchronous Slack/Zoom explanations for every question, and accumulate technical debt in the knowledge layer.

---

## 4. Product Mechanics

Gluetrail is a Chrome extension that captures screen and audio during a workflow demonstration:

**Recording:** The user installs the Chrome extension, begins a screen recording while performing the workflow being documented (navigating software, clicking through steps, explaining verbally), and stops when done. The extension captures screen state, cursor position, click events, and audio narration.

**AI Processing:** Gluetrail combines the visual screen data (screenshots at key interaction points), click/navigation events, and the audio transcript to reconstruct a structured step-by-step workflow. The AI generates:
- Descriptive text for each step
- Appropriately cropped screenshots at each relevant UI state
- Video segments if applicable
- A coherent article structure with numbered steps, headings, and callouts

**Multi-platform publishing (1-click):** The processed content is formatted and published to the user's connected platforms:
- Knowledge bases: Notion, Confluence, Intercom, Zendesk
- Community and social: LinkedIn, YouTube, Twitter, Discourse
- The formatting adapts per platform -- Confluence requires XHTML formatting, LinkedIn wants shorter posts, YouTube needs a video plus description, Zendesk has its own article schema

**Output types:** Step-by-step written articles with embedded screenshots, short video clips, and social-ready summaries -- all derived from a single recording session.

---

## 5. Key Wedge and Differentiation

Gluetrail's primary wedge is the single recording to multiple output formats workflow. Competing tools like Scribe and Tango produce one format (step-by-step articles) but require the user to manually distribute to each platform and manually create social content. Gluetrail's publishing layer eliminates what is often the second most time-consuming part of documentation work: reformatting and distributing the same content across different systems.

The audio narration capture is a meaningful differentiator. Audio provides two things that screen-only tools miss: (1) the SME's explanation of why each step matters, not just what is being clicked, and (2) a natural language description of the process that AI can use to generate richer, more contextual article text than visual parsing alone can produce.

The founder background is a significant asset. Both Anne-Charlotte Chauvet and Baptiste Coquelle are alumni of Algolia (YC W14), a successful developer tools company that reached $150M+ ARR. Chauvet was responsible for Revenue Operations; Coquelle worked in data engineering, pipeline, and business modeling. This background means they understand B2B SaaS go-to-market deeply, have a network of potential enterprise customers from the Algolia ecosystem, and have a close advisory relationship with Nicolas Dessaigne (Algolia co-founder) as their YC group partner.

---

## 6. Customer Profile

Primary buyer: **Customer Support Manager, Head of Enablement, or RevOps Lead at a B2B SaaS company with 20-500 employees** responsible for maintaining a customer-facing knowledge base or internal training documentation.

Secondary buyers:
- Product Marketing Managers who need to create product walkthrough content for multiple channels simultaneously
- Customer Success teams managing onboarding documentation for multiple customer segments with different toolsets
- HR and Operations teams at companies with frequent process changes who need to keep internal training materials current
- Community managers at developer-facing companies who need to post product education content to Discourse, YouTube, and social channels

The ideal company is a B2B SaaS startup or scaleup (50-500 employees) where the support and success teams are growing, the product is evolving rapidly, and documentation is already recognized as a bottleneck but cannot justify the budget for a full-time technical writer.

---

## 7. Business Model and Pricing

No pricing details are publicly available from the crawled data (the website was inaccessible at time of data collection). Based on analogous products in the space:

- **Likely model:** Per-seat or per-workspace SaaS subscription, likely tiered by number of recordings per month, number of connected platforms, and team size
- **Comparable pricing range:** Scribe Pro is approximately $23/user/month; Tango is free with limited features and charges for team plans. Gluetrail likely prices in the $30-$80/seat/month range for teams, given the additional value of multi-platform publishing and AI narration
- **Enterprise tier:** Unlimited recordings, API access, SSO, custom platform integrations, and dedicated onboarding

The multi-platform publishing feature is a natural upsell lever: lower tiers might include 2-3 platforms, while higher tiers unlock all publishing targets.

---

## 8. Competitive Landscape

**Scribe (formerly Scribe How):** The market leader in auto-documentation from click tracking. Strong adoption, clean output, simple UX. Does not capture audio, does not have AI narration, does not offer multi-platform publishing. The closest direct competitor.

**Tango:** Similar to Scribe -- screen capture to step-by-step article generation. Strong Chrome extension adoption. No audio, no publishing integration.

**Guidde:** More video-first. Generates explainer videos from screen recordings with AI voiceovers. More polished video output than Scribe/Tango but weaker on written article format.

**Loom:** Video-first, not documentation-first. No step-by-step article generation, no platform publishing integration. Different use case (async communication vs. documentation).

**Manual plus Snagit/Screencast:** Power users who capture screenshots with Snagit and write documentation manually in Confluence or Notion. This is the "before" state Gluetrail is replacing.

Gluetrail's differentiation versus Scribe and Tango is clear: audio narration plus AI interpretation plus multi-platform publishing in one step. The question is whether customers value this additional capability enough to pay for Gluetrail versus staying with the simpler, better-known alternatives.

---

## 9. Expansion Path

Near-term:
- **Deepen publishing integrations:** Each additional platform integration (HubSpot Knowledge Base, Salesforce Knowledge, Guru, Document360) expands the addressable customer base among companies whose primary knowledge base is not yet supported.
- **Localization:** Auto-translating documentation to multiple languages from a single English recording would be extremely valuable for international B2B SaaS companies with global customer bases.
- **Update detection:** Monitoring connected platforms for out-of-date articles and prompting for re-recording would create a valuable retention mechanism.

Medium-term:
- **API and workflow automation:** Enabling documentation creation as part of CI/CD pipelines would appeal to engineering-led companies.
- **Internal knowledge base:** Moving from publishing to external platforms toward hosting the knowledge base natively, capturing the value currently going to Notion/Confluence.
- **Enterprise training platform:** Extending from documentation to full employee onboarding and training workflows, positioning against Trainual, TalentLMS, and Workramp.

Long-term:
- **AI agents that maintain documentation automatically:** Watching for UI changes in connected applications and automatically flagging or updating affected documentation.

---

## 10. What Is Missing from Public Data

- Website was inaccessible at time of crawl, preventing direct product validation -- unclear if this is a technical outage, a rebrand, or a sign of company activity slowdown
- Current customer count and ARR -- critical for assessing whether the company has found product-market fit
- Whether the initial "internal tools" positioning (per the YC launch) evolved into the documentation positioning, and what drove that shift
- Customer success stories and case studies -- specific examples of time saved, ticket volume reduced, or onboarding speed improved
- Integration completeness: exactly which platforms are live vs. planned and the quality of each integration
- Pricing structure and average contract value
- Whether the two founders are full-time on Gluetrail (Paris-based, small team, no job postings suggests early stage)
- Churn rate and average customer duration -- do customers stay after the initial use case is addressed?

---

## 11. Founder Interview Questions

1. You both come from Algolia, which scaled to $150M+ ARR. What specifically from the Algolia playbook -- go-to-market, pricing, category creation -- are you applying to Gluetrail, and where does that experience not translate to your current market?

2. Scribe and Tango are well-funded and have significant market share in auto-documentation. When a prospect considers both Scribe and Gluetrail, what is the specific moment where they choose Gluetrail, and what is the most common reason they do not?

3. The multi-platform publishing capability -- publishing one recording to Notion, Confluence, LinkedIn, and YouTube simultaneously -- is your stated differentiator. In practice, what percentage of your customers are actively publishing to more than two platforms, and which publishing destination drives the most retention?

4. Audio capture is central to your product. What happens when users record in noisy environments, with accents, or in languages other than English -- how robust is your transcription and how does transcription quality affect article output?

5. Your website was inaccessible at the time of our data collection. Is there a technical issue or a rebrand in progress, and what is the current state of the product and company relative to the description in your YC listing?

6. With a two-person team and no job postings, you are running extremely lean. What are the top three things you are doing manually today that would need to be automated or staffed before you can scale customer support, onboarding, and sales?

7. Who is your best customer -- the one with the highest NPS, the lowest churn risk, and the most organic expansion within their company -- and what does their use case look like in concrete terms?

8. Enterprise buyers in regulated industries (healthcare, finance) have strict requirements around screen recording -- they cannot record client data or PII. How does Gluetrail handle sensitive content redaction, and is enterprise compliance something you have invested in?

9. The YC launch title mentions "empowering non-tech teams to build internal tools, in minutes," which sounds different from your current documentation focus. What was the original product, what changed, and how did you discover that documentation was the right wedge?

10. Nicolas Dessaigne (Algolia co-founder, your YC group partner) is an advisor with direct experience scaling a developer tools company to enterprise. How actively is he involved, and what has been his most valuable specific guidance for Gluetrail's go-to-market?
