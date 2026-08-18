# Rivet - Investment Memo

**Company:** Rivet
**Batch:** F25 (Fall 2025)
**Stage:** Early
**Location:** San Francisco, CA
**Tagline:** Visual editor to design in production code
**Website:** https://rivet.design/

---

## 1. Industry Reality and Underlying Pain

There is a persistent and expensive chasm between what product designers create in Figma and what engineers ship in code. This gap -- often called the design-engineering handoff -- is one of the most well-documented sources of waste and friction in software product development. Designers produce pixel-perfect mockups in isolation from the codebase. Engineers interpret those mockups and rebuild them from scratch in code, making judgment calls about spacing, typography, color, and interaction that may or may not match the designer's intent. The designer reviews the implementation, identifies discrepancies, files tickets, and the cycle repeats. Teams spend 20-40% of their front-end engineering time on this translation layer rather than on novel functionality.

The deeper dysfunction is organizational: designers are trained to express intent through static or prototype artifacts, not live production code. They lack the access and tooling to directly modify what users actually see. The result is that design iteration is throttled by engineering bandwidth, and the feedback loop between design intent and user experience is slow, indirect, and lossy.

---

## 2. Why This Problem Deserves a Company Now

The design-engineering gap has existed for decades. What has changed in 2025 is that AI coding agents -- Cursor, Claude Code, GitHub Copilot, OpenAI Codex -- have made it feasible for a non-engineer to direct code changes in natural language. The missing layer was not the AI model's ability to write correct front-end code; it was a workflow layer that lets a designer specify design intent, review multiple options simultaneously, and commit a winner without understanding the underlying implementation.

Rivet's timing argument is that the proliferation of AI coding agents has created a new surface -- the agent's tool interface -- that a purpose-built design workflow layer can occupy. Rather than needing designers to learn to code, Rivet lets the designer direct a coding agent through a design-native interface, installed as an MCP server or CLI tool alongside whichever agent the team already uses.

---

## 3. What Customers Did Before

Before Rivet, designer-to-engineer translation was managed through three mechanisms. First, Figma with manual handoff: designers create specs, engineers implement by hand -- fast for simple changes, slow and error-prone for complex layouts, entirely dependent on engineering capacity. Second, visual website builders (Webflow, Framer): designers use no-code tools that generate code, but these tools are disconnected from production codebases and create a separate, unmaintained artifact. Third, design systems and component libraries: mature teams encode design rules into reusable components, reducing some friction, but requiring upfront investment and leaving bespoke implementation work on engineers.

None of these let a designer directly modify production code and review the output before it ships.

---

## 4. Product Mechanics

Rivet is a CLI tool and MCP server that installs alongside a designer's existing AI coding agent (Cursor, Claude Code, Claude Desktop, Codex CLI). When the user asks for UI changes, Rivet instructs the agent to generate multiple variants -- typically 2-5 distinct directions -- in parallel. Each variant is built in an isolated copy of the project, so the production codebase is never touched during generation.

A browser window opens showing live previews of all variants running as real application instances, not static screenshots. The user compares them side-by-side, provides feedback on individual directions, and either regenerates a specific variant or commits the winner. The commit step writes the chosen variant's changes into the real project as a standard code diff, reviewable through normal git workflow.

Rivet integrates design context from external sources -- Pinterest boards, websites, reference videos -- allowing designers to communicate aesthetic intent rather than specifying pixel values. Supported frameworks: Next.js, Vite, Create React App, Remix, SvelteKit, and static HTML.

The MCP interface exposes three tools: rivet_status (session state), rivet_variants (drives the variant lifecycle), and rivet_design_context (gathers design context from URLs). The CLI offers the same functionality for non-MCP workflows.

---

## 5. Key Wedge and Differentiation

The key wedge is the multi-variant parallel comparison workflow. Every other AI coding tool gives the user one answer and asks them to evaluate it in isolation. Rivet gives three to five simultaneously running live options and makes the comparison experience the core of the product. This aligns with how design decisions are actually made -- designers rarely know in advance which direction is right; they need to see options to develop a preference.

The differentiation relative to using Cursor or Claude Code directly: (1) the isolation model -- no risk of corrupting the working codebase during exploration; (2) the comparison UI -- a browser-based, live-preview side-by-side interface purpose-built for design evaluation; (3) design context integration -- visual references from Pinterest, websites, and videos that a coding agent alone cannot process in context; and (4) agent-agnostic architecture -- Rivet works across Cursor, Claude Code, Claude Desktop, and Codex, adding value regardless of which agent the team standardizes on.

The founder (Sam Gorman) has a rare combination: Stanford product design and CS, early engineering leadership at Snorkel AI, and a consumer app he grew to 100,000+ users. The ability to think in both design and engineering terms is essential for credibility with designers skeptical that an engineering-built tool understands their workflow.

---

