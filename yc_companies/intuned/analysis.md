# Investment Memo: Intuned

**Batch:** Summer 2022 (S22)
**Stage:** Series A / Growth
**Location:** Seattle, WA
**Team Size:** 15
**Website:** https://intunedhq.com
**Analyst:** Internal | Date: August 2026

---

## 1. Executive Summary

Intuned is a code-first browser automation platform where an AI agent builds, maintains, and self-heals production-grade scrapers, RPA workflows, and integrations in TypeScript or Python. Founded in 2022 (YC S22), the company has demonstrated significant product evolution -- from an engineering metrics tool to a full-stack browser automation infrastructure layer. The differentiated position: the AI agent that writes and maintains your automation code. Founder Faisal Ilaiwi brings rare domain credibility from 6.5 years at Microsoft and 3.5 years at UiPath (IC to Director of Engineering), giving him deep operational knowledge of the RPA market's failures and unmet needs. At 15 people and four years post-founding, the key question is revenue scale and growth trajectory. The product is technically differentiated, the market is large, and the timing is favorable given AI agents' growing need for web interaction infrastructure. Conviction: positive, pending financial diligence.

---

## 2. Company Overview

| Field | Detail |
|---|---|
| Founded | 2022 |
| Batch | YC Summer 2022 (S22) |
| Sector | Developer Tools, RPA, Browser Automation, AI Agents |
| Team | 15 (Seattle, WA) |
| Key Product | AI-native browser automation platform -- code-first, self-healing |
| Revenue Model | Usage-based pricing (API-first) |

Intuned enables developers and product teams to deploy production-grade browser automations -- scrapers, crawlers, RPA workflows, and authenticated integrations -- as TypeScript or Python projects. The platform's AI agent generates code from a prompt, fixes failed runs autonomously, and self-heals automations when target websites change. The infrastructure layer handles stealth, CAPTCHA solving, proxies, authentication session management, scheduling, and observability out of the box.

---

## 3. Problem

Browser automation has been technically possible for decades but remains operationally painful for production use. Three layers of persistent friction define the problem:

**Brittleness.** Web scrapers and RPA workflows break constantly. Websites change layouts, add bot detection, rotate CAPTCHAs, and update authentication flows. Every change requires manual debugging and re-deployment. For enterprise RPA programs managing hundreds of automations, the maintenance burden is crushing -- precisely why legacy RPA vendors (UiPath, Automation Anywhere, Blue Prism) have notoriously high total cost of ownership.

**No-API gaps.** A significant percentage of enterprise workflows and third-party integrations exist behind services with no public API. Legacy systems (government portals, insurance backends, healthcare platforms), internal dashboards, and vendor portals require browser automation as the only programmatic access method.

**Developer vs. enterprise mismatch.** Existing tools fall into two camps: low-code RPA platforms (UiPath, Automation Anywhere) built for non-technical enterprise buyers, and raw browser libraries (Playwright, Puppeteer) for developers willing to manage their own infrastructure. Neither is optimized for the modern engineering team that wants code-native tools without building and operating scraping infrastructure.

The AI moment has created a new forcing function: AI agents increasingly need to interact with web interfaces as part of agentic workflows, creating a new buyer -- AI product builders -- who need reliable, scalable browser automation as a foundational layer.

---

## 4. Solution

Intuned positions itself as the infrastructure layer for browser automation, with an AI agent as the interface for building and maintaining that infrastructure:

**AI Agent (code generation and maintenance):**
- Natural language to production-ready TypeScript or Python code (Playwright-based)
- Automatic fix generation from failed runs -- one click from failure to AI-proposed fix
- Autonomous self-healing when target sites change -- detects breaking changes and rewrites affected selectors or flows
- Edit mode: describe a change in natural language, receive a code diff for review before deployment

**Automation Infrastructure:**
- Anti-detection suite: stealth mode, CAPTCHA solving, residential proxy integration
- Authentication management: session creation, validation, reuse, and automatic recreation
- Scheduling and concurrency: job scheduling for scrapers/crawlers, run queuing for RPA/integration workloads
- Observability: full logs, execution traces, and session recordings for every run

