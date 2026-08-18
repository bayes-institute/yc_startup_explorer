# Investment Memo: Skyvern
**Batch:** S23 | **Status:** Active | **Team:** 10 | **Location:** San Francisco
**Tagline:** Open Source AI Agent to Automate Browser Workflows via an API
**YC Group Partner:** Nicolas Dessaigne

---

## 1. Industry Reality and Underlying Pain

A substantial fraction of enterprise software workflows requires humans to interact with websites that have no API: legacy vendor portals, insurance platforms, government e-filing systems, procurement marketplaces, accounts payable portals, compliance submission portals, and thousands of bespoke web applications. These workflows are typically highly repetitive, rule-driven, and low in cognitive demand -- but they are performed by humans because building reliable automation against them has historically been prohibitively difficult.

Traditional Robotic Process Automation (RPA) -- the Selenium scripts, UIPath bots, and Automation Anywhere workflows that enterprises deployed in the 2015-2022 wave -- works by recording element selectors (XPaths, CSS selectors, element IDs) and replaying the interaction sequence. This approach is brittle: every time a website updates its layout, button label, or HTML structure, the bot breaks. Enterprise RPA deployments routinely require full-time "bot maintenance" headcount whose sole job is fixing broken automations when websites change. At scale, the maintenance cost of RPA can approach or exceed the labor cost it was supposed to replace.

The specific workflows Skyvern targets are illustrative: downloading invoices from 100 different vendor portals (each behind a login, 2FA, and a unique UI), completing insurance procurement forms on carrier websites, entering data into government compliance portals, scraping product pricing from competitor websites, and filling out contact forms across lead databases. These are real workflows consuming thousands of engineer and ops-staff hours per month at mid-to-large enterprises.

The deeper pain is that APIs are not coming to fix this. The long tail of web-based workflows -- government systems, legacy enterprise portals, specialized industry platforms -- will not build developer APIs. The web UI is the de facto interface, and it will remain so for the foreseeable future.

---

## 2. Why This Problem Deserves a Company Now

Browser automation with AI vision and reasoning became viable with the convergence of:

1. Multimodal LLMs with visual understanding: GPT-4V, Claude, and Gemini can now look at a screenshot of a web page and understand the semantic meaning of UI elements -- which button is the "Submit" button, what the dropdown contains, whether a checkbox is checked -- without needing an explicit selector mapping.

2. LLM-based planning and action sequencing: Modern LLMs can take a natural language task description, observe the current state of the browser, decide what action to take next, execute it, observe the result, and iterate. This is the core agentic loop.

3. Maturation of browser control infrastructure: Playwright, Puppeteer, and similar browser automation libraries provide reliable programmatic browser control. The missing piece was the intelligence layer to drive them, not the driver itself.

Skyvern's S23 timing placed it at the first wave of companies able to credibly claim "AI-powered browser automation that does not break when the website changes" -- because the agent reads the current page rather than replaying a recorded selector. The WebVoyager benchmark (85.8% on Skyvern 2.0) provides an independent public validation of capability.

The open-source strategy compresses the timeline to enterprise credibility: by making the core product open-source, Skyvern built developer trust and community distribution that would normally require 2-3 years of enterprise sales to establish.

---

## 3. What Customers Did Before

Companies managing high-volume browser-based workflows before Skyvern chose from:

- Manual human operators: Staff hired to log into portals, download files, copy data. Accurate but expensive and does not scale.
- RPA scripts (UIPath, Automation Anywhere, Blue Prism): Recorded browser automation that works until the website changes, then requires maintenance. Enterprise RPA deployments have high total cost of ownership including platform licensing, professional services for implementation, and ongoing maintenance.
- Custom Selenium/Playwright scripts: Cheaper than enterprise RPA but equally brittle, requires engineering time to build and maintain, and does not scale across many different target websites without proportional engineering effort.
- Vendor-specific APIs (when available): The ideal solution, but unavailable for the long tail of portals and legacy systems.
- Screen-scraping services: Third-party scraping APIs for data extraction use cases, but these are typically limited to data retrieval and cannot execute multi-step transactional workflows.

---

## 4. Product Mechanics

Skyvern's architecture:

- A natural language task description is provided via API or UI: "Log into the portal with these credentials, navigate to the Invoices section, download all invoices from the past 90 days, and return them as PDFs."
- Skyvern launches a browser session (using a rebuilt Playwright foundation -- Rustwright -- that is 70% lighter in memory and 2.55x faster).
- At each step, the agent takes a screenshot, passes it to an LLM with vision capabilities alongside the task context, receives an action (click, type, scroll, wait, extract), executes it, and iterates.
- The agent handles authentication complexity natively: CAPTCHA solving (built-in, no third-party service), 2FA and TOTP authentication flows, and proxy network routing (residential and datacenter proxies at country/state/zip-code granularity).
- Every run produces an explainability log: a summary of each action taken and the AI's reasoning, enabling humans to audit and debug automations.
- Data extraction returns structured output in JSON or CSV.

