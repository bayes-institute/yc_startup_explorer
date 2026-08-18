# Stewdio -- VC Investment Memo

**Batch:** F24 (Fall 2024) | **Stage:** Early | **Location:** New York City, NY | **Team:** 2
**Tagline:** All-in-one AI creative platform
**Website:** https://www.stewdio.ai

---

## 1. Industry Reality and Underlying Pain

Creative production for professional media -- music videos, advertising campaigns, architectural visualizations, brand content -- has always been labor-intensive, time-intensive, and expensive. A single high-quality music video required weeks of pre-production, expensive camera equipment, a film crew, post-production editing, and VFX work. A polished advertising storyboard required a creative director, an illustrator, and multiple rounds of iteration before a client would approve spending on production.

The AI image and video generation revolution (Midjourney, Stable Diffusion, Runway, Sora, Kling, Pika, and dozens of others) has created a fundamentally different production possibility frontier. High-quality imagery and video that previously required large teams and large budgets can now be produced by a single skilled operator in hours. The creative output of a seasoned illustrator -- at least at the level of storyboards, concept art, and style references -- can be approximated by a well-prompted model.

But this technological abundance creates its own problem: fragmentation. Professional creative teams now face a landscape of 20-30+ AI generation tools, each with distinct interfaces, pricing models, output formats, and strengths. A music video director might use Midjourney for style references, Runway for video generation, Adobe Firefly for compositing-compatible outputs, Kling for motion, and ElevenLabs for voice -- all in a single project. Managing assets, maintaining creative consistency, collaborating with team members, and presenting work to clients across this stack is a workflow nightmare. The tools are powerful individually but incoherent as a system.

---

## 2. Why This Problem Deserves a Company Now

**The AI generation model landscape is fragmenting, not consolidating.** Despite predictions that one model would win, the generation model market has evolved toward specialization: different models excel at photorealism vs. illustration vs. video motion vs. audio. Professional users need access to multiple models, which means aggregation and workflow tooling has compounding value as the model count grows.

**Professional creative teams are being restructured.** Ad agencies, production houses, and brand studios are under intense margin pressure. Clients expect faster turnarounds and lower costs while demanding higher quality. AI tools enable this but also require new workflows. Teams that can operate AI-augmented creative pipelines efficiently have a structural cost advantage; tools that enable that efficiency have real commercial value.

**The founders have direct domain credibility.** Blake Shao is a former filmmaker who has won film festivals before founding a startup. JZ Zhou has prior startup and engineering experience. A tool built by creators who understand the actual workflow -- not just the technical API surface -- is more likely to solve real problems than one built by engineers who imagine what creatives need.

**The timing maps to the transition from experimentation to production use.** In 2022-2023, AI generation tools were novelties that creative professionals played with. In 2024-2025, leading agencies and directors are integrating them into actual production pipelines. The tooling layer for that transition is precisely what Stewdio is building.

---

## 3. What Customers Did Before

Before Stewdio, professional creative teams working with AI generation tools stitched together:

**Individual model interfaces.** Midjourney via Discord (still the interface, still bizarre for professionals), Runway's web app, Adobe Firefly embedded in Creative Cloud, Kling via their own interface. Each tool requires separate account management, separate billing, separate output downloading and importing. Context switching between tools breaks creative flow.

**Folder-based asset management.** Downloaded outputs from multiple tools get organized into folder structures on local drives or shared drives. No native metadata, no prompt history associated with assets, no version tracking.

**Slack and email for client presentation.** Creative work-in-progress is shared via Slack links, Notion pages, or email attachments -- none of which provide a coherent presentation layer or enable contextual client feedback.

**Manual iteration tracking.** No systematic way to track which prompt plus model plus settings produced which output, making it nearly impossible to reproduce successful results or iterate systematically.

**One-model workflow.** Many teams simply commit to one model and work within its constraints rather than finding the right model for each creative need.

The net result: significant time spent on workflow friction rather than creative work, inconsistent output quality because the best model for the task was not used, and difficulty maintaining creative consistency across a project.

---

## 4. Product Mechanics

Stewdio describes itself as a collaborative platform for creative teams to use all the latest image and video generation models in one place. The public-facing product appears to have two core components.

**AI Generation Hub:** A unified interface where creative teams can access multiple image and video generation models without switching between tools. Teams can generate, iterate, and compare outputs across models from a single interface.

**Proprietary Editor:** Stewdio has built their own creative editor (We built our own editor. Try it free) rather than relying solely on model APIs. This is a significant product investment that suggests the founders believe the editing and composition workflow is where professionals need differentiated tooling, not just generation.

