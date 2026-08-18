# Investment Memo: NanoCorp
**Autonomous Companies Run by AI**
*YC Winter 2024 | Founded 2023 | San Francisco | 1 employee*

---

## 1. Industry Reality and Underlying Pain

The internet lowered the barrier to publishing; Shopify lowered the barrier to selling online; no-code tools like Webflow lowered the barrier to building a web presence. Each wave expanded the denominator of who could start a business. NanoCorp is betting on the next compression: from a non-technical person can start a business to a single prompt can start and run a business autonomously. The underlying pain is not a lack of tools -- it is the operational load of running a small business. Marketing, customer outreach, responding to inquiries, maintaining a website, managing a checkout flow, and basic bookkeeping collectively consume 40-60 hours per week for a solo operator. AI can now automate large portions of that, but current solutions require a technically literate founder to assemble and orchestrate them. NanoCorp targets the population of people who have a business idea but lack either the time or skill to build and run the operational machinery.

---

## 2. Why This Problem Deserves a Company Now

The technical prerequisites for autonomous business operation have only recently come together. Large language models in 2024-2025 can reliably execute multi-step tasks, send credible outbound emails, manage a product catalog, and respond to customer inquiries in a tone-consistent voice without constant human supervision. The combination of capable frontier models, robust browser automation, payment infrastructure APIs (Stripe), and deployable web hosting (Vercel) means the component parts for an autonomous company exist and can be wired together. NanoCorp's thesis is that the wiring itself is the product -- that non-technical users should not need to understand how any of those components work. The market timing argument is strong: this is a 12-24 month window before larger platforms (Shopify, Squarespace, Wix) ship their own AI-autonomous operation modes.

---

## 3. What Customers Did Before

Before NanoCorp, a solo entrepreneur wanting to automate their business operations faced three paths. First, hire freelancers or a VA (expensive, unreliable, requires management overhead). Second, use point solutions -- Mailchimp for email, Hootsuite for social, Tidio for chat -- and spend hours configuring and maintaining integrations. Third, hire a developer to build custom automation (cost-prohibitive for early-stage ventures). None of these options produced a system that proactively executes tasks without human initiation. The distinguishing feature of NanoCorp is the CEO agent that acts as a general-purpose orchestrator -- it does not wait to be prompted; it identifies what the business needs and queues tasks autonomously.

---

## 4. Product Mechanics

NanoCorp's core flow: a user inputs a prompt describing the business they want to create. The platform provisions a website (hosted on a nanocorp.app subdomain or custom domain), an email address, a Stripe-connected checkout, and a CEO agent. The CEO agent monitors business activity, identifies tasks (write a blog post, send an outreach email via Apollo, update product listings, respond to inquiries), and executes them autonomously using a credit system. Users can interact with the CEO agent via chat, review task logs, and watch activity on a live public dashboard showing all NanoCorp companies operating in real time.

Key product elements:
- **Live dashboard**: Public feed showing tasks executing across all active NanoCorp companies -- a transparency and social proof mechanism.
- **GitHub + Vercel integration**: Each company site is code-backed and deployable, with user access to both repos.
- **Stripe integration**: Checkout, subscription products, revenue reporting, and withdrawal flows built in.
- **Apollo integration**: Agents can use Apollo credits for outbound email prospecting.
- **Credit system**: Tasks consume credits; different tasks have different credit costs. Credits roll over between billing periods.
- **Dormancy model**: When a trial expires, the site stays up but agents pause -- a deliberate choice to preserve data and not delete abandoned companies.

---

## 5. Key Wedge and Differentiation

