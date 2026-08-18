# Notte — Investment Memo

**Batch:** S25 | **Stage:** Pre-seed / Seed | **Sector:** Developer Tools, AI Infrastructure, Automation
**Location:** San Francisco, CA | **Team Size:** 5 | **YC Partner:** Harj Taggar

---

## 1. Company Overview

Notte (Nottelabs) is a full-stack browser automation platform purpose-built for enterprise AI agents. It provides a single API that unifies browser sessions, AI-driven browser agents, and serverless browser functions, giving engineering teams everything they need to deploy reliable, production-grade web automation without stitching together multiple tools. The open-source core (GitHub: nottelabs/notte) complements a managed cloud offering that handles the hard infrastructure problems: concurrency, anti-bot detection, CAPTCHA solving, proxies, and agent identity management.

---

## 2. Problem

Web automation at enterprise scale is brittle, expensive, and time-consuming to maintain. Three compounding pain points drive demand:

- **Fragmented toolchain.** Teams cobble together Playwright/Puppeteer for session management, third-party CAPTCHA solvers, proxy networks, and custom LLM wrappers, each with its own failure modes and vendor contracts.
- **Reliability gap.** Existing browser automation breaks constantly as websites update their front ends, deploy new bot-detection logic, or change layouts. Selector-based scripts require ongoing maintenance that scales poorly.
- **AI agent infrastructure is missing.** As companies move toward agentic workflows, they need browsers that can handle identity (logging in, staying authenticated), concurrency (thousands of parallel sessions), and intelligent task execution, none of which commodity tools provide out of the box.

The result: enterprises building AI products that touch the web spend disproportionate engineering time on infrastructure rather than product differentiation.

---

## 3. Solution

Notte delivers three composable layers through a single API:

- **Browser Sessions:** Globally distributed, stateless browser instances with 1,000+ concurrent capacity, sub-50ms latency, and 99.9% uptime. Sessions support residential and custom proxies (including Tailscale tailnet), CAPTCHA auto-solving (reCAPTCHA v2/v3, hCaptcha, text/image variants), browser-profile persistence, and live view debugging (browser, CDP, Jupyter).
- **Browser Agents:** Model-agnostic AI workers that accept a natural-language goal and execute complex multi-step navigation with a stated >90% success rate. Three lines of code to set up; no selector maintenance required.
- **Browser Functions:** Serverless compute colocated with the browser, eliminating network hops between logic and browser. Cold starts under 200ms with cron scheduling support, essentially AWS Lambda for browser workloads.

Authentication infrastructure (Agent Vaults, Agent Identities, Session Profiles) rounds out the stack, enabling agents to authenticate, maintain persistent sessions, and operate indistinguishably from human users.

---

## 4. Market Opportunity

The addressable market sits at the intersection of several fast-growing categories:

- **Browser automation / RPA:** Estimated $13-22B TAM growing at ~20% CAGR, historically dominated by legacy RPA players (UiPath, Automation Anywhere) that are poorly suited to AI agent workflows.
- **AI agent infrastructure:** Nascent but expanding rapidly as enterprises deploy agentic applications. Every AI agent that touches the web requires browser infrastructure.
- **Web scraping / data extraction:** Multi-billion-dollar category increasingly requiring sophisticated anti-detection capabilities.

The strategic tailwind is the explosion of LLM-powered agents: every agent needing to interact with the web is a potential Notte customer. As agent deployment scales from prototype to production, infrastructure spend per company grows substantially.

---

## 5. Business Model

Usage-based API pricing across browser session time, agent steps, CAPTCHA solves, and proxy bandwidth. This model aligns revenue with customer success and scales naturally as customer agent workloads grow. The open-source core drives developer adoption and top-of-funnel, with managed cloud hosting capturing monetizable workload.

Early customers visible from website logos include DianaHR and Fingerprint, suggesting initial traction across HR tech and identity/fraud use cases. Enterprise contracts likely carry service-level commitments around the advertised 99.9% uptime.

---

## 6. Competitive Landscape

| Competitor | Positioning | Notte Differentiation |
|---|---|---|
| Browserbase | Managed browser sessions | Notte adds native AI agents + serverless functions |
| Steel.dev | Developer-focused browser cloud | Notte integrates full agent layer |
| Playwright/Puppeteer | OSS automation frameworks | Notte adds managed infra, AI, and anti-detection |
| Bright Data | Proxy + scraping infrastructure | Notte is more developer-friendly, agent-native |
| Browser-use | AI browser agent OSS library | Notte adds production infra and reliability layer |

Notte's defensible position is being the only vendor integrating sessions, agents, and serverless compute in a single coherent API. Competitors force customers to assemble the stack themselves.