**Agency services layer:** The tech-enabled creative agency framing suggests Stewdio may operate with a dual model: a software product plus an agency services layer where Stewdio's own team uses the platform to deliver creative work for clients. This is consistent with the mention of motion graphics, marketing assets, and branding as agency deliverables.

**Named customer use cases:** Music video productions for Quavo and Loco, advertising storyboards, and architectural renderings. These three categories span short-form video, commercial advertising, and technical visualization -- suggesting a deliberately broad ICP rather than tight vertical focus.

---

## 5. Key Wedge and Differentiation

**Filmmaker/creator-built product.** Blake Shao's filmmaking background means the product is designed by someone who has experienced the pain firsthand. This produces qualitatively different product decisions than those made by engineers who have never run a creative production. The specific insight that drove Stewdio -- that professional creatives need all models in one collaborative place -- is only obvious if you have actually tried to manage a multi-model creative workflow professionally.

**Proprietary editor as a platform lock-in.** Most AI creative tools are thin wrappers over model APIs -- they add no proprietary value and are easily replicated. Building a proprietary editor creates a switching cost: once a creative team's workflow is built around Stewdio's editor (keyboard shortcuts, file formats, project structure, collaboration features), migration is painful even if a competing aggregation layer appears.

**Client-facing agency layer creates distribution.** The tech-enabled creative agency model means Stewdio uses their own platform to deliver work for paying clients. This creates a direct-revenue stream that funds product development, generates real-world usage data that informs product decisions, and creates client relationships that can be converted to software subscriptions as the product matures.

---

## 6. Customer Profile

**Current primary ICP:** Small-to-mid-size creative professionals and studios -- music video directors, independent ad agencies, boutique architectural visualization firms. These are teams of 2-20 people who have significant creative output requirements, are sophisticated enough to adopt AI tools, but cannot afford enterprise creative software packages or large in-house production teams.

**High-prestige early validation:** Music video work for Quavo (Grammy-winning rapper with major label distribution) and Loco suggests Stewdio has credibility in the entertainment industry creative community -- a notoriously relationship-driven market where word-of-mouth from respected artists carries significant weight.

**Expanding ICP:** As AI generation becomes normalized in marketing, the ad agency market becomes a much larger target. Major holding companies (WPP, Publicis, Omnicom, IPG) are actively investing in AI creative tooling; their mid-size agency subsidiaries and independent boutique agencies are the likely Stewdio customers in that tier.

---

## 7. Business Model and Pricing

No pricing is explicitly disclosed publicly. The positioning suggests a hybrid model.

**Agency and services revenue (current):** Stewdio delivers creative work (motion graphics, marketing assets, branding) as a services business. Revenue is project-based or retainer-based. This is likely the primary near-term revenue source.

**SaaS subscription (target):** The platform product (multi-model interface plus proprietary editor plus collaboration) suggests a per-seat or per-team subscription model, analogous to how Figma or Frame.io prices. Enterprise creative software typically runs $50-$300/seat/month for professional-grade tooling.

**Usage-based component:** AI generation model API costs are usage-based; Stewdio likely passes through some or all of these costs with a markup, or bundles them into a subscription with usage caps.

The agency-to-software transition is a common and challenging go-to-market motion: services revenue is lumpy and not scalable, but it funds survival while the software product matures. The risk is that the agency business becomes too comfortable and the software transition is deferred indefinitely.

---

## 8. Competitive Landscape

**Adobe Creative Cloud (Firefly):** Adobe is the incumbent in professional creative software and is aggressively integrating AI generation into Photoshop, Illustrator, and Premiere. Adobe's advantage is its existing enterprise relationships and the breadth of its creative toolchain. The risk for Adobe: it is historically slow to integrate third-party models, and Firefly's output quality lags best-in-class for many use cases.

**Canva (Magic Studio):** Consumer and prosumer design platform with AI integration. Not targeted at professional production use cases; competes more with DIY marketing content than with Stewdio's professional creative audience.

**Runway:** Primarily a video generation tool with a professional-grade interface. Strong in video, weak in the multi-modal, collaborative, multi-model workflow layer. Potential acquirer or competitor depending on roadmap.

**Frame.io, Miro, Figma (collaboration platforms):** General-purpose creative collaboration tools beginning to add AI features. These are potential risks if Adobe, Frame.io, or Figma adds excellent AI multi-model support natively.

**Kaiber, Pika, LTX Studio (AI video creative tools):** Emerging AI-native creative tools, some of which are adding collaborative features. These are the most direct competitive threat in the AI-native segment.

---

## 9. Expansion Path

