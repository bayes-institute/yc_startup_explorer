# Investment Memo: Polymet

**Batch:** S24 | **Stage:** Early | **Location:** Istanbul, Turkey | **Team Size:** 3
**Tagline:** AI Product Designer
**Website:** https://polymet.ai

---

## 1. Industry Reality and Underlying Pain

Product design is one of the most expensive, scarce, and time-consuming functions in software development. A senior product designer in a major tech hub commands $120,000 to $200,000 per year, and junior designers still cost $70,000 to $100,000. Hiring cycles are long, onboarding is slow, and output is constrained by human bandwidth. The translation layer between a product manager's intent and an engineer's deliverable is fragile, lossy, and often ignored the moment code review begins.

The deeper problem is structural: design tools were built for designers. Figma, Sketch, and Adobe XD all assume a user who thinks spatially, understands component hierarchies, knows what a grid system is, and speaks fluent CSS. Non-designers are perpetually locked out of the design function or forced to produce rudimentary wireframes that need rebuilding from scratch before they go anywhere.

Early-stage startups frequently skip design entirely and ship ugly products, or burn $5,000 to $15,000 per month on freelance designers to patch gaps. Even at larger companies, design capacity does not scale proportionally with engineering headcount, creating a permanent bottleneck that slows product development.

## 2. Why This Problem Deserves a Company Now

Three forces have converged to make this moment specifically right.

First, large language models have crossed a threshold for spatial and syntactic reasoning. Generating consistent, production-quality React and Tailwind CSS from natural language was not reliably possible before GPT-4 class models. The quality bar moved dramatically in 2023 to 2024.

Second, the design-to-code gap has widened. Design systems are now sophisticated with tokens, components, and variants, and pixel-perfect implementation by engineers has become harder, not easier. AI that understands both the visual design intent and the code output constraints attacks a real translation problem.

Third, the market has developed a reference point for AI-generated interfaces through tools like v0 by Vercel, demonstrating that PMs and founders will accept and pay for this category. Polymet targets a more complete workflow including design iteration, collaboration, Figma export, and prototype sharing rather than just code generation.

The timing advantage is real: companies that establish the product designer workflow in 2024 to 2026 will accumulate training data, design system integrations, and switching costs that later entrants cannot easily replicate.

## 3. What Customers Did Before

Before Polymet, teams with no in-house designer had several painful alternatives. Freelance designers on Upwork or Toptal cost $50 to $150 per hour with 2 to 5 day turnaround per iteration and no continuity between sessions. Writing detailed design specs and handing them off to engineers produces results that require another revision round. Using Figma themselves means PMs and founders produce low-fidelity mockups that do not generate code. Paying expensive design agencies costs $10,000 to $50,000 for a project engagement with long feedback loops. Shipping without design creates technical and UX debt that compounds over time.

## 4. Product Mechanics

Polymet operates as a browser-based AI design environment. The user describes what they want in natural language, pastes a screenshot, or imports Figma frames. This is the zero-prior-design-skill entry point that differentiates Polymet from tools requiring visual proficiency.

Polymet produces a visual design and simultaneously generates the corresponding React and Tailwind CSS code. The dual output is the core value proposition: not just a mockup, but something an engineer can actually use.

Canvas mode lets users see the full project while Focus mode allows drilling into individual components for precise edits. Variations can be generated to explore different design approaches. Team members can co-edit in real time, leave comments, and communicate within the workspace. Multiple pages can be connected to simulate user journeys.

Outputs include repo export for production code, Figma export for teams that live in Figma, and image download. The model is trained on React, Next.js, and modern web technologies.

## 5. Key Wedge and Differentiation

Polymet's wedge is democratization of design creation rather than acceleration of existing designers. This is a different beachhead than tools like Galileo AI or Framer AI.

The target user is a non-designer: PMs, founders, engineers, sales teams. This expands the addressable market beyond roughly 4 million professional UX product designers globally to hundreds of millions of knowledge workers who have design tasks but not design skills.

Production code is the primary artifact. This means Polymet lives in the engineering workflow, giving it stickier adoption patterns than pure design tools. Team collaboration built in changes the procurement dynamic toward team seat licenses. Figma integration as a bridge reduces switching cost for teams that already have established design infrastructure.

## 6. Customer Profile

The primary ICP is early-stage startups (seed to Series A) with 1 to 5 engineers, no in-house designer, and a product manager or founder making design decisions by necessity. The secondary ICP is growth-stage companies (Series B+) with engineering teams that outpace design capacity.