---

## 7. Team

**Andrea Pinto (CEO):** Founder and CEO of Nottelabs. Details on prior roles are sparse from public sources, but leading an S25 YC infrastructure company with a coherent multi-layer product reflects strong operator instincts.

**Lucas Giordano (CTO):** Technical co-founder responsible for the engineering architecture. The quality of the documentation, SDK design, and open-source project structure reflects strong engineering discipline.

**Assessment:** A two-founder technical team in infrastructure is standard for this category. The open-source strategy and quality of the SDK/docs suggest maturity beyond a typical seed-stage project. YC partner Harj Taggar (former CEO of TripleByte, longtime YC partner) brings recruiting and GTM credibility directly relevant to developer tool companies.

---

## 8. Traction

- Open-source repository active on GitHub (nottelabs/notte) with documented developer adoption
- Live customers: DianaHR, Fingerprint (visible on homepage as reference logos)
- Stated performance benchmarks: 1,000+ concurrent sessions, <50ms latency, 99.9% uptime, >90% agent success rate
- Comprehensive documentation across sessions, agents, captcha solving, proxies, browser profiles, and lifecycle management, indicating meaningful product maturity for an S25 company
- 4 active job postings at time of writing

Revenue and MRR figures are not publicly available; standard for a company at this stage.

---

## 9. Risks

1. **Crowded market with well-funded incumbents.** Browserbase and Steel have raised significant capital; Bright Data is a large profitable business. Differentiation on the agent layer needs to hold as incumbents add AI features.
2. **Open-source dual-licensing tension.** The open-source core creates adoption but may cannibalize managed cloud revenue if self-hosting is easy. Monetization discipline will be critical.
3. **Reliability claims are hard to sustain.** Promising 99.9% uptime and >90% agent success rate sets high customer expectations. Website changes, new bot-detection heuristics, and CAPTCHA evolution require constant engineering investment.
4. **Go-to-market complexity.** Selling infrastructure to enterprise buyers requires navigating security reviews, procurement cycles, and compliance requirements that a 5-person team will struggle to resource.
5. **Small team for a full-stack infrastructure play.** Building and maintaining sessions, agents, functions, proxies, CAPTCHA, and identity at production quality is an enormous surface area for 5 people.

---

## 10. Investment Thesis

Notte is betting that the explosion of enterprise AI agents creates a need for a browser cloud, just as the cloud computing era created demand for AWS. The insight that agents, sessions, and serverless compute belong in a single abstraction is architecturally sound and differentiated from point solutions. The open-source community strategy is a proven playbook for developer tool distribution (Supabase, PlanetScale, etc.).

The critical question is whether a 5-person team can execute across the full stack before better-funded competitors close the gap. If Notte can establish meaningful enterprise contracts in the next 12 months, particularly in verticals like HR tech, fintech, and research where web automation has clear ROI, it has a credible path to becoming the default browser infrastructure layer for the agentic application stack.

Bull case: Becomes the Twilio of browser automation. Bear case: Gets acqui-hired by a larger infrastructure player after proving the technical thesis.

---

## 11. Recommendation

**Lean In — Subject to Diligence**

The market timing is exceptional (enterprise agent adoption is accelerating), the architecture is thoughtful, and the open-source community strategy is differentiated. Key diligence items before committing: (1) actual MRR and growth rate, (2) net revenue retention from early customers, (3) evidence of the >90% success rate claim in production environments, (4) founder GTM strategy for enterprise sales.

---

## 10 Founder Questions

1. What is your current MRR, and what does the growth curve look like month-over-month since launching?
2. How did DianaHR and Fingerprint find you, and what does their usage look like in terms of session volume and monthly spend?
3. The >90% success rate benchmark: how is that measured, across what task categories, and what does the failure distribution look like?
4. Where do you draw the line between what the open-source SDK covers versus what requires the managed cloud? What prevents a sophisticated customer from self-hosting everything?
5. Browserbase has raised substantially more capital. What is your concrete technical moat that prevents them from shipping comparable agent functionality in 6 months?
6. How does the platform handle a major website updating its bot-detection logic? What is the engineering response time and process?
7. Enterprise security teams will scrutinize agent vaults and credential management. What compliance certifications are you pursuing (SOC 2, etc.) and on what timeline?
8. What is your ideal enterprise customer profile, and how are you building the sales motion to reach them at scale with a 5-person team?
9. CAPTCHA solving is an ethical and legal gray area in some jurisdictions. How do you think about terms-of-service risk and potential legal exposure for customers using your platform against sites that prohibit automation?
10. What does the 18-month product roadmap look like, and how do you prioritize across sessions, agents, and functions given limited engineering bandwidth?
