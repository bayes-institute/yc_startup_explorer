# Investment Memo: Onlook

**Batch:** W25 | **Stage:** Early / Seed | **Category:** AI Developer Tools / Design-Dev Collaboration  
**Location:** San Francisco, CA | **Website:** https://onlook.com  
**YC Partner:** Aaron Epstein | **Team Size:** 4 | **GitHub Stars:** 25.8K+

---

## 1. Industry Reality and Underlying Pain

The gap between design and development is one of the oldest and most expensive coordination failures in software. A designer produces a Figma mockup. A developer interprets that mockup in code. The interpretation is imperfect. The designer reviews the implementation and finds it wrong. The developer makes corrections. The cycle repeats, sometimes dozens of times per feature, burning time, generating friction, and producing passive aggression between teams that should be collaborating.

The underlying cause is a translation problem: design lives in Figma (a pixel-manipulation tool that knows nothing about code), while production websites live in React components and Tailwind CSS classes. Every design decision requires a developer to implement it in code before a designer can see whether it actually looks right.

AI coding tools made this worse in an unexpected way: Cursor, Codex, and Claude Code can generate React components from a description, but the output is code, and designers are not reading code to verify whether the component looks right. The gap between AI writes code and designer can see and iterate on the result remains unbridged.

---

## 2. Why This Problem Deserves a Company Now

Three shifts created the right moment for Onlook:

- **React and Tailwind became the dominant web frontend stack.** The standardization of the web stack around React components and Tailwind utility classes made it possible to build a visual editor that works against real codebases rather than requiring a proprietary runtime.
- **AI code generation raised the cost of the design-dev gap.** As more code is AI-generated, the volume of frontend components that need design review has increased. Teams shipping 10x faster with AI tools need design iteration that keeps pace.
- **Figma’s limits are increasingly apparent.** Figma is excellent for static mockups but poor for interactive prototypes and impossible for production code. Design engineers are looking for tools that operate in production codebases rather than separate design files that always lag the real product.

The virality of Onlook’s launch: #1 Hacker News, #1 GitHub trending above DeepSeek, 25.8K GitHub stars within a W25 batch window. That is exceptional velocity and signals genuine product resonance.

---

## 3. What Customers Did Before

Teams bridging the design-dev gap used one of these approaches:

1. **Figma + developer interpretation.** The standard workflow. Designer exports Figma frames; developer interprets them in code; designer reviews the browser and gives written feedback; iteration continues. Typically 3-10 rounds of revision per feature.
2. **Figma Dev Mode.** Figma’s feature that provides CSS approximations for developers. Reduces some misinterpretation but does not allow designers to make changes directly.
3. **Webflow / Framer / Wix Studio.** Visual website builders with their own runtime. Useful for marketing sites but not for production React applications with custom components and complex state.
4. **v0 by Vercel / Builder.io.** AI-powered component generation from text prompts. Generates code from scratch but does not operate inside an existing codebase. Components do not inherit existing design tokens or component patterns.
5. **CSS editors in browser DevTools.** Developers tweak styles in Chrome DevTools to explore changes visually, then transpose the changes back into code. Tedious, not collaborative, not persisted.

None of these approaches allow a designer to directly edit a production React codebase visually. Onlook is the first tool that proposes to close this gap completely.

---

## 4. Product Mechanics

Onlook is a visual code editor that operates directly on React codebases styled with Tailwind CSS:

- **Visual canvas over real codebase.** Users open their actual React project in Onlook (not a Figma file, not a screenshot). They see a live visual rendering of their app on an infinite canvas and can select, drag, and style elements visually.
- **Bidirectional code sync.** Every visual change immediately writes the corresponding code change to the actual source files. No separate design artifact. The code is always the source of truth.
- **AI design assistance.** Onlook’s AI understands the existing React components, design tokens, and Storybook configurations in the project. Prompts generate code that matches the existing architectural patterns, not generic boilerplate.
- **Component library awareness.** The AI can reference the project’s existing component library (shadcn/ui, custom components) and generate new elements that extend existing patterns.
- **Global design system management.** Color palettes, typography, and spacing tokens can be managed centrally. AI applies them consistently when generating new components.
- **Collaboration features.** Real-time collaboration, custom domain publishing, and version history enable teams to work together in the tool.
- **Works with Next.js, React, Vite, Storybook, shadcn/ui.** Framework-agnostic within the React ecosystem.
- **Open source.** The full codebase is on GitHub. Engineers can audit, contribute, and self-host.