Buyer characteristics: technical enough to appreciate production-ready code output; budget-constrained enough to see $200 to $500 per month as compelling relative to a $10,000 per month designer; fast-moving enough to need something in hours, not weeks.

## 7. Business Model and Pricing

Polymet operates a SaaS subscription model. Specific pricing tiers are not publicly disclosed. Based on comparable tools and Polymet's own documentation on pricing strategy, which explicitly recommends freemium to reduce PLG friction, the model likely includes a free tier as user acquisition, paid tiers at $20 to $50 per seat per month for individuals and $100 to $500 per month for teams, and custom enterprise pricing with a schedule-a-call flow.

Enterprise customers are opted out of AI training by default, suggesting data privacy is a meaningful enterprise requirement. The ROI case is straightforward: if Polymet saves a team 20 hours per month of designer time at $75 per hour blended cost, the savings are $1,500 per month against a subscription likely priced at $200 to $500 per month.

## 8. Competitive Landscape

The competitive field includes v0 by Vercel targeting engineers with chat-to-component generation, Framer AI targeting non-technical users for website building, Galileo AI serving designers through a Figma plugin, Locofy converting design-to-code from Figma for engineers, Builder.io combining visual CMS with code, and Webflow as a no-code website builder.

Polymet's specific gap: produces both visual design AND production code, targets non-designers, and enables team collaboration. None of the competitors do all three simultaneously. The closest competitor on the design-for-non-designers axis is Framer, but Framer produces websites and landing pages, not application interfaces with exportable component libraries.

The primary risk is v0 by Vercel, which has significant distribution advantage as part of the Vercel ecosystem. If Vercel adds a visual design layer to v0, it would compete more directly. Figma's own AI features are also evolving and could reduce the need for a separate tool.

## 9. Expansion Path

In the near term (0 to 18 months), the priority is deepening GitHub and Storybook integration to allow teams to import existing design systems and components, which is critical for Series B+ buyers with established infrastructure. Adding mobile design support for iOS and Android expands beyond web-only generation. Building a component marketplace where teams can share design systems creates network effects.

In the medium term (18 to 36 months), moving downstream into the design-to-production handoff with automated QA between design spec and shipped code attacks the implementation drift problem. Enterprise contracts with Fortune 500 design teams position Polymet as a design capacity extender. The Istanbul-based team has natural advantages in expanding into MENA and Eastern European markets.

Long-term, the data moat compounds: every design generated trains a model that produces better designs, attracting more users and generating more training data. A dataset of 1M+ designs with outcome data has significant proprietary value. Polymet is a credible acquisition target for Figma, Vercel, or Storybook.

## 10. What Is Missing from Public Data

Revenue and growth rate are not publicly available. The actual pricing tiers are only visible in the app. Retention and engagement data to determine whether the product is sticky enough for subscription renewal is unavailable. No public benchmark exists on whether generated React and Tailwind code is actually committed to production or requires significant rework; this is the most critical quality signal for the core value proposition. The depth of design system integration handling custom design tokens and brand-specific components is unclear. The fidelity of Figma export at a level professional designers find acceptable is unknown.

## 11. Founder Interview Questions

1. What is your current MRR, and what has the month-over-month growth rate been over the past six months?

2. What percentage of generated designs result in code that is committed to a production repository without modification, and how are you measuring this?

3. Who is paying you today? Describe your top five customers by revenue: company size, team composition, how they found you, and what they use Polymet for specifically.

4. When a user churns, what do they tell you? What is the primary reason customers do not renew, and how has that feedback shaped your product roadmap?

5. Figma has announced and is actively shipping AI design features. How do you think about your defensibility in 18 months if Figma reaches parity on your core workflow?

6. Your code output is React and Tailwind. How do you handle customers with design systems built on different frameworks such as Vue, Angular, Svelte, or proprietary component libraries, and what is your plan to support them?

7. The GitHub and Storybook integrations are mentioned as in-progress in your documentation. What is the current state, and what has been the technical barrier to shipping them?

8. You are a 3-person team in Istanbul. Walk me through how you are recruiting, how you divide product, engineering, and growth responsibilities, and what your hiring plan looks like for the next 12 months.

9. v0 by Vercel is deeply embedded in the Vercel and Next.js ecosystem and has strong distribution with engineers. What is your specific strategy to win customers who are already using v0, and where does your product demonstrably beat it?

10. What does your ideal Series A look like: how much are you raising, what milestone does it fund you to, and what is the specific metric you expect to hit that makes a Series B a straightforward conversation?
