# Unlayer -- VC Investment Memo

**Batch:** W22 | **Stage:** Growth / Scaling | **Team:** 35 | **Location:** San Francisco, CA
**Tagline:** AI-powered content creation infrastructure for apps

---

## 1. Industry Reality and Underlying Pain

Every SaaS company that sends email, manages customer communications, or enables users to publish content faces the same build-versus-buy decision: build a content editor from scratch, or buy one and embed it. Building from scratch is a two-to-twelve-month engineering project that produces a mediocre editor, requires ongoing maintenance, and takes engineers away from the core product. Buying means accepting a tool that was not designed for your product's UX, brand, or workflow.

The pain is acute because the expected quality bar for email and content editors has risen dramatically. Users who have experienced Figma, Notion, or Canva expect a modern, intuitive editor with drag-and-drop blocks, responsive preview, template management, and AI assistance. Shipping a clunky HTML textarea is no longer acceptable. Yet the engineering cost of building a modern content editor -- managing block schemas, rendering across email clients, handling PDF export, and supporting collaborative editing -- is enormous relative to the value it adds to most SaaS products.

Unlayer's bet is that this build-versus-buy decision has a clear right answer for the majority of SaaS companies, and that Unlayer is the right answer. The company frames this as content creation infrastructure -- a term that positions it as a utility layer (like Stripe for payments or Twilio for SMS) rather than a feature-competitive product.

---

## 2. Why This Problem Deserves a Company Now

The market timing argument has two parts.

First, the complexity of content creation tools has increased significantly as AI has entered the editor. A year ago, an email builder meant drag-and-drop blocks. Today, users expect AI-assisted copywriting, translation, personalization, and content generation directly in the editor. Building this internally now requires not just an editor team but an AI integration team. The engineering cost of a competitive content creation experience has gone up, which widens the build-versus-buy gap in Unlayer's favor.

Second, the API economy has normalized embedding external infrastructure in SaaS products. A developer who would have felt uncomfortable embedding an external editor five years ago (for reasons of data control, UX consistency, or vendor dependency) is now comfortable with third-party embeds as a standard architecture pattern. Unlayer benefits from the broader normalization of the embedded third-party widget as a legitimate product component.

The company's traction -- 1,000+ SaaS brands, SOC 2 Type II, Fortune 500 customers -- suggests this reasoning has been validated by the market. The question at this stage is not whether the market exists but how large it is and how defensible Unlayer's position within it.

---

## 3. What Customers Did Before

SaaS companies building email, page, or document editors have historically had four paths:

**Build from scratch.** The most common choice for companies that can afford it. Results in a custom editor that is tightly integrated with the product but requires 6-18 months of initial development and ongoing engineering maintenance. Keap reportedly saved a year of development time by switching to Unlayer -- suggesting that from-scratch timelines at established companies are in the 12-month range.

**License an incumbent editor SDK.** Products like Quill, Slate, TipTap, and Draft.js provide rich text editing primitives, but these are general-purpose text editors, not email/page/document content builders with block schemas, responsive preview, and template management. Using these requires significant extension work to reach feature parity with what Unlayer offers.

**Embed a competitor.** Bee Free (beefree.io), Stripo, and MJML-based solutions offer email builder embeds. These are the closest direct competitors. Unlayer's advantages over this incumbent set are breadth (email + page + popup + document in one platform) and its developer-first API surface.

**Accept a degraded editor.** Many SaaS products that cannot prioritize editor development simply ship a basic textarea or a simplified version of a third-party tool. This creates user experience debt that eventually forces a rebuild decision.

---

## 4. Product Mechanics

Unlayer is built around seven composable primitives:

**Visual Builders:** Four distinct drag-and-drop editors -- email, page, popup, and document -- each with the appropriate layout constraints, block types, and export formats for the target medium. A single JSON design schema works across all four builders, reducing integration complexity for customers that embed multiple editors.

**Templates:** A template management layer that allows teams to create, lock, version, and reuse branded templates across their product. Locking prevents end users from breaking brand-compliant designs.