**Deployment Options:**
- Online IDE: zero-setup browser-based development environment
- CLI: local development with CI/CD integration and version control
- API: production execution via API call; Intuned handles queuing and concurrency

**Product Lines:**
- Scrapers and Crawlers: data extraction at scale
- RPA and Integrations: back-office automation and authenticated integrations for products
- Managed Integrations: Intuned's team builds and maintains custom automations, exposing a clean API
- Enterprise Scraping: hundreds/thousands of scrapers managed as a service
- Data Migration: extraction from legacy portals without export APIs

---

## 5. Market Size

**TAM:** The global RPA market was approximately $3.5B in 2023, forecast to reach $13-23B by 2030. Web scraping as a service is a separate $1-2B market. The broader browser automation and workflow automation market including no-code/low-code tools and API integration platforms is $15-25B.

**SAM:** Developer-first automation infrastructure for software companies building products or internal tools -- software companies with scraping or integration requirements, AI product teams building web-interactive agents, and enterprises with legacy system integration needs. Conservatively 50,000-200,000 potential customer companies globally, with ACV potential from $5K (SMB usage-based) to $500K+ (enterprise managed integrations).

**SOM:** Intuned's near-term reachable market is the developer community building production automations -- the population that finds Playwright/Puppeteer too low-level but UiPath too enterprise-heavy. This middle market is underserved and represents a multi-hundred-million-dollar SAM.

**Structural tailwind:** The proliferation of AI agents that need web interaction creates a new, fast-growing demand vector. Every AI agent that needs to browse the web, log into portals, or extract unstructured web data is a potential Intuned customer.

---

## 6. Business Model

- **Usage-based pricing:** Priced by compute units consumed per automation run -- scrapers (jobs), integrations (runs), and AI agent usage
- **Developer tier:** Free or low-cost entry for individual developers and small projects
- **Team/Business tier:** Per-seat or usage-based plan with team collaboration and higher concurrency limits
- **Enterprise tier:** Custom contracts, SLA, dedicated support, managed integrations
- **Managed Integrations:** Service revenue model where Intuned's team builds and operates automations for customers

The usage-based model creates natural expansion revenue as customers' automation volumes grow. The managed integrations product line provides an additional monetization wedge and a land-and-expand path.

---

## 7. Competitive Landscape

| Competitor | Approach | Weakness vs. Intuned |
|---|---|---|
| Apify | Scraping platform with actor marketplace | Less developer-first, weaker AI generation layer |
| Browserbase | Browser infrastructure for AI agents | Infrastructure only, no code-gen or RPA layer |
| Steel.dev | Browser-as-API approach | Early stage, narrower scope |
| Playwright/Puppeteer (raw) | Open-source browser libraries | No managed infrastructure, no AI maintenance |
| UiPath / Automation Anywhere | Enterprise RPA platforms | No-code/low-code, high TCO, not developer-native |
| PhantomBuster | SMB scraping automations | Consumer-grade, not developer-first |

Intuned's key differentiation is the combination of: (1) code-native output (production-grade TypeScript/Python, not proprietary flow diagrams), (2) AI maintenance loop (automated self-healing), and (3) full infrastructure stack (stealth, auth, CAPTCHA, scheduling, observability). No single competitor delivers all three.

---

## 8. Team Assessment

**Faisal Ilaiwi -- Founder**

Ilaiwi's background is an unusually strong fit for this specific market:
- **Microsoft (6.5 years):** Built foundational software engineering skills at a company known for enterprise software and developer tooling
- **UiPath (3.5 years, Engineering Manager to Director of Engineering):** Grew a team from 2 to approximately 20 people; operated inside the world's largest RPA company; has firsthand knowledge of why legacy RPA platforms fail, what enterprise buyers actually need, and where the product gaps are
- **Founder motivation is domain-specific:** The company was founded to solve problems Ilaiwi personally experienced managing teams at UiPath -- a strong signal of problem authenticity and founder-market fit

