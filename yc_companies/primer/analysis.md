# Investment Memo: Primer

**Batch:** F25 | **Location:** Los Angeles, CA | **Team:** 2 | **Stage:** Pre-seed / early seed
**Founders:** Chris Farestveit

---

## 1. Industry Reality and Underlying Pain

Product demos and customer onboarding are among the most labor-intensive and least scalable parts of B2B and PLG SaaS go-to-market. A software company with $5 million in ARR might employ three or four account executives, each running five to fifteen demos per week--each demo highly repetitive for the seller while each must feel tailored and relevant for the buyer. Scheduling latency alone (the time between a prospect expressing interest and the first live demo) can lose deals, particularly in PLG motions where inbound interest is hottest at the moment of signup. The onboarding experience after a deal closes presents the same dynamic: customer success managers run identical walkthroughs for each new user cohort, record Loom videos that go partially watched, and produce documentation that most users never read. The net result is that demos and onboarding are either high-quality-but-unscalable (requiring expensive human time) or scalable-but-impersonal (recorded videos, generic in-app tours), with no path to both simultaneously under existing tooling.

## 2. Why This Problem Deserves a Company Now

Multimodal AI agents capable of navigating live web interfaces, reading application state, and synthesizing role-specific natural-language explanations have reached sufficient capability in 2024 to 2025 to drive interactive product experiences that genuinely respond to user input. The same underlying technology that powers autonomous browser agents (vision models plus LLM reasoning plus action execution) can be productized as a live product demo layer that adapts in real time to what a prospect clicks, asks, or explores. The concurrent shift in software buying behavior toward product-led growth and self-serve trial creates strong structural demand for this capability: PLG companies need to deliver a compelling product experience to anonymous visitors who will not wait for a scheduled human demo. The timing is right for a product that resolves the personalization-versus-scalability tradeoff that has defined the demo tooling space for the past decade.

## 3. What Customers Did Before

Software companies used five primary approaches to product demonstration and onboarding before Primer. Live AE-driven demos offered high quality and personalization but required scheduling, consumed senior sales time, and could not scale with inbound volume. Recorded demo videos (Loom, Wistia) were scalable but static--they could not respond to a viewer's specific question or follow a path the viewer wanted to explore. Interactive product tours using dedicated tools (Navattic, Reprise, Storylane, Walnut) allowed self-guided click-throughs of pre-recorded or mirrored application states, but required significant manual authoring effort, produced a linear scripted experience that could not adapt to unexpected user behavior, and felt noticeably artificial to sophisticated buyers. Free trial or sandbox environments gave prospects access to the real product but required onboarding investment, often resulting in confusion and low activation rates for complex products. In-app onboarding overlays (Appcues, Pendo, UserFlow) provided guidance within the product but were triggered by predefined events and could not respond conversationally to individual questions.

## 4. Product Mechanics

Primer builds an AI agent that conducts live, interactive, personalized product walkthroughs. The agent operates within the actual product interface (or a demo environment) and functions as an intelligent guide: it narrates what is happening, adapts the walkthrough based on the prospect's role and interests, responds to questions in natural language, and can demonstrate different product flows depending on what the user wants to explore. For sales, this means a prospect can interact with a Primer-powered demo of a vendor's product at any time--without scheduling a call--and receive a tailored experience. For onboarding, newly signed-up users receive guided activation assistance. For support, the agent can troubleshoot issues inline. The featured demos on Primer's site (Figma, Lovable, Relaw, Polymarket, Gamma) suggest the product is already generating public-facing demo experiences for recognizable software companies.

## 5. Key Wedge and Differentiation

The core differentiation is dynamic, real-time responsiveness versus the scripted playback of existing interactive demo tools. Navattic, Reprise, Walnut, and Storylane all rely on capture-and-replay architectures: a human records a walkthrough of the product, the tool packages this into a clickable but linear experience, and prospects navigate a predetermined path. Primer's AI-driven approach requires substantially less authoring effort from the vendor and produces an experience that can handle unexpected user behavior--a prospect who wants to explore a feature the script did not anticipate, or who asks a specific question about how a pricing model works. The second differentiator is use case breadth: a single Primer integration covers sales demos, customer onboarding, and support, creating cross-departmental stickiness and a higher total value delivered per contract compared to single-use-case tools.

## 6. Customer Profile

The natural initial ICP is SaaS companies with three characteristics: a product complex enough to require explanation (ruling out dead-simple consumer apps), inbound demand volume exceeding what AE bandwidth can handle with live demos, and an existing interest in PLG or self-serve motions. The featured demos--Figma (design tooling), Lovable (AI app builder), Polymarket (prediction markets), Gamma (presentation AI), and Relaw (legal AI)--suggest an early customer base skewing toward developer tools, AI-native products, and technically sophisticated PLG companies where the buyer population is comfortable with an AI-guided experience. These companies also tend to be growth-stage rather than enterprise, which aligns with a two-person founding team's ability to close and service accounts without a large enterprise sales infrastructure.