## 6. Customer Profile

The primary customer is a product designer at a design-led startup or growth-stage company frustrated by the slow engineering queue who wants direct agency over the shipped product. Secondary customer is a design engineer or front-end engineer who wants to explore design directions faster than writing each variant manually.

"Design-led companies in YC are Rivet customers" is the stated positioning -- a defensible early beachhead. YC companies are disproportionately design-forward, move fast, have small teams where designers are often expected to ship directly, and are accessible to a YC-affiliated founder. The buyer is typically the individual designer or a founding team with design as a core competency. Land is self-serve (npm install), keeping acquisition lightweight.

---

## 7. Business Model and Pricing

No public pricing details are available. The most likely model is freemium at the individual level, with team or seat-based subscription pricing that includes a compute allowance.

The fidelity tiers in the product design (low/medium/high, where high uses frontier-model authorship and takes longer) suggest a natural pricing axis: higher-fidelity variants cost more compute and could be monetized through usage limits or premium tier access. Enterprise pricing would likely combine seats plus compute volume, with design context management and integration support as premium features.

The agent-agnostic positioning protects against platform risk from any single coding agent vendor changing pricing or API access.

---

## 8. Competitive Landscape

**Design-to-code tools:** Builder.io, Webflow (via Devlink), Locofy, Anima. These operate on Figma files and produce standalone code rather than modifying live production codebases -- a meaningfully different positioning.

**AI coding agents with design awareness:** Cursor, Claude Code, GitHub Copilot. These are Rivet's distribution partners, not competitors -- Rivet installs alongside them and enhances rather than replaces their capability.

**v0 by Vercel:** Generates React component code from text descriptions with a visual preview. Closest functional analog, but targets generating components from scratch, not modifying existing production apps, and is tied to Vercel's ecosystem. If Vercel expands v0 to support modifying existing app codebases with multi-variant comparison, the competitive threat becomes significant.

---

## 9. Expansion Path

The natural expansion is from individual designer tool to team design system. Once Rivet proves workflow adoption with individual users, the expansion lever is making the comparison and commit workflow a shared team experience -- design reviews conducted in Rivet rather than in Figma review or Loom recordings. This creates stickiness beyond individual seat pricing.

Product expansion could include: persistent design context libraries (team-shared boards of reference material), integration with design tokens and component libraries so variant generation respects existing design system constraints, and design QA tooling that flags when committed changes deviate from design system rules.

Being an early, well-integrated MCP partner for the major agent platforms creates distribution leverage as the agent ecosystem matures.

---

## 10. What Is Missing from Public Data

Critical unknowns: (1) pricing -- no public pricing page, monetization model unclear; (2) customer data -- the YC launch claims "design-led companies in YC are Rivet customers" but provides no retention, NPS, or revenue metrics; (3) team -- Sam Gorman appears to be sole founder with no other team members mentioned, raising execution risk for a product with significant infrastructure complexity; (4) AI cost structure -- running multiple isolated project environments simultaneously with frontier-model generation is expensive; unit economics depend heavily on efficient infrastructure management; (5) framework support limitations -- current list excludes Vue, Angular, and other popular frameworks, potentially limiting near-term addressable market.

---

## 11. Founder Interview Questions

1. What is the current usage and retention picture -- how many weekly active users, what percentage return for a second session, and what does the "aha moment" look like in the first session based on your analytics?

2. The multi-variant parallel build is technically complex infrastructure. What is your current cost per variant generation run, and at what usage level do the unit economics break even against compute costs?

3. Your positioning is "design-led companies in YC." How do you expand beyond that beachhead -- is the motion repeatable with design-forward companies outside YC, and have you run any experiments with customers not in your immediate network?

4. v0 by Vercel has strong distribution through the Next.js ecosystem and is moving toward supporting existing codebases. How do you think about the competitive threat from Vercel, and what specifically would a designer get from Rivet that they cannot get from v0?

5. You support Cursor, Claude Code, Claude Desktop, and Codex CLI. Which agent generates the best output for design work, and have you observed meaningful quality differences in variant output across agents that affect user preference?

6. The fidelity tiers (low/medium/high) suggest a cost and quality spectrum. In practice, what do customers choose, and what is the quality difference between low and high fidelity variants that justifies the premium?

7. Design context from Pinterest boards and reference URLs is a compelling differentiator. How much does that context actually improve variant quality in practice, and do designers use it consistently or is it an occasional feature?

8. What does the typical onboarding look like -- from npm install to the first committed variant -- and where do users drop off most often in that flow?

9. You are currently solo. What does the team look like in six months, and how are you thinking about which function -- engineering, design, GTM -- to hire first?

10. The agent ecosystem is consolidating rapidly, with major coding agents releasing built-in design features. If Cursor or Claude Code ships a native multi-variant design workflow in 12 months, what is your response strategy and where does your defensible moat lie?
