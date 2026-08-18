# Woz (WOZCODE) -- VC Analyst Investment Memo

**YC Batch:** W25 (Winter 2025)
**Headquarters:** San Francisco, CA
**Category:** AI Developer Tools / Claude Code Plugin / Token Optimization
**Team:** 8 | **Website:** https://www.wozcode.com
**YC Group Partner:** Tom Blomfield
**Data Confidence:** High -- product live, benchmarks published, enterprise page active

---

## The Industry Reality and Underlying Pain

Every software engineering team that adopted Claude Code in 2024-2025 ran into the same unexpected cost center: token consumption. Unlike traditional SaaS software where pricing scales predictably with seats, AI coding agents price on usage -- and usage compounds in ways that catch engineering leaders off guard. A mid-size engineering org running Claude Code across 50 developers can generate six-figure monthly Anthropic API bills before anyone in finance has noticed.

The pain is structural, not a bug. Claude Code reads large swaths of a codebase to maintain context, makes many small API calls during multi-step tasks, and rereads previously ingested context on every new turn. This comprehensiveness is what makes it powerful. It is also what makes it expensive. The same architectural choices that enable Claude Code to reliably solve complex coding tasks cause token counts to balloon on every invocation.

For individual developers, this creates a friction point: they throttle their use of Claude Code to avoid overages, or their employer has not sanctioned the tool because the cost model is unpredictable. For engineering leaders, this is an active budget problem: AI coding tools promise productivity gains, but the ROI equation breaks down when token costs are 2-3x higher than projected.

No one at Anthropic is incentivized to fix this. Anthropic earns revenue on every token. The optimization problem is therefore left entirely to the application layer.

---

## Why This Problem Deserves a Company, and Why Now

Three conditions create an exceptional window for WOZCODE right now.

First, Claude Code is winning enterprise AI coding adoption. After Anthropic released Claude Code as a first-party product with official plugin support, it rapidly became the preferred coding agent for professional engineers -- particularly those working in large, complex codebases where context management matters most. Engineering organizations are actively deploying Claude Code and experiencing the token cost problem at scale.

Second, the plugin architecture is the right technical wedge. WOZCODE is an official Claude Code plugin, which means it installs in a single command, requires no changes to existing workflows, and operates within the same environment engineers already trust. There is no integration project, no security review of a new vendor (the code runs locally), and no retraining of habits.

Third, WOZCODE has filed patents on its core compression approaches: smarter context search, batched edits, AST truncation, and Haiku subagent routing. If the technique works as advertised, this is not a feature that Anthropic can simply ship to deprecate WOZCODE's value proposition.

The benchmark results are the most specific public claim: 80% on TerminalBench 2.0 versus 58% for Claude Code alone, 25-55% cost reduction, and 5-10x speed improvement on database tasks. Published, reproducible benchmarks are a strong signal.

---

## What Customers Did Before

Before WOZCODE, engineering teams managing Claude Code costs had no good options: accept the cost and bury it in G&A (most common outcome, untenable at scale); rate-limit or quota engineers (defeats the purpose, creates cultural friction); write custom context-management wrappers (requires dedicated engineering investment, ongoing maintenance, rarely achieves systematic coverage); or switch to a cheaper but less capable coding agent (worse output quality, a trade most are unhappy to make).

WOZCODE offers a fifth path: same Claude Code, same quality (actually better quality per the benchmarks), 25-55% cheaper, no engineering effort to deploy.

---

## Product Mechanics

WOZCODE operates as an official Claude Code plugin. The hook sits inside the Claude Code runtime and intercepts, transforms, and optimizes every API call before it leaves the machine.

**Smarter search:** Rather than reading entire files or directories into context, WOZCODE implements more targeted retrieval -- only the semantically relevant portions of the codebase reach the context window.

**Batched edits:** Instead of sending each file modification as a separate API call, WOZCODE coalesces multiple changes into single, larger calls. This reduces the per-call fixed overhead and eliminates redundant context preamble.

**AST truncation:** Abstract Syntax Tree truncation allows the system to send structural summaries of code rather than full source text when full source is not required for the task.

**Haiku subagents:** Some subtasks that Claude Code routes to the main Sonnet/Opus model can be handled by a smaller, cheaper Haiku-class model without quality loss. WOZCODE intelligently routes these subtasks.

**Zero-cloud architecture:** All optimization runs locally on the developer's machine. No code, credentials, or API traffic passes through WOZCODE's servers.

The enterprise offering adds SSO, audit logs, and a Data Processing Agreement -- the standard checklist items that procurement teams require.

---

## Key Wedge: Alignment of Incentives in a Cost-Sensitive Market

WOZCODE's durable wedge is the alignment of economic incentives. Every dollar of Claude Code spend that flows through WOZCODE becomes 40-75 cents of Claude Code spend -- with the remainder going to WOZCODE as captured value. Anthropic is not incentivized to build this product. The developer has a rational reason to install it. The engineering leader has a budget-based reason to mandate it.

This is a rare situation in developer tools: the product pays for itself directly, in the first month, in a category (infrastructure spend reduction) that CFOs explicitly track. The 30-day paid pilot with defined success criteria reflects this -- WOZCODE can point to a billing statement before and after and show the savings. That is an unusually concrete ROI story.

---

## Customer Profile

**Individual developer:** A Claude Code power user -- senior engineer, staff engineer, or technical co-founder -- who is personally aware of the token costs. Converts via the free tier, likely within minutes of reading the benchmark page.