The key architectural insight is that Onlook does not create a parallel design file that requires synchronization. It operates on the actual codebase, making design drift structurally impossible.

---

## 5. Key Wedge and Differentiation

Onlook’s primary wedge is the positioning Cursor for Designers, a direct analogy to the most successful AI developer tool of the past two years. This positioning is strategically smart:

- **It is immediately legible to the target audience.** Engineers and designers who know Cursor understand immediately what Onlook is trying to be: AI assistance that operates in your real working environment, not a separate isolated tool.
- **Codebase awareness vs. generation from scratch.** Unlike v0, which generates code from a blank slate, Onlook’s AI reads and writes into the existing codebase. Generated code inherits existing patterns and respects the component library.
- **Network effects through open source.** 25.8K GitHub stars create community, contribution, plugin development, and distribution that is difficult for a closed-source competitor to replicate.
- **Design-to-code completeness.** Onlook is simultaneously a design tool (visual canvas, Figma-like interactions) and a development tool (real code output, CI/CD compatibility). This completeness eliminates the need for a handoff step.

---

## 6. Customer Profile

**Immediate ICP:** Design engineers, product designers with coding skills, and founding teams at startups where one person is both designing and building. These users feel the design-dev gap most acutely because they are trying to do both jobs themselves.

**Secondary ICP:** Small to medium product teams (5-30 people) where designers and developers work closely and want to reduce iteration cycles. The collaborative features make Onlook useful as a team tool.

**Tertiary ICP:** Freelance web developers and agencies who build React websites for clients. They can use Onlook to give clients a visual editing interface without exposing raw code.

**Enterprise potential:** Design systems teams at larger companies who want a visual tool for their design system that stays in sync with the codebase.

Buyer persona: Individual contributor adoption first (PLG motion), driven by GitHub discovery and peer recommendation. Team expansion through demonstrated productivity gains.

---

## 7. Business Model and Pricing

Pricing details are not included in public data from the W25 batch. The open-source, developer-first positioning suggests:

- **Freemium / open source:** Core visual editor is open source and free to self-host. Drives the GitHub star count and developer community adoption.
- **Cloud SaaS tier:** Hosted version with collaboration features, custom domains, and managed deployment. Likely per-seat or per-project pricing. The comparison to Figma ($12-45/user/month for professional tools) and Cursor ($20/month for the professional tier) suggests Onlook’s long-term pricing ceiling is in the $15-30/user/month range.
- **Team/Enterprise tier:** Advanced collaboration, version history, SSO, design system management for larger organizations.

At a 4-person team in early 2025, Onlook is almost certainly pre-revenue or in early revenue stage. The business model has not yet been stress-tested at scale.

---

## 8. Competitive Landscape

- **Figma:** The dominant design tool. Does not operate on code; requires a handoff step. Figma is not trying to be a code editor.
- **v0 by Vercel:** AI component generation from text prompts. Generates fresh code rather than editing existing codebases. Does not provide a visual canvas or Figma-like editing interactions.
- **Webflow / Framer:** Visual website builders with proprietary runtimes. Not compatible with existing React codebases.
- **Builder.io:** Visual editing layer for React apps. Most direct incumbent competitor. Builder.io requires embedding a proprietary SDK into the app for editing; Onlook operates on raw source files. Builder.io is more mature but less code-native.
- **Cursor:** The analogy, not a competitor. Cursor gives developers AI assistance in VS Code. Onlook gives designers AI assistance in a visual canvas. They are complementary.
- **StackBlitz / Bolt.new:** Browser-based IDEs with AI code generation. Code-first rather than visual-first.

Onlook occupies a genuinely differentiated position: a visual canvas that reads and writes actual React and Tailwind source files with AI assistance. No incumbent fully owns this space.