The single-founder structure with a 15-person team suggests Ilaiwi has been able to recruit and retain talent, which is a positive organizational signal.

---

## 9. Traction & Go-to-Market

**Disclosed traction:**
- 15-person team (strong headcount for S22 batch at this stage)
- 5 product launches on YC indicating active product iteration
- Active customer usage (testimonials from Govsignals, Fibar.ai visible in site imagery)
- Enterprise Scraping product line suggests existing large-scale customers

**Go-to-market:**
- Developer-led: product discovery via Playwright community, developer forums, AI agent builder communities
- Content marketing: technical blog posts (Selector Forge, bot detection guide, Webwright integration) targeting developers researching automation problems
- Integration partnerships: Webwright integration suggests a broader ecosystem play
- Usage-based pricing lowers barrier to trial and creates bottom-up enterprise adoption

---

## 10. Risks & Mitigations

| Risk | Severity | Mitigation |
|---|---|---|
| Four pivots in four years -- is PMF truly found? | High | Current positioning is compelling; validate with ARR data and churn metrics |
| Browserbase/Steel.dev add AI code-gen layer | Medium | Intuned has execution head start; depth of AI agent is the moat |
| Large AI labs offer browser control natively | Medium | Infrastructure complexity (stealth, auth, CAPTCHA, scale) creates durable differentiation |
| Single founder scaling an enterprise sales org | Medium | 15-person team suggests this is working; assess sales team composition |
| Target websites increasingly detect and block automation | Medium | Intuned's stealth infrastructure is specifically designed for this arms race |
| Customer concentration risk | Unknown | Need to understand top 10 customer revenue concentration |

---

## 11. Investment Thesis & Recommendation

**Thesis:** Intuned is solving a genuinely hard, structurally important infrastructure problem -- reliable programmatic access to the web for software products and AI agents. The founder's domain expertise from inside UiPath gives him an unusually clear view of why existing solutions fail. The timing is favorable: AI agents' need for web interaction has created a new, fast-growing demand category that Intuned's infrastructure is well-positioned to serve. The code-native, AI-maintained approach is the right architectural answer to the brittleness problem that has plagued RPA for decades.

**Recommendation:** Positive. Diligence priorities: (1) current ARR and growth rate -- four years in, this should be meaningful; (2) net revenue retention; (3) when the current code-first AI automation positioning was adopted and what traction looks like under that specific frame; (4) competitive wins/losses analysis.

---

## Founder Questions

1. You have launched four distinct product lines over four years. When did you find the current positioning, and what does ARR growth look like in the last 12 months versus prior periods?

2. What is your current ARR, and what is your net revenue retention? Do customers typically expand over time as their automation volumes grow, or do you see significant churn?

3. Browserbase and Steel.dev are raising aggressively to build browser-as-infrastructure for AI agents. How do you think about your differentiation -- is the AI code-generation and maintenance layer your primary moat, or is it the infrastructure depth?

4. Your founder background inside UiPath is a major credibility signal. What specific insight from that experience most directly shaped the Intuned product, and where does Intuned specifically win against enterprise RPA deployments?

5. Who is your primary buyer today -- individual developers, product engineering teams, or enterprise procurement? What does a typical sales motion look like from first contact to contract?

6. The Managed Integrations product line suggests you are willing to run a services business alongside the platform. What is the margin profile, and is this a temporary GTM tactic or a long-term product line?

7. Anti-detection and stealth capabilities are central to your value proposition. What is your approach to staying ahead of detection techniques from Cloudflare, DataDome, Akamai, and others?

8. You mention that the AI agent self-heals automations when websites change. What is the actual success rate on autonomous self-healing, and what happens when it fails?

9. Seattle is not a traditional enterprise software sales hub. How has your location affected your ability to hire sales talent and access enterprise customers?

10. What is your fundraising plan, and what does the path to Series A look like in terms of ARR milestone, growth rate, and timing?