**Engineering team buyer:** An engineering manager or VP of Engineering at a 20-500 person company that has standardized on Claude Code and is hitting a meaningful monthly API bill.

**Enterprise buyer:** A CTO or Head of Infrastructure at a company with 50+ Claude Code users. Needs SSO, audit logs, DPA, and a vendor security review before deploying.

**Implicit buyer:** A DevOps or FinOps professional tasked with rationalizing AI infrastructure costs across an engineering organization.

---

## Business Model and Pricing

Public pricing is not specified on the website. The logical structure is:

**Individual (free tier):** Free installation with some form of usage cap or feature limitation. Designed to demonstrate value before asking for payment.

**Individual (paid):** Per-seat monthly or annual subscription. At the demonstrated savings of 25-55% on Claude Code costs, a developer spending $100/month on Claude API credits could reasonably pay $20-30/month for WOZCODE and still come out ahead.

**Enterprise:** Annual contract per seat or as a percentage of saved API spend. The 30-day paid pilot model is a classic land-and-expand enterprise sales motion where the pilot cost offsets against the demonstrated savings.

The business model is structurally sound: WOZCODE's pricing can always be positioned as a fraction of the savings it generates, making the ROI argument self-evident.

---

## Competitive Landscape

| Competitor / Risk | Nature | Gap vs. WOZCODE |
|---|---|---|
| Anthropic native optimization | Platform risk | Anthropic is revenue-incentivized to NOT optimize; conflict of interest works in WOZCODE's favor |
| Cursor / Windsurf | Alternative coding IDEs | Different product surface; not a Claude Code plugin; requires engineers to switch workflows |
| Custom internal tooling | DIY | Requires ongoing engineering investment; rarely achieves systematic coverage |
| Other Claude Code plugins | Direct competitors | No known competitor with equivalent benchmark claims and patent filings |
| Smaller LLM models directly | Model substitution | Lower capability; WOZCODE achieves better benchmark scores than Claude Code alone |

The most credible competitive risk is a future strategic decision: Anthropic could deprecate plugin support, change the Claude Code architecture in ways that break WOZCODE's hooks, or launch a managed token-optimization service bundled into a higher-tier plan.

The patent portfolio is the main defense against commoditization. If the specific techniques are legally protected, Anthropic implementing equivalent functionality would require licensing or litigation.

---

## What Is Missing from Public Data

- Revenue or ARR is not publicly disclosed
- Named enterprise customers or case studies are not available
- Details on the free-to-paid conversion rate and individual subscriber count
- Full technical explanation of the patent filings -- the claims matter as much as the existence of patents
- Clarity on whether WOZCODE requires specific Anthropic API keys or works with any Claude access tier
- Dependency analysis: what happens if Anthropic changes the Claude Code plugin API in a way that requires significant rework?
- The 4 open job postings: engineering, sales, or GTM? This signals where the company sees its next constraint.

---

## Expansion Path

**Horizontal expansion across AI coding agents:** Claude Code is today's dominant professional coding agent, but WOZCODE's core token-optimization techniques are not Claude Code-specific. They could be ported to OpenAI Codex, GitHub Copilot enterprise, or any future coding agent that exposes a plugin or middleware layer. A platform positioning -- the optimization layer for any AI coding agent -- would dramatically increase the addressable market and reduce platform dependency.

**Vertical expansion into AI infrastructure cost management:** The same techniques that optimize Claude Code token spend could be applied to other LLM API consumption categories. WOZCODE could evolve from a Claude Code plugin into a comprehensive AI API FinOps platform for engineering organizations.

**Enterprise expansion:** The current GTM is bottoms-up (developer installs, enterprise follows). At sufficient individual adoption density, enterprise mandates become easy sells.

---

## Ten Founder Interview Questions

1. The TerminalBench 2.0 score claims 80% vs. 58% for Claude Code alone. Who designed the benchmark, and has it been independently replicated by a party other than WOZCODE's own CI pipeline?

2. The patent filings are referenced but not named on the public site. Which specific claims are filed, and are they utility patents or provisional applications? What is the timeline to granted status?

3. Anthropic could choose to implement token compression natively and bundle it into a Claude Code Pro tier. How do you think about that platform risk, and what would you do the week after that announcement?

4. The zero-cloud architecture means you have no usage telemetry unless a user opts in. How are you measuring whether WOZCODE is actually being used after installation, and what does your activation-to-active-use funnel look like?

5. What is the single most common reason a developer installs WOZCODE and then uninstalls it within 30 days? What breaks the experience?

6. The enterprise page mentions a 30-day paid pilot with defined success criteria. What does a failed pilot look like -- has a pilot returned no-go, and if so, why?

7. Tom Blomfield, your YC group partner, built Monzo from scratch. How has that background shaped the strategic advice he has given you, and has it influenced your thinking on monetization or enterprise sales?

8. The Haiku subagent routing is one of the more technically interesting compression claims. What percentage of total Claude Code tasks can be safely routed to Haiku without quality degradation, and how do you detect when a task crosses the threshold?

9. Brad Eckert previously built deep learning systems at Cairns Health (YC S17) and holds 25+ patents. What is the overlap between that work and WOZCODE's technical approach -- is the core insight from healthcare AI applied to coding, or is this a fresh invention?

10. You are 8 people with 4 open job postings. What are those 4 roles, and which single hire would have the highest leverage on revenue in the next 12 months?
