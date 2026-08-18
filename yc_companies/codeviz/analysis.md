# Investment Memo: CodeViz

**Batch:** S24 | **Stage:** Seed | **Location:** San Francisco, CA | **Sector:** Developer Tools / AI / Productivity

---

## 1. Executive Summary

CodeViz builds interactive, living architecture maps for software codebases -- a GPS for your code that automatically generates, updates, and shares diagrams as code evolves. Founded by a former Tesla distributed systems engineer, the product targets the widely-cited problem that developers spend approximately 75% of their time reading and understanding code rather than writing it. With adoption at engineers from OpenAI, Anthropic, Google, Microsoft, Amazon, Netflix, Apple, and Nvidia, CodeViz has achieved significant social proof at elite engineering organizations. At only 2 people post-YC S24, the company is pre-scale but has demonstrated strong product-market fit signals in one of venture's most competitive categories: developer tools.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2024 |
| Batch | YC S24 |
| Team Size | 2 |
| HQ | San Francisco, CA |
| Website | codeviz.ai |
| GitHub | github.com/edisonlabs-inc |
| Twitter | @codeviz_ai |
| Group Partner | David Lieb |

CodeViz offers a collaborative, AI-powered diagramming platform that automatically ingests codebases across all major programming languages and generates architecture diagrams modeled on industry standards (C4 + UML). The product emphasizes living documentation: diagrams auto-update as the codebase changes, solving the eternal problem of stale architecture docs.

---

## 3. Problem & Pain Point

Software architecture comprehension is one of the most expensive hidden costs in engineering organizations:

- Developers spend an estimated 75% of development time reading code -- context-gathering before writing a single line.
- Onboarding new engineers to large, complex codebases takes weeks to months, with CodeViz citing up to 60% ramp-up time reduction possible with visual tools.
- Code review without architectural context is superficial -- reviewers see line diffs but miss systemic impact, leading to bugs, regressions, and technical debt.
- Documentation rot is endemic: architecture diagrams drawn in Confluence or Miro diverge from reality within days of being created, making them actively misleading.
- Cross-team alignment on proposed changes is slow because there is no single shared source of truth for system architecture.

The problem is compounded at scale: a startup's codebase can be understood intuitively by its founding team, but as headcount grows and services multiply, tribal knowledge becomes the only map -- and it degrades as people leave.
---

## 4. Solution & Product

CodeViz addresses the architecture comprehension problem through four core capabilities:

**Automatic Architecture Modeling:** AI ingests a codebase across all major languages and generates a complete architecture model with multiple stakeholder views. Every element links back to source code. Models follow C4 + UML standards for interoperability with existing practices.

**On-Demand Contextual Views:** Natural language queries generate targeted diagrams showing dependencies, data flows, and code location -- eliminating the need for manual documentation sprints.

**Shared & Versioned Architecture:** One model shared across the team. It can be branched for proposed designs (like a PR for architecture), versioned in Git, and published as tailored views for different audiences (engineering, product, stakeholders).

**PR-Level Visualization:** Automatic before/after architecture comparison per pull request, showing which components are affected, dependency ripple effects, and breaking change risks. Integrates with GitHub PR comments.

**Integrations:** VS Code, GitHub, Jira, Slack, Figma -- embedding into existing developer workflow rather than requiring a context switch.

**Pricing tiers:** Free (individuals), Pro, Teams, Enterprise -- classic PLG funnel with bottoms-up adoption.

---

## 5. Market Opportunity

The developer tools market is large, high-growth, and increasingly AI-driven:

- **Global developer tools market:** $10-15B annually, growing at 12-15% CAGR.
- **Software documentation / architecture tools:** $2-3B segment (Confluence, Lucidchart, draw.io, Miro) -- largely uncontested by AI-native players.
- **Engineering productivity tools (GitHub Copilot, Cursor, etc.):** $5B+ and accelerating -- CodeViz addresses the comprehension layer that AI coding assistants do not.