**Near-term (0-18 months):** Deepen the editor and multi-model integration -- add more models as they launch, improve collaboration features, build version history and prompt management, add client presentation tools (password-protected galleries, commenting). Each improvement widens the gap between Stewdio and raw model interfaces.

**Medium-term (18-36 months):** Formalize the SaaS offering with clear tiers. Convert agency clients to software subscribers. Build out vertical-specific features for the highest-value segments (ad agency storyboarding workflow, architectural rendering workflow, music video pre-production workflow). Enterprise deals with mid-size agencies or production studios.

**Long-term:** If AI generation quality reaches the point where it can replace significant portions of actual production (not just pre-production), Stewdio becomes a production platform rather than a pre-production tool. At that point, the total addressable market expands dramatically: not just storyboards and concepts, but actual deliverable creative assets produced at scale.

An acquisition path is plausible: Adobe, Canva, Frame.io, or a major AI company acquiring Stewdio's workflow technology and creative community would be a natural strategic move.

---

## 10. What Is Missing from Public Data

- **Revenue.** No revenue figures or growth metrics disclosed. Given the F24 batch and 2-person team, the business is almost certainly pre-scale, but understanding whether services revenue is meaningful matters.
- **Pivot history.** The company's prior YC launch was for Cekura -- Browser Agent That Keeps Your Documentation Up-to-Date -- a completely different product category. The pivot from developer documentation to AI creative platform is significant. Understanding why they pivoted and what they learned from Cekura matters.
- **Software vs. agency balance.** It is unclear from public information whether Stewdio is primarily an agency that uses AI tools, or primarily a software company with an agency as a go-to-market strategy. The answer determines the investment thesis.
- **Model access and API economics.** Multi-model aggregation depends on API access from model providers who may restrict or price-discriminate against aggregators. If Midjourney (historically hostile to API access) restricts Stewdio's access, a significant portion of the value proposition disappears.
- **Customer retention.** Creative projects are episodic; teams may use Stewdio for one video and not return. Understanding whether clients and users return repeatedly is critical to assessing whether Stewdio is building a recurring business or a project-based one.
- **Competitive moat depth.** The proprietary editor is a claimed differentiator but its actual quality and feature depth relative to building in Figma plus running model APIs separately is unknown from public information.

---

## 11. Founder Interview Questions

1. Your prior YC launch was Cekura, a browser agent for documentation -- a completely different category. Walk me through the pivot decision: what did you learn from Cekura, why did you pivot when you did, and what evidence convinced you that the AI creative platform problem was a better bet for this team?

2. You describe Stewdio as both a collaborative platform and a tech-enabled creative agency. Which is the primary business -- the software product or the services business -- and how do you prevent the services business from becoming a comfortable distraction that delays the software transition?

3. You have done work for Quavo and Loco -- that is impressive early validation in the music industry. How did those engagements come about, what specifically did Stewdio deliver for them that they could not get elsewhere, and have those relationships converted into ongoing software subscriptions or recurring engagements?

4. You built a proprietary editor rather than just wrapping model APIs. What specific workflow problems does your editor solve that using model interfaces directly plus Figma or Photoshop does not -- and have customers explicitly cited the editor as a reason they chose or stayed with Stewdio?

5. Multi-model aggregation platforms have a structural risk: the model providers can restrict API access, launch competing products, or price-discriminate against aggregators. How do you think about this dependency risk, and what is your strategy if a key model partner restricts access?

6. What is your current monthly revenue from the agency and services side, what is your MRR from software subscriptions, and what does your gross margin look like on each -- and how does the blended unit economics compare to what you need to raise a Series A?

7. Blake won film festivals as a filmmaker before founding a startup. How specifically has that creative domain expertise shaped product decisions at Stewdio -- can you give me a concrete example of a product feature or design decision that you would have gotten wrong if the founders had not had that creative background?

8. Adobe is integrating Firefly across its entire Creative Suite, and it has the unfair advantage of being the software professional creatives are already in every day. What is your strategy for a customer who says I already use Photoshop every day and it now has AI generation -- why do I need Stewdio?

9. The three named customer segments -- music video directors, ad agencies, architects -- are very different in their workflows, software preferences, and budget cycles. Which of the three represents the clearest path to a large, recurring revenue business, and why are you pursuing all three simultaneously at this stage of the company?

10. If Stewdio succeeded beyond your wildest expectations in three years -- you are now at $10M ARR, 200 paying teams, a strong brand in professional AI creative workflows -- what does the acquisition conversation look like, who buys you and why, and is that the outcome you are building toward or is the IPO path more interesting to you?