The open-source model (GitHub-hosted) allows self-hosted deployment for enterprises with data residency requirements, while Skyvern Cloud provides managed infrastructure.

Additional capability layers:
- Skyvern MCP Server: Allows other AI agents (Claude, GPT-based agents) to use Skyvern as a browser control tool -- positioning Skyvern as infrastructure in multi-agent stacks.
- Contact Form Agent: Purpose-built workflow for outbound sales/lead gen -- automating form submissions across directories and platforms at scale.
- Web Bench: A public benchmark for comparing AI browser agents -- a community/credibility asset.

---

## 5. Key Wedge and Differentiation

The wedge is the accounts payable / invoice download workflow: finance teams at companies with hundreds of vendor portals need to download invoices monthly, and this is a repetitive, high-frequency, clearly defined task where the cost of error (missed invoice, wrong period, wrong vendor) is measurable and the time savings are immediate.

Differentiation:

- Vision-first, selector-free: Skyvern's agent reads the current page state visually rather than relying on fragile selectors. This is the fundamental architectural differentiation from all legacy RPA approaches.
- Open source core: Developer trust, self-hosting option, and community-driven discovery are advantages that enterprise RPA vendors cannot replicate without hollowing out their licensing business.
- Rustwright: A custom Rust-based rewrite of Playwright that uses 70% less memory and runs 2.55x faster. This is a genuine infrastructure investment that lowers the cost per task and improves scalability.
- MCP integration: Positioning Skyvern as a browser control tool callable by other AI agents captures a rapidly growing market segment as multi-agent architectures become the norm.
- Benchmark leadership: 85.8% on WebVoyager is a public, verifiable claim. Benchmark performance in AI products functions as a proxy for real-world reliability.

---

## 6. Customer Profile

Primary buyers:
- Finance/AP teams at mid-market and enterprise companies managing multi-vendor invoice downloads and accounts payable workflows
- Procurement teams needing to collect quotes, check pricing, or submit orders across non-API procurement portals
- Sales/marketing teams using contact form automation for outbound lead generation
- Engineering teams that previously built and maintained custom Selenium scripts and want to replace them with an AI-native solution
- Insurance operations teams completing coverage applications, policy renewals, and claims submissions on carrier websites

Secondary buyers:
- AI application developers who need a browser control layer for their agents (MCP integration)
- Data teams doing competitive intelligence, pricing scraping, or public records collection

The open-source model means Skyvern has a developer adoption curve distinct from traditional enterprise software -- developers self-onboard, build internal tools, and then advocate for the managed cloud product to their organizations.

---

## 7. Business Model and Pricing

Pricing not publicly disclosed. The logical model:

- Open source self-hosted: Free, community-supported. Generates developer adoption and GitHub stars (distribution) rather than revenue. Converts to cloud via convenience and managed infrastructure.
- Skyvern Cloud: Usage-based pricing per task or per minute of browser session. Aligns cost directly with value delivered -- each task run corresponds to a workflow automation event.
- Enterprise contracts: Annual commitments for high-volume customers with SLA, support, and potentially dedicated infrastructure.

The open-source strategy is analogous to MongoDB, Elastic, or HashiCorp: build developer love with the OSS product, monetize at scale with the managed cloud offering and enterprise contracts. The risk of this model is OSS commoditization, but the managed service convenience and specialized capabilities (CAPTCHA, 2FA, proxy networks) create sufficient lock-in.

---

## 8. Competitive Landscape

- UIPath, Automation Anywhere, Blue Prism: Legacy enterprise RPA. Large installed bases, high switching costs, but architecturally brittle. Moving toward AI features but starting from a selector-based foundation.
- Microsoft Power Automate: Deep enterprise distribution through Microsoft 365. Adding AI features (Copilot Studio). The most dangerous incumbent for mid-market customers already in the Microsoft ecosystem.
- Browserbase: Developer-focused browser infrastructure company. More infrastructure than agent -- Skyvern could use Browserbase as a substrate.
- Operator (OpenAI): OpenAI's browser agent product. Massive distribution risk if OpenAI pushes hard into enterprise workflow automation.
- Claude Computer Use (Anthropic): Anthropic's computer use capability allows Claude to control browsers directly. Skyvern's MCP integration positions it as a layer that Claude can call, which is complementary for now -- but Anthropic expanding this into a standalone workflow product is a threat.
- Stagehand (Browserbase), MultiOn: AI browser agent startups in the same category with different architectural choices.
- Bardeen, Make (Integromat), Zapier: No-code automation platforms extending toward AI-driven browser steps.