The wedge is radical simplicity: one prompt to launch a functioning business with a CEO agent. This is a fundamentally different positioning than tools that require configuration -- NanoCorp presents itself as a zero-learning-curve path to business autonomy. The live public dashboard is a clever differentiation move: it creates social proof (other people's AI companies are actually making revenue), transparency into what agents actually do, and a viral loop where successful companies attract attention to the platform. The 20% withdrawal fee on revenue is a strong alignment mechanism -- NanoCorp only earns when customers earn, creating a credible we-win-when-you-win narrative. The biggest differentiation risk is that the system's outputs are only as good as the underlying model capabilities for the specific business context.

---

## 6. Customer Profile

Primary ICP: aspiring micro-entrepreneurs who want to test a business concept without committing significant time or money; side-hustle operators who want to automate an existing small business; individuals curious about AI-driven business creation as a learning experience. The has-anyone-actually-made-real-revenue FAQ entry is telling -- it suggests the customer base currently skews toward experimenters rather than committed business operators. The $30/month entry price is positioned to be accessible to consumers, not enterprises. The single-founder team structure suggests this is designed as a high-volume, low-touch consumer or prosumer product.

---

## 7. Business Model and Pricing

Three revenue streams:
1. **Subscription**: $30/month (30 credits) with tiers up to $2,000/month (scaling credits). Monthly credits roll over.
2. **Revenue share**: 20% fee on all withdrawals from NanoCorp-hosted business earnings. This is the most interesting mechanism -- it creates direct economic alignment and scales with customer success.
3. **3-day free trial** with 3 lifetime credits and no credit card required -- a consumer SaaS freemium motion.

The credit model abstracts underlying AI compute costs and creates price opacity that benefits the platform. The 20% withdrawal fee is aggressive but defensible if the platform is generating revenue that would not otherwise exist. The business model is more consumer than enterprise and requires high volume across the user base to generate meaningful revenue at current price points.

---

## 8. Competitive Landscape

- **Shopify + AI**: Shopify has deep e-commerce infrastructure and is adding AI features rapidly. If Shopify ships autonomous agent operation, NanoCorp's moat evaporates for e-commerce use cases.
- **Polsia**: Referenced directly in NanoCorp's own pricing comparison page -- an explicit direct competitor in the autonomous business space.
- **Durable.co**: AI website builder with some automation features; narrower scope than NanoCorp.
- **Zapier / Make**: Established automation platforms adding AI; require more configuration than NanoCorp.
- **Naive** (also YC P25): Targets developers building agent infrastructure; adjacent but different ICP.

The most credible threat is platform incumbents (Shopify, Wix, Squarespace) shipping native AI agent features that automate the same tasks NanoCorp's CEO agent performs, at zero additional cost to existing subscribers.

---

## 9. Expansion Path

NanoCorp could expand in two directions. Horizontally: support more business types beyond digital products (service businesses, agencies, content creators). Vertically: deeper capabilities per business (inventory management, supplier relationships, social media management, ad buying). The most interesting long-term expansion is the autonomous company as a unit concept -- if NanoCorp becomes the platform where AI-run businesses are created and traded, it could become a marketplace for autonomous company assets. The live dashboard is an early signal of this network effect: it turns the platform into an observable ecosystem rather than a siloed tool.

---

## 10. What Is Missing from Public Data

- Number of active companies and active paying subscribers is not disclosed.
- Actual revenue generated by NanoCorp companies via Stripe (to assess the 20% withdrawal fee revenue stream) is unknown.
- Founder Pierre-Louis Biojout's primary affiliation is phospho (GenAI monitoring, backed by Elaia and YC) -- the relationship between NanoCorp and phospho is unclear. Is NanoCorp a pivot from phospho, a side project, or a separate entity?
- Team size is listed as 1 -- this raises questions about support, engineering capacity, and ability to handle platform reliability at scale.
- No disclosed funding beyond YC (typically ~$500K standard deal).
- The has-anyone-made-real-revenue FAQ is notable -- it suggests customer success stories may be limited or not well-documented.
- Credit cost per task type is not publicly specified, making it difficult to assess unit economics for customers.

---

## 11. Founder Interview Questions

1. What is the total cumulative revenue generated by all NanoCorp companies through their Stripe integrations, and what is the platform's net revenue from the 20% withdrawal fee to date?
2. What is the relationship between NanoCorp and phospho -- are they the same legal entity, is phospho winding down, or is this a parallel project, and how does running both affect your focus?
3. With a team of one, how do you handle platform reliability, customer support, and product development simultaneously -- and what does the operational model look like at 10x current user volume?
4. The has-anyone-made-real-revenue FAQ question suggests the answer may not be a resounding yes -- what is the most successful NanoCorp company by revenue, and what business category did it operate in?
5. The 20% withdrawal fee is your most interesting revenue alignment mechanism -- what percentage of active users actually withdraw revenue versus simply testing the platform, and what is the median withdrawal amount?
6. How do your agents handle regulatory exposure -- for instance, if a CEO agent sends outbound prospecting emails that violate CAN-SPAM, or creates products that infringe trademarks, what is NanoCorp's liability posture?
7. The live public dashboard shows all companies operating in real time -- what business types are actually seeing autonomous task completion that produces real economic value versus simulated activity, and can you walk us through a specific company P&L?
8. What is the churn rate after the 3-day free trial, and among paid subscribers, what is the 90-day retention rate -- is the product creating habitual users or one-time experimenters?
9. Shopify, Wix, and Squarespace are all shipping AI automation features -- how do you win against a free or low-cost AI agent tier from a platform where the user already has their business?
10. What does maximize revenues while trying to avoid bankruptcy mean mechanically for the CEO agent -- what optimization function is it running, and how does it balance short-term revenue tactics against brand or reputational risks for the business?
