# Investment Memo: Makeasite (YC S22)

**Tagline:** Create sites with just a prompt
**Batch:** Summer 2022
**Stage:** Seed / post-YC (4+ years operating)
**Team Size:** 2
**Location:** Orlando, FL
**Website:** makeasite.io

---

## 1. Industry Reality and Underlying Pain

Every new software product begins with the same tax: weeks of infrastructure setup before any product-specific code gets written. Authentication, database schema, billing integration, analytics instrumentation, deployment pipeline -- these are solved problems that every team rebuilds from scratch. For a two-person founding team or a solo developer trying to validate an idea, this boilerplate cost is not just a time sink; it is a competitive disadvantage. The time spent wiring up Supabase to Stripe to Google Auth to PostHog is time not spent talking to customers or building the product differentiation that will determine whether the idea works.

The pain has two faces: the pure infrastructure setup cost (solved by starter kits and templates), and the ongoing development iteration cost (debugging a database query, wiring up a new API endpoint, tracing a frontend error). AI coding assistants have proven valuable for the second problem but are typically sold as standalone tools that assume the project is already set up -- they are editors, not launchers.

---

## 2. Why This Problem Deserves a Company Now

Makeasite was founded in S22 -- before the current AI-assisted development wave. The company anticipated a market that has since exploded: AI-assisted web development for non-traditional developers (founders who can prompt but not architect, designers who can code but not deploy, solo hackers who understand product but not DevOps).

The category has been dramatically validated since 2022 by Lovable (formerly GPT Engineer), Bolt.new, v0 (Vercel), and Cursor, collectively attracting hundreds of millions in funding and tens of millions of users. The underlying demand is real and large: there is a massive population of people with software product ideas who are blocked by infrastructure and tooling complexity.

Makeasite's specific positioning -- a working SaaS template pre-integrated with production-ready tooling, plus an AI assistant that knows your stack -- addresses a specific slice of this market: technical founders who want something beyond a drag-and-drop no-code tool but less than a full custom codebase.

---

## 3. What Customers Did Before

Developers and founders trying to launch SaaS products quickly have historically turned to:

- **Open-source boilerplate repositories:** create-next-app, t3-stack, supastarter, Shipfast, and similar community-maintained templates. Free but require manual configuration and debugging to get each integration working together.
- **Template marketplaces:** Purchased SaaS starter kits from Gumroad or individual creators. Static -- no AI assistant, no built-in intelligence, no ongoing support.
- **Full-stack AI coding assistants (Cursor, GitHub Copilot):** Excellent for editing within an existing project but do not handle initial setup or provide a pre-integrated stack.
- **No-code / low-code tools (Webflow, Bubble, Framer):** Good for content sites and simple apps, but hit a ceiling quickly for complex SaaS features.
- **Hiring a developer:** Expensive, slow, and often over-engineered for the validation stage.

The unmet need is the intersection: a starting point that is already production-ready, combined with an AI assistant that understands the specific opinionated stack it set up.

---

## 4. Product Mechanics

Makeasite provides a **pre-configured Next.js SaaS template** integrated with four production services: Supabase (database and auth backend), PostHog (product analytics), Stripe (billing), and Google Auth (OAuth). The integration means these services are wired together out of the box -- database schemas are set, auth flows are implemented, billing webhooks are configured.

On top of the template, Makeasite provides an **AI coding assistant** with six capabilities: editing files across the project, managing the database (creating migrations, running queries, inspecting logs), debugging frontend errors without manually opening browser consoles, searching across the codebase conversationally, pulling in external context (web search, content scraping, screenshots), and snapshotting / rolling back project state.

The intelligence of this assistant is context-specific: because it was initialized with the Makeasite template, it already knows how Supabase is configured, how Stripe webhooks are handled, and how PostHog is instrumented -- eliminating the overhead of explaining the codebase to a generic AI assistant.

The positioning is launch in days, not months -- the template eliminates the setup tax, and the assistant eliminates the ongoing debugging and iteration overhead.

---

## 5. Key Wedge and Differentiation

Makeasite's structural differentiation claim is **stack-aware AI assistance**: the coding assistant is pre-loaded with knowledge of the specific integrations and conventions of the Makeasite template, making it more immediately useful than a generic AI assistant that must infer project structure from context. This is analogous to the advantage that framework-specific tools (Rails generators, Django admin) have over generic code editors.

However, this differentiation is narrow. The specific integrations chosen (Supabase, PostHog, Stripe, Google Auth) represent one opinionated stack among many valid alternatives. A developer who wants Prisma instead of Supabase, or Segment instead of PostHog, gets no benefit from Makeasite's stack-awareness.

A second potential differentiation is **time to revenue**: by bundling billing (Stripe) out of the box, Makeasite targets founders who want to charge customers on day one. This is a small but meaningful segment -- founders building paid products from the start rather than growing first.

---

## 6. Customer Profile

**Primary:** Solo technical founders, indie hackers, and small founding teams (1-2 people) who know how to write code but want to skip infrastructure setup. Likely working on a SaaS idea as a side project or in early-stage validation. Budget-conscious -- may be self-funding or pre-revenue.

**Secondary:** Non-technical or semi-technical founders who have enough technical background to understand what they are building but need AI assistance to implement it. These users get more value from the AI assistant but face higher risk of hitting limitations.

**Tertiary:** Early-stage startup teams that have raised a small pre-seed and want to move fast to an MVP without hiring infrastructure engineers immediately.