The existential competitive risk is that OpenAI or Anthropic decide to compete directly in browser workflow automation with their massive model distribution advantage. Skyvern's defense must be: specialization (better at enterprise-grade reliability, CAPTCHA/2FA/proxy handling), open-source community, and integration depth within enterprise workflows.

---

## 9. Expansion Path

1. MCP ecosystem growth: As multi-agent AI architectures proliferate, Skyvern as the browser control tool callable by any AI agent becomes platform infrastructure. Every new AI agent framework that integrates Skyvern increases distribution without direct sales.
2. Vertical workflow specialization: Building purpose-built agents for specific high-value workflows -- insurance procurement automation, government filing, healthcare portal interactions -- where reliability requirements are highest and willingness-to-pay is largest.
3. Enterprise RPA replacement program: Positioning against UIPath/AA enterprise contracts as they come up for renewal. The total cost of ownership argument (no maintenance, resilient to UI changes) is compelling for enterprises with high bot maintenance costs.
4. Data extraction as a standalone product: The structured data extraction capability (JSON/CSV output from any website) is a product in its own right for data teams doing pricing intelligence, competitive analysis, and public records research.
5. Agentic workflow platform: Moving up the stack from task execution to workflow orchestration -- where Skyvern manages multi-step processes that combine browser automation with structured data outputs, document processing, and downstream system writes.

---

## 10. What Is Missing from Public Data

- Revenue and growth trajectory: Multiple launches indicate an active product and engineering team, but revenue figures and customer count are undisclosed. GitHub stars and developer community size provide a proxy but not a revenue signal.
- Enterprise contract depth: The open-source model means the GitHub community does not translate directly to paying customers. What is the conversion rate from OSS self-hosted to Skyvern Cloud, and what are the largest contract sizes?
- Reliability at scale: 85.8% on WebVoyager is state-of-the-art, but enterprise workflows require much higher reliability. How does Skyvern perform on the specific workflows customers actually run rather than the benchmark's general web navigation tasks?
- Rustwright status: The Rust Playwright rewrite is listed as a YC launch. Is it production-ready and powering Skyvern's own infrastructure, or still in testing?
- OpenAI/Anthropic competitive response: Has Skyvern seen customer behavior change following Operator and Computer Use launches?

---

## 11. Founder Interview Questions

1. You have an open-source GitHub repo with meaningful community engagement and multiple YC launches. What is the current Skyvern Cloud ARR, and what does the conversion funnel from OSS self-hosted users to paying cloud customers look like?

2. WebVoyager benchmark at 85.8% is impressive for web navigation in general. But enterprise workflows like multi-vendor invoice download or insurance form completion require much higher task completion reliability. What is your measured task completion rate on your top 3 highest-volume production workflows?

3. OpenAI Operator and Anthropic Computer Use are both moving into browser automation. Your MCP server positions Skyvern as a tool that Claude can call, which is complementary today. How does your positioning change if Anthropic decides to compete directly in enterprise workflow automation?

4. Rustwright -- your Rust rewrite of Playwright -- claims 70% memory reduction and 2.55x speed improvement. Is this powering your production infrastructure today, and what did the rewrite require in engineering time relative to its operational benefit?

5. The accounts payable use case (downloading invoices from hundreds of vendor portals) is your lead wedge. How many of your enterprise customers are using Skyvern primarily for AP automation, and what is the average number of portals per customer that you are automating?

6. CAPTCHA solving and 2FA handling are described as built-in. CAPTCHA providers (hCaptcha, reCAPTCHA) actively work to detect and block automated solving. What is your current solve rate across the major CAPTCHA providers, and how do you handle escalating arms-race dynamics?

7. What is the biggest category of workflows where Skyvern currently fails or has unacceptably low task completion rates, and what is the technical blocker?

8. The founders came from ML platform roles at Faire and Gopuff. How does that background specifically inform the product and GTM strategy for Skyvern, beyond general technical credibility?

9. What does "explainable AI" mean in practice for your enterprise customers -- are they actually reviewing the action-by-action logs, or is it primarily a sales feature that reduces buying concern without being used in production?

10. What is the revenue model decision you are optimizing for: usage-based pricing that scales with automation volume, or annual enterprise contracts that provide predictable revenue? And which model are your best customers actually on?