---

## 9. Expansion Path

**Phase 1 (Current):** Developer and designer community adoption through open source. GitHub, Hacker News, and Twitter as primary distribution channels.

**Phase 2:** Launch paid cloud product. Convert power users and teams who want managed hosting, real-time collaboration, and custom domains.

**Phase 3:** Move toward design systems as a business. The design system management capabilities are a natural expansion into an enterprise workflow. Large companies spend significant effort keeping design systems in sync across Figma and code.

**Phase 4 (Platform):** If Onlook becomes the canonical place where designers and developers collaborate on production code, it becomes the observation layer for the design-to-code workflow. Analytics on design decisions, design QA automation, visual regression testing all become natural extensions.

**Adjacent markets:** Mobile (React Native), documentation sites, internal tools builders. The React ecosystem is the beachhead; the broader visual coding category is the longer-term opportunity.

---

## 10. What Is Missing from Public Data

- **Revenue and paying customer count.** The company launched its open-source tool with massive virality, but conversion from free GitHub stars to paying customers is the critical unknown. 25.8K stars with no paid product is a community, not a business.
- **Retention and daily active use.** GitHub stars are a one-time event; daily use is what creates a durable product. How many of the 25.8K stargazers are actively building with Onlook every week?
- **Kiet Ho’s background.** The YC profile lists Daniel Farrell’s background in detail but Kiet Ho (co-founder, ex-Amazon and ex-ServiceNow) is mentioned only briefly. His technical depth and product instincts are important to assess.
- **The collaboration experience in practice.** Onlook markets real-time collaboration but with a 4-person team, how polished is the multi-user experience? Collaboration bugs can kill team adoption.
- **Enterprise interest.** Whether any design systems teams or larger companies have expressed serious purchase intent is unknown.
- **Builder.io response.** Builder.io has an established product and customers. How are they responding to Onlook’s launch, and what do customers who have tried both say?

---

## 11. Founder Interview Questions

1. You have 25.8K GitHub stars and were #1 trending on GitHub above DeepSeek. That is a remarkable launch moment. But virality is not retention: what does your weekly active user count look like, and what percentage of people who install Onlook are using it regularly four weeks later?

2. Cursor for Designers is a compelling positioning, but Cursor’s moat is deeply technical: LSP integration, deep codebase indexing, diff-based editing. What is Onlook’s technical moat? If Cursor or Vercel decided to build a visual canvas layer, what takes them a year to replicate versus what they could ship in a sprint?

3. Daniel, you are a designer with 10+ years of experience. Walk us through the last time you personally used Onlook to build something real, what went wrong, and how you fixed it. What is the hardest design interaction to get right in a visual-over-code editor?

4. You mention compatibility with Next.js, React, Vite, Storybook, and shadcn/ui. When a user brings their existing React codebase, what is the success rate of the import working cleanly versus requiring troubleshooting? What are the most common failure modes?

5. Builder.io has been doing visual editing on React apps for several years and has a paying customer base. What does a customer who has tried both Builder.io and Onlook say is different? Where does Onlook win, and where are you still behind?

6. You have 4 people. What is the moment in your product roadmap where 4 people is no longer enough, and what will be the first critical hire? Are you actively fundraising for a seed round beyond YC?

7. The AI understands your existing React components and design tokens claim is the hardest part of the product to get right. How does the AI actually understand project context: does it index the whole codebase, read specific config files, rely on Storybook metadata? And what happens when the codebase is large or poorly structured?

8. Figma has 4M+ daily active users. If your product requires users to leave Figma entirely (not import Figma files, not export to Figma), is that a realistic expectation, or does Onlook need to be Figma-compatible to achieve mainstream adoption?

9. Your open-source license strategy matters for business model durability. Is the core editor MIT/Apache licensed? And have you thought through the risk that a larger company forks Onlook and ships a competing managed service without paying you?

10. What is the one workflow, the specific use case with a specific team composition at a specific company type, where Onlook is so much better than any alternative that once a team tries it, they never go back? Can you describe that specific moment of irreversibility?