## 7. Business Model and Pricing

No public pricing is disclosed. The natural pricing construct for Primer is a SaaS subscription at the company level (not per seat), tiered by volume of demo sessions, products indexed, or qualified leads generated. The enterprise version likely includes CRM integration (Salesforce, HubSpot), detailed analytics on demo engagement (completion rate, feature interest signals, drop-off points), and custom branding. A compelling premium tier might charge a percentage of pipeline influenced by Primer demos, aligning Primer's revenue directly with the customer's outcome. The support and onboarding use cases could support a separate pricing tier or be included in higher-tier plans to increase ACV.

## 8. Competitive Landscape

The closest direct competitors are the interactive demo platforms: Navattic, Reprise, Storylane, and Walnut, which collectively have raised tens of millions of dollars and have substantial customer bases. These tools have meaningful advantages in market presence, integrations, and enterprise relationships. Primer's bet is that the AI-driven, responsive architecture represents a generational shift--that the scripted-demo category will be disrupted by AI-guided demos the same way static websites were displaced by dynamic applications. Adjacent competitors include Loom (async video, not interactive), conversational sales bots (Drift, Intercom), and AI SDR tools that handle top-of-funnel qualification. New-entrant risk comes from the interactive demo incumbents adding AI layers to their existing capture-replay architectures and from general-purpose AI platforms that could be pointed at any product interface and provide a demo without a specialized tool.

## 9. Expansion Path

The initial wedge is sales demos, where the pain is acute and the ROI is measurable (demo-to-qualified-opportunity conversion rate, time from inbound to first demo, AE hours reclaimed). From this entry point, Primer expands horizontally into onboarding and support for the same product, increasing the total value per customer and making replacement more difficult. CRM integration (passing demo engagement signals into the sales pipeline) deepens the system-of-record relationship. Analytics on feature interest--understanding which parts of a demo resonate most--creates a product intelligence layer that extends Primer's value beyond sales into product development feedback. At enterprise scale, Primer becomes a platform for training and enablement: onboarding new employees to internal tools, certifying partners on product capabilities, and supporting channel sales organizations with consistent demo quality.

## 10. What Is Missing from Public Data

The technical architecture underlying Primer is not described publicly, which is the single most important unknown. The key question is whether Primer operates against the live product (requiring authenticated access), a static mirror of the product interface, or a purpose-built demo sandbox--each of these has different implications for setup complexity, data security, and scalability. There is no public information on pricing, customer count, or revenue. The featured demos (Figma, Lovable, etc.) are not confirmed as paying customers--they may be showcase partnerships or early design partners. The founder's solo status (Chris Farestveit appears to be the sole founder) is a risk factor for a product requiring both technical depth and sales execution. The F25 batch timing means the company is less than a year old, limiting the available evidence on product-market fit.

## 11. Founder Interview Questions

1. How does Primer technically work--does the agent operate against the customer's live product (authenticated), a static clone of the product UI, or a purpose-built demo sandbox? How does the agent understand the product's navigation structure and feature set--through indexing, through demonstration, or through integration with the product's own API?

2. The featured demos include Figma, Lovable, Polymarket, and Gamma--are these paying customers, design partners, or showcase examples? For any that are paying, what engagement metrics have they seen such as demo completion rates, downstream conversion lift, or onboarding activation improvement?

3. Navattic and Reprise have been selling interactive demo tools for multiple years and have established customer bases. What has been your direct experience competing against them in deals, and where does a Primer demo concretely outperform a well-authored Navattic experience?

4. How much setup work does Primer require from a new customer to get their first demo live? Is there a self-serve path, or does every implementation require hands-on work from the Primer team?

5. The product scope covers sales demos, onboarding, and support. Which use case has generated the strongest pull from customers so far, and which do you believe will drive the majority of ACV at $10 million ARR?

6. Chris, your background spans PM, engineering, BCG consulting, and Dapper. What was the specific insight or customer conversation that led you to build an AI demo agent rather than a better version of the existing interactive demo tools?

7. As AI vision and agent capabilities improve, a well-prompted general-purpose agent could theoretically navigate any product interface and provide a demo without a specialized tool. What is Primer's defensibility against this commoditization risk?

8. Staging is a known challenge in demos--the demo account needs to have the right data, the right features enabled, and the right state to showcase the product effectively. How does Primer handle demo environment management, and what happens when a live product update breaks the demo flow?

9. You are a solo founder at F25 with a product requiring both deep technical infrastructure and active enterprise sales. What is your plan for the founding team, and what is the most important hire you need in the next six months?

10. PLG-native founders sometimes resist adding a demo layer because they believe the product should sell itself through free trials. How do you make the case to a PLG-oriented founder that a Primer demo creates meaningful conversion lift rather than being a crutch for a product that has not achieved sufficient self-serve clarity?