There are approximately 30 million software developers globally, with enterprise software teams of 50-5,000 engineers representing the highest-value segment. At $200-500 per seat per year for Teams/Enterprise plans, the SAM for mid-to-large engineering teams runs into the billions.

Importantly, CodeViz competes in a white space: AI coding assistants (Copilot, Cursor, Claude) help with writing code; CodeViz helps with understanding it. These are complementary, not competitive -- which creates cross-sell and partnership angles.

---

## 6. Business Model & Monetization

CodeViz operates a product-led growth (PLG) model:

- **Free tier:** Individual developers -- drives adoption and word-of-mouth at engineering organizations.
- **Pro tier:** Individual power users needing advanced features.
- **Teams tier:** Shared architecture models, access controls, versioning -- primary enterprise entry point.
- **Enterprise tier:** Custom integrations, SSO, compliance, dedicated support.

The PLG motion is well-suited to developer tools: individual engineers adopt the free product, demonstrate value, and the tool spreads to teams through natural collaboration needs (shared models, PR reviews, onboarding). Conversion to Teams/Enterprise is driven by organizational mandates.

Unit economics are strong in developer tools SaaS: low CAC via PLG, high NRR in enterprise (seats expand as teams grow), and near-zero marginal cost per user.
---

## 7. Traction & Validation

- **Elite engineering adoption:** Engineers at OpenAI, Anthropic, Google, Microsoft, Amazon, Netflix, Apple, and Nvidia are using the product -- remarkable social proof for a 2-person team less than two years old.
- **YC S24 with David Lieb** (previously Google Photos GM) as group partner -- relevant operator experience in developer-facing products.
- **YC Launch:** Visual map and GPS for your codebase -- positive community reception.
- **Use case coverage:** Onboarding, code review, collaboration, documentation -- all high-frequency developer pain points validated with dedicated landing pages.
- **GitHub presence:** Active organization (github.com/edisonlabs-inc) indicates product investment in open-source community.

The absence of published metrics (ARR, MAU, paying customers) is typical at this stage, but the breadth of named enterprise logos using the product is a meaningful signal.

---

## 8. Competition & Differentiation

| Competitor | Approach | Weakness vs. CodeViz |
|---|---|---|
| Lucidchart / draw.io | Manual diagramming | No auto-generation; diagrams go stale immediately |
| Miro | Visual collaboration | No code integration; not architecture-specific |
| Sourcegraph | Code search & intelligence | Comprehension not visualization; different workflow |
| GitHub Copilot / Cursor | AI code writing | Write-side only; no architecture understanding layer |
| Swimm | Code documentation | Text-based, not visual; limited architecture scope |
| Structure101 | Legacy architecture tooling | Desktop-based; not AI-native; poor UX |

CodeViz's differentiation rests on:
1. **Auto-generation from source:** No manual diagram creation -- the moat is in the AI that reads and understands code structure.
2. **Living architecture:** Diagrams that update as code changes solve a problem competitors acknowledge but do not solve.
3. **PR-layer integration:** Architectural context at review time is a novel workflow insertion that creates daily habit formation.
4. **Standards-based (C4 + UML):** Interoperability with existing enterprise diagram libraries.

The primary defensibility question is whether large platforms (GitHub, GitLab, Atlassian) will build similar features natively.

---

## 9. Team Assessment

**Will McCall (Founder):** Distributed systems engineer at Tesla; CS + Design at Dartmouth. The Tesla background is directly relevant -- Tesla's codebase complexity (Autopilot, vehicle software, manufacturing systems) is among the most demanding in industry, providing visceral understanding of the navigation problem CodeViz solves. The CS + Design dual background is rare and well-suited to a product that must be technically deep and visually compelling.

