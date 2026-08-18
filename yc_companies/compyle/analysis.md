# Investment Memo: Compyle

**Batch:** F25 | **Status:** Active | **Location:** San Francisco, CA | **Team Size:** 2

---

## 1. Executive Summary

Compyle is a collaborative coding agent that deliberately constrains autonomy -- it asks before it acts. Launched in YC F25, the company positions against the prevailing direction of AI coding tools (Cursor, Claude Code, Devin) which are racing toward full autonomy. The thesis: unconstrained autonomous coding agents are not production-safe. They accumulate technical debt, erode engineer ownership, and produce codebases that teams cannot maintain. The solution is an agent that keeps engineers in the driver seat by surfacing decisions and seeking confirmation before committing irreversible actions. With two experienced founders from Hadrius (YC W23), deep AI product credibility, and a clear differentiated narrative, Compyle is a compelling early-stage bet in a fast-moving category.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Company | Compyle |
| Website | https://compyle.ai |
| Batch | YC F25 (Fall 2025) |
| Founded | 2025 |
| Headquarters | San Francisco, CA |
| Team Size | 2 |
| Industries | Artificial Intelligence, Developer Tools, AI |
| YC Partner | Andrew Miklas |
| YC Launch | Compyle - Lovable for Software Engineers |

Compyle describes itself as a coding agent built for production engineering work, where trust, maintainability, and engineer ownership matter as much as raw code output velocity. The go-to-market framing references Lovable (rapid prototyping) as a contrast: Compyle is the tool for engineers building real, production-grade software who need a collaborative agent, not an autonomous one.

---

## 3. Problem Statement

The AI coding agent market in 2025 is characterized by a singular competitive dynamic: autonomy as the primary differentiator. Cursor, Claude Code, Devin, and dozens of competitors are racing to extend the duration and scope of agent execution -- running for hours without human input.

The founders argue this direction is fundamentally wrong for production engineering:

1. **Ownership erosion:** When an agent makes hundreds of small decisions without surfacing them, engineers lose understanding of their own codebase. They cannot debug what they did not design.

2. **Technical debt accumulation:** Autonomous agents optimize for task completion, not architectural coherence. The residue of unchecked autonomous decisions compounds into brittle, inconsistently designed codebases.

3. **Trust failure:** Engineers who cannot predict or explain an agent decisions lose confidence -- and eventually throw away the generated code.

---

## 4. Solution & Product

Compyle positions as a less autonomous coding agent that:
- Asks before acting on decisions that have lasting consequences (architecture choices, file structure changes, dependency introductions)
- Surfaces decisions at the right level of abstraction -- not every line of code, but every meaningful design choice
- Keeps engineers in the driver seat -- the agent is a skilled collaborator, not an autonomous executor
- Competes on the Cursor/Claude Code axis: same IDE-adjacent developer experience, but with an interaction model built around confirmation and collaboration

The launch framing -- Lovable for Software Engineers -- is sharp. Lovable serves non-engineers who want to generate apps quickly without caring about code quality. Compyle serves engineers who care deeply about code quality and want an AI partner that respects that.

---

## 5. Market Opportunity

The AI developer tools market is one of the most actively contested in software. GitHub Copilot has 1.5M+ paying subscribers; Cursor has reportedly reached $100M+ ARR; Anysphere valuation has exceeded $9B. Total market size estimates for AI coding assistance range from $5B to $30B+ by 2030.

Compyle TAM is the subset of professional software engineers working on production codebases who have tried autonomous agents and found them inadequate. This segment grows as autonomous agents proliferate -- engineers burned by low-quality autonomous output become Compyle most receptive buyers. The product also has a natural enterprise angle: engineering organizations with code quality standards and architectural governance are exactly the buyers who would pay a premium for a collaborative agent.

---

## 6. Business Model & Revenue

As a very early stage company (F25), specific pricing is not publicly disclosed. The standard developer tools monetization framework would suggest:
- **Individual:** Per-seat subscription (comparable to Cursor at $20-40/mo)
- **Team/Enterprise:** Per-seat with admin controls, SSO, centralized billing, enterprise security
- **Potential Expansion:** API/SDK for enterprises to embed the collaborative agent model in their own dev workflows

The Lovable for Software Engineers framing suggests awareness of consumer-style PLG distribution, where individual engineers adopt and champion the tool upward into their organizations.

---

## 7. Competitive Landscape

| Competitor | Autonomy Level | Target User | Key Weakness vs. Compyle |
|---|---|---|---|
| Cursor | High (Composer, background agents) | All engineers | Runs autonomously; loses engineer context |
| Claude Code | Very High | CLI power users | Terminal-native, fully autonomous |
| Devin (Cognition) | Fully autonomous | Enterprises | Complete black box; zero ownership |
| GitHub Copilot | Low (autocomplete) | All engineers | Passive suggestion only; no agent capability |
| Windsurf (Codeium) | Medium-High | All engineers | Racing toward autonomy, not collaboration |
| Lovable | Very High | Non-engineers | No code quality standards; not for production |