**AI Workflows:** An AI assistance layer embedded within the builder -- not a separate product. Users can generate, rewrite, improve, personalize, and translate content at the block, section, or document level without leaving the editor.

**Media and Assets:** Upload, organize, and reuse images and files inside the builder. An integrated asset library reduces the friction of content creation for teams that work with recurring brand assets.

**Export and Generation:** Export to HTML, PDF, image, plain text, and ZIP -- either client-side or server-side. Critical for email use cases, where the output must render correctly across dozens of email client environments with inconsistent HTML support.

**Elements:** React, Angular, and Vue components that render to email, web, or PDF. This is the code-first track for developers who want component-level control rather than visual editor control. Elements is open-source.

**Developer Platform:** SDK, CLI, agent skills, events, and REST APIs for extending the platform. The developer surface is the moat: it enables the product to be integrated deeply into customer architectures rather than remaining a shallow feature embed.

---

## 5. Key Wedge and Differentiation

**Breadth across content types is the primary wedge.** Most competitors serve one content medium -- email builders are email builders, page builders are page builders. Unlayer serves email, pages, popups, and documents from a single platform with a shared JSON schema. A customer who starts with email builder integration has a clear path to adding page builder and popup builder without switching vendors or re-integrating.

**SOC 2 Type II is the enterprise sales enabler.** Regulated industries (financial services, healthcare, government) cannot use vendors that have not completed a formal security audit. SOC 2 Type II certification opens enterprise deals that competitors without it cannot win.

**1,000+ platform customers is a compounding distribution advantage.** Each platform customer that embeds Unlayer exposes Unlayer's capabilities to their end users. If those end users become platform builders themselves, they have prior Unlayer experience that makes them likely to embed it. This is a subtle but real network effect on awareness.

**Founders' long tenure (founded 2017, YC W22) signals the product is genuinely hard to build.** A company that has been working on this problem since 2017 has accumulated eight years of edge case handling, email client compatibility testing, and customer feedback integration. This is a moat that cannot be replicated quickly.

---

## 6. Customer Profile

Unlayer's customer profile is a SaaS company or developer team that:
- Has a product that includes email sending, page publishing, popup management, or document generation as a feature
- Has evaluated building the editor from scratch and concluded the build cost is not worth it
- Has developers who can complete an SDK integration in a few days

The customer is the developer or product team making the build-versus-buy decision, not the end user who will use the editor. This is a B2D (business-to-developer) sales motion.

Named customer examples include Keap (CRM/marketing automation), Hive (project management with email marketing), TargetBay (e-commerce marketing), Perfit (e-commerce), and TalleFlow (document automation). The common thread is a product where content creation is a feature, not the core.

---

## 7. Business Model and Pricing

Unlayer has a freemium model with five tiers: Free, Launch, Scale, Optimize, and Enterprise. Add-on credit packs are available for AI credits, export credits, inbox preview credits, and bandwidth credits, starting at $50/month and scaling to $2,000/month.

The pricing structure is usage-based at the feature level (AI and export credits) layered on top of a seat/tier subscription. This is appropriate for an infrastructure product where usage varies widely across customer types.

Enterprise pricing includes custom SLAs, dedicated CSM, technical account manager, on-premise deployment, and implementation support. The on-premise option serves the most security-sensitive enterprise customers (financial services, healthcare) who cannot put data in a third-party cloud.

The business economics of an embedded SDK product are attractive: high switching costs (a developer integration is costly to replace), recurring subscription revenue, and a natural expansion motion as customers grow their usage and add additional content types.

---

## 8. Competitive Landscape

**Bee Free (beefree.io):** The most direct email builder SDK competitor. Primarily focused on email with a long track record. Unlayer's advantages are broader content type coverage, a more modern developer API surface, and competitive AI integration. Bee Free's advantages are brand recognition in the email builder market and longer customer relationships.

**Stripo:** Another email template builder with an embed offering. More focused on the template design use case than the full SDK embed use case.

**Froala, TipTap, Quill:** Rich text editors that require significant extension to serve as email/page/document builders. These compete at the lower end of the market and do not meaningfully overlap with Unlayer's target customer.