**Assessment:** A single-founder team at 2 people post-YC is the primary risk flag. The product requires deep technical capability (code parsing, AI architecture inference, live sync) as well as design sensibility and GTM execution -- an enormous surface area for one person. The quality of the product and the breadth of adoption suggests Will is highly capable, but scaling beyond PLG will require hiring. The lack of a business/GTM co-founder could slow enterprise conversion.
---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Single-founder / tiny team | High | Strong product evidence; YC network for hiring; PLG reduces GTM dependency |
| Platform risk (GitHub/Atlassian builds native) | Medium | Deep AI code understanding is non-trivial; partnerships more likely than competition |
| Enterprise sales without GTM team | High | PLG bottoms-up adoption reduces dependency; Teams tier self-serve possible |
| Accuracy of AI architecture inference | Medium | C4/UML standards anchor; user editing capability compensates for errors |
| Freemium conversion rate | Medium | Enterprise name recognition validates appeal; Teams features drive upgrade |
| Developer tools market saturation | Low-Medium | Architecture visualization is genuinely underserved vs. coding assistants |
| Monetization timeline | Medium | Free individual tier delays revenue; need clear conversion triggers |

---

## 11. Investment Thesis & Recommendation

**Thesis:** CodeViz addresses the comprehension layer of software development -- a real, daily pain that AI coding assistants do not touch. The product has achieved something rare: organic adoption at the highest-caliber engineering organizations in the world (OpenAI, Google, Amazon, Apple) while remaining a 2-person team. This suggests exceptional product-market fit and a strong PLG motion. The market is large, the product is differentiated, and the timing is right -- as codebases grow in complexity driven by AI-generated code, the need for architectural comprehension tools will intensify.

**Recommendation:** High-interest for Seed diligence. The founder's technical depth is evident, the adoption signal is unusually strong for the stage, and the product occupies genuine white space. Key diligence focuses on team expansion plans, enterprise conversion metrics, and defensibility roadmap against platform risk.

**Key Diligence Items:**

- Current MAU, DAU, and paying customer count
- Free-to-Pro/Teams conversion rate
- Enterprise pipeline and average ACV
- Technical architecture for codebase ingestion and live sync
- Hiring roadmap, especially GTM and second engineer

---

## 10 Founder Questions

1. **You have engineers from OpenAI, Google, and Apple using CodeViz. How many of those are paying customers vs. free-tier users, and what triggers the upgrade to Teams or Enterprise?**

2. **The living architecture promise requires continuous sync with the codebase. How does your auto-update mechanism work technically -- webhook-based, scheduled polling, or IDE-native -- and what is the latency from code commit to diagram update?**

3. **75% of dev time on reading code is your core stat. Where does that figure come from, and do your customers report measurable time savings you can document for enterprise procurement conversations?**

4. **GitHub, GitLab, and Atlassian each have engineering teams working on AI-native developer tools. Have you had any conversations with these platforms about partnership or acquisition, and how do you think about platform risk?**

5. **You are currently a 2-person team post-YC. What does your hiring roadmap look like over the next 12 months, and what is the single most important role you need to fill first?**

6. **The PR visualization feature -- showing architectural impact of a pull request -- is potentially the highest-frequency touchpoint in your product. What is the current integration depth with GitHub, and is that a top driver of team adoption?**

7. **Your free tier is open to individual developers. What percentage of your user base is individual vs. team, and what organizational signals (e.g., multiple users from the same company) do you use to identify expansion opportunities?**

8. **Architecture diagrams generated by AI will sometimes be wrong or incomplete. How do you handle disagreements between the AI model and developers' mental model of the system -- and does that create friction that drives churn?**

9. **You support all major languages. Which languages are genuinely well-supported today vs. in development, and are there specific stacks (e.g., monorepos, microservices, polyglot) where the product breaks down?**

10. **What is your 3-year vision for CodeViz -- is this a standalone architecture intelligence platform, a layer that gets embedded into IDEs and CI/CD pipelines, or a potential acquisition target for a larger developer tools company?**