The customer is not an enterprise engineering team, not a professional developer building custom software, and not a business owner with no technical background (who would use Webflow or Squarespace).

---

## 7. Business Model and Pricing

Pricing is not disclosed publicly. Based on comparable products:

- **Subscription model (most likely):** Monthly or annual fee for access to the AI assistant and template. Comparable products range from $20-$100/month for individuals.
- **One-time purchase:** Some template businesses sell as one-time fee plus optional support subscription. This limits recurring revenue but reduces friction.
- **Per-project or per-seat:** Possible for team use cases.

The economic challenge is that the core template (without the AI assistant) is essentially a free commodity -- the open-source community produces comparable starting points. The value add is the AI assistant, which has ongoing compute costs. Pricing must justify the assistant's inference costs while being accessible to indie developers with small budgets.

---

## 8. Competitive Landscape

This is the most competitive category in AI tools, with well-funded incumbents:

- **Lovable (formerly GPT Engineer):** $60M+ raised, viral growth, full-stack web app generation from prompts. Broader scope than Makeasite.
- **Bolt.new (StackBlitz):** Browser-based full-stack AI development, extremely fast iteration, large developer community.
- **v0 (Vercel):** AI-powered UI component generation tightly integrated with the Vercel deployment ecosystem. Strong for Next.js users -- overlaps directly with Makeasite's stack.
- **Cursor:** AI-first code editor with deep codebase understanding. Not an opinionated template product but attacks the same underlying workflow.
- **Replit:** Online IDE with AI assistance, hosting, and deployment. Broader audience.
- **Webflow / Framer:** No-code website and app builders with strong design capabilities. Lower ceiling on complexity but large existing user bases.
- **SaaS boilerplate marketplaces (Shipfast, etc.):** Compete directly with the template component.

Makeasite is the smallest and least capitalized player in this landscape. The key risk is that Lovable, Bolt, or v0 ships a pre-configured template feature that eliminates Makeasite's specific advantage.

---

## 9. Expansion Path

The natural expansion paths are constrained by competitive dynamics:

- **Additional stack configurations:** Offer multiple opinionated stacks to broaden the target customer base. Each new stack requires maintaining a new template and teaching the AI assistant its conventions.
- **Deeper AI assistant capabilities:** More sophisticated code generation, test writing, deployment automation, CI/CD pipeline setup.
- **Collaborative features:** Multiple developers working on the same project, moving Makeasite toward a team tool.
- **Deployment and hosting:** Own the deployment layer to capture more of the value chain and increase stickiness.
- **Vertical SaaS templates:** Pre-built templates for specific use cases (e-commerce SaaS, analytics dashboards, scheduling apps).

The existential strategic question is whether Makeasite survives as a standalone product or becomes a feature of a larger platform. An acqui-hire or strategic acquisition by Vercel, Supabase, or a major AI coding assistant is a plausible exit scenario.

---

## 10. What Is Missing from Public Data

- No traction metrics disclosed. The company has been operating for 4+ years post-YC (S22), which is unusually long for a two-person team without disclosed growth. This raises questions about revenue scale.
- The YC launch listed is Cadence: Your AI-powered running coach -- a completely different product. This suggests the company has pivoted at least once significantly, and the current SaaS builder product may be a relatively recent iteration.
- No pricing page, no user testimonials, no case studies. The public website is sparse.
- Competitive differentiation is not clearly articulated on the website relative to Lovable, Bolt, and v0.
- It is unclear whether the founder (Neo Cho) has relevant prior experience in developer tools, SaaS infrastructure, or AI.

---

## 11. Founder Interview Questions

1. You are in the S22 batch, which means you have been operating for over four years. Your YC launch was for Cadence: Your AI-powered running coach -- a completely different product. Can you walk me through the product evolution: what did you start building, why did you pivot, and what drove you to the current SaaS builder concept?

2. What are your current metrics -- monthly active users, MRR, and net revenue retention? The company has been operating long enough that I would expect meaningful scale, but nothing is disclosed publicly.

3. Lovable, Bolt.new, and v0 are well-funded and moving fast in AI-assisted web development. What do you have that they do not, and what happens to your product if one of them ships a pre-configured SaaS template feature?

4. Your product is built around a specific opinionated stack: Next.js plus Supabase plus PostHog plus Stripe plus Google Auth. What research determined this was the right stack to bet on? How many potential customers have ruled Makeasite out because they want a different stack?

5. The AI assistant's stack-awareness is your core differentiation claim. How does this work technically -- is the assistant pre-prompted with documentation for each integration, is it fine-tuned, or does it have some other mechanism for knowing how your specific template is configured?

6. You are a two-person team based in Orlando. Most developer tool companies are clustered in SF/NYC/London, which affects distribution (conferences, community, press, recruiting). How has your location affected growth, and have you considered relocating?

7. What is your primary customer acquisition channel today, and what is the cost to acquire a paying customer? Is it content marketing, SEO, community (Twitter/Hacker News), paid ads, or something else?

8. The create sites with just a prompt tagline is your YC description, but your actual product appears to be more of a developer-oriented SaaS starter kit with AI assistance -- which requires technical knowledge to use. Who is actually using the product, and does the tagline match the real user?

9. What would it take for a larger company (Vercel, Supabase, GitHub, or a major AI coding assistant) to build your product as a feature? Have you had conversations with any of these companies about partnership or acquisition?

10. In a crowded category with significantly better-funded competitors, what is the realistic path to a venture-scale outcome -- are you building toward a large independent company, an acqui-hire, or a feature acquisition by a larger platform?