The most credible competitive threat is Anthropic building a collaborative mode into Claude Code, or Cursor adding a review-first agent mode -- feasible product updates that could neutralize Compyle differentiator without requiring a new product.

---

## 8. Team Assessment

**Jonathan Miranda** - Co-founder & CEO
- Computer Science & Economics, Johns Hopkins University
- Led AI research projects (snake robots, CS department research)
- Founded Hopkins Deliveries (tele-operated campus delivery robots)
- Founding Engineer #4 at Hadrius (YC W23) -- built core AI compliance systems

**Mark Nazzaro** - Co-founder & CTO
- Second engineer at Hadrius (YC W23)
- Led Hadrius from seed to Series A; built core AI product; led engineering team
- Before Hadrius: led arXiv cloud migration and first major UI overhaul in decades

**Assessment:** Strong team with directly relevant experience. Both founders built production AI systems at Hadrius -- not toy demos but AI powering compliance at thousands of businesses. This gives them deep empathy for the exact failure mode they are solving: autonomous AI systems making consequential decisions without adequate human oversight. YC partner Andrew Miklas (co-founder of PagerDuty) brings deep operational and enterprise software scaling experience.

---

## 9. Traction & Milestones

As an F25 company, Compyle is at the earliest stage. Observable signals:
- YC application and acceptance with a clear, differentiated narrative
- Public YC launch completed
- Product in active development (sign-in/app infrastructure live)
- 2 founders fully committed

No public revenue or user metrics are available. Note: the compyle.ai domain currently shows content for an environmental assessment company (SmartAppetite Corporation), suggesting the domain may have been sold or transferred. Brand clarity is a diligence issue.

---

## 10. Risks & Mitigants

| Risk | Severity | Mitigant |
|---|---|---|
| Autonomous agent competitors add confirmation mode as a feature | Very High | Build deeper collaborative UX; focus on enterprise workflow integration |
| Market preference shifts entirely to autonomous agents | High | Serve enterprises and regulated industries where oversight is mandated |
| Small team (2 founders) in an extremely well-funded category | High | YC network; focus on ICP discipline; avoid burning runway on broad distribution |
| Pricing power vs. free/cheap competitors | Medium | Enterprise value prop supports premium pricing |
| Domain confusion (compyle.ai showing third-party content) | Medium | Rebrand or reclaim domain; establish clear online identity |

---

## 11. Investment Thesis & Recommendation

**Bull Case:** Compyle has identified a genuine and growing problem -- autonomous coding agents producing unmaintainable code that erodes engineer ownership -- and has a credible product narrative to address it. The team has directly relevant experience building production AI systems and has lived this problem firsthand. If the market bifurcates between rapid prototyping tools (Lovable, Bolt) and production engineering tools (Compyle), the latter is a large enterprise market willing to pay meaningfully for a tool respecting code quality standards.

**Bear Case:** The differentiation is a design philosophy, not a hard technical moat. Any existing agent can ship a confirmation mode in a sprint. The category is dominated by well-funded giants (Anthropic Claude Code, GitHub Copilot, Cursor) with massive distribution advantages.

**Recommendation: Invest at seed stage, with high conviction in team and thesis.** Founders credibility from Hadrius is strong, the problem is real, and the positioning is differentiated. Primary diligence: early user feedback, any revenue or active users, and whether the enterprise roadmap is being validated with real prospects.

---

## 10 Founder Questions

1. What is the specific product interaction model when Compyle asks before it acts -- what triggers a confirmation request vs. what the agent executes autonomously, and how did you determine that threshold?

2. How many engineers are actively using Compyle today, and what is your qualitative and quantitative evidence that collaborative agents produce better production outcomes than autonomous ones?

3. What is your plan if Cursor ships a review-first mode or Anthropic adds a collaborative flag to Claude Code -- how do you maintain differentiation when the design philosophy can be replicated as a product feature?

4. Who are your first 5-10 paying or active users, and what specific production codebase scenarios drove them to choose Compyle over alternatives?

5. What is your enterprise go-to-market strategy -- are you targeting regulated industries (finance, healthcare) where human oversight of AI decisions is a compliance requirement?

6. How do you think about the Lovable for Software Engineers framing -- is this a marketing message or a product roadmap signal?

7. The compyle.ai domain currently shows content for an environmental assessment company. What is the status of your domain and brand, and how does this affect user acquisition?

8. Both founders have a technical background from Hadrius. What is your plan for building GTM muscle -- are you planning to hire a sales/marketing co-founder?

9. What is the hardest engineering problem you have had to solve to make collaborative agents work in practice -- specifically, how do you determine what to surface for confirmation vs. what to execute?

10. What does your 18-month roadmap look like, and what milestones (ARR, users, enterprise accounts, product features) would you use to determine whether the collaborative agent thesis is winning?