**BuilderIO, Webflow (via Editor API):** Page builder platforms with embed or API capabilities. These primarily serve the web/CMS use case and do not cover email or document. Not direct competitors for the full Unlayer surface.

**Custom builds:** The eternal competitor. Every customer who builds their own editor rather than buying Unlayer is a lost sale. The 12-month development time estimate from the Keap case study suggests the cost of custom builds is high enough that the competitive case should be easy to make -- but the we-will-build-it-ourselves objection remains the most common.

---

## 9. Expansion Path

**Near-term:** Continue expanding the AI workflow capabilities within the builder. AI-assisted personalization (generating different email variants for different audience segments), AI-powered translation (critical for global SaaS products), and AI layout suggestions are natural extensions that raise the value of the platform for every embedded customer.

**Medium-term:** Agent skills (already mentioned in the developer platform) represent a significant expansion path. If Unlayer's builders can be driven programmatically by AI agents -- not just by human users -- then the platform becomes relevant for AI content workflows, not just human-driven creation. This is the correct direction for the post-agent world.

**Long-term:** The natural ceiling for an embedded content creation platform is becoming the infrastructure layer that all content creation runs on -- the Stripe for editors, not just the tool that 1,000 companies have embedded. Reaching 10,000 platforms and the end users they serve would make Unlayer a significant infrastructure business. The path there runs through developer community investment, open-source components (Elements is already open-source), and enterprise expansion.

---

## 10. What Is Missing from Public Data

- ARR and growth rate: No revenue figures are public. The 1,000+ customer claim is a count, not a revenue signal -- 1,000 free-tier customers is very different from 1,000 paying customers.
- Customer concentration: Whether revenue is distributed across the customer base or concentrated in a few large enterprise contracts is not disclosed.
- Net revenue retention: Whether existing customers expand their Unlayer usage over time (adding content types, upgrading tiers, buying add-on credit packs) is the most important growth metric for an infrastructure product.
- Competitive win rate against Bee Free: Since Bee Free is the most direct competitor, the win/loss rate in competitive deals is informative but not public.
- AI feature adoption: Whether customers are actually activating and using the AI workflow features at meaningful rates is not disclosed.
- Pricing specifics: The pricing page lists tier names but not dollar amounts, making it impossible to estimate ACV from public information.

---

## 11. Founder Interview Questions

1. You have 1,000+ SaaS brands on the platform. What is the breakdown between free-tier, paid, and enterprise customers? What is the average ACV, and what does a typical expansion path look like from free to paid to enterprise?

2. The Keap case study says they saved a year of development time by switching to Unlayer. What is the typical cost of switching away from Unlayer -- how hard is it to rip out an embedded Unlayer instance and replace it with a competitor or a custom build?

3. You added AI workflows to the builder. What percentage of your active customers are using the AI features, and what is the impact on retention and expansion revenue for customers who activate AI versus those who do not?

4. Bee Free is your most direct competitor for email builder embeds. In competitive deals where a customer is evaluating both Unlayer and Bee Free, what are the deciding factors, and what is your current win rate?

5. The Elements product (open-source React/Angular/Vue components) is positioned as a code-first track. What is the conversion rate from free Elements users to paid SDK customers, and how does Elements function as a top-of-funnel mechanism?

6. You mention agent skills in the developer platform -- the ability to drive the editor programmatically via AI agents. What does this look like in practice today, and where do you see AI agent-driven content creation going in the next two years?

7. You have been working on this since 2017 -- seven years before your YC batch. What held back growth in the 2017-2022 period, and what specifically changed that made the business take off enough to apply to YC?

8. On-premise deployment is listed as an enterprise feature. How many of your enterprise customers are running on-premise versus cloud-hosted, and what does the on-premise support model look like for a 35-person remote team?

9. Your content builders use a shared JSON design schema across email, page, popup, and document. Does this schema constraint limit what you can build for each individual medium? What tradeoffs have you made to maintain schema consistency?

10. The market for embedded content builders is real but not enormous. What is your estimate of the total addressable market, and what would need to be true for Unlayer to become a billion-dollar business?
