# Sola -- VC Investment Memo

**Company:** Sola (Sola Solutions)
**Tagline:** Copilot for Robotic Process Automation
**Batch:** YC S23
**Location:** New York City, NY
**Website:** https://www.sola-solutions.com
**Status:** Active
**Team Size:** 5
**Founders:** Jessica Wu and Neil Deshmukh
**YC Partner:** Diana Hu
**Notable:** Raised 21M Series A (Fortune, August 2025; backed by Andreessen Horowitz / Conviction)

---

## 1. Industry Reality and Underlying Pain

Robotic Process Automation -- software that performs repetitive computer-based tasks by simulating human interactions with desktop and browser applications -- has existed as a commercial category since the early 2010s. The three major incumbents (UiPath, Automation Anywhere, Blue Prism) built multi-billion dollar businesses on the promise of automating repetitive knowledge work. But the reality of deploying traditional RPA is notoriously painful: bots are brittle, breaking whenever the underlying application changes its UI; implementation requires specialized developers and months of project scoping; maintenance costs often approach or exceed initial build costs; and the result is still a deterministic rule-based system that cannot handle exceptions or variations in workflow.

The gap between what enterprise buyers believed they were buying (a self-maintaining automation fabric) and what they actually got (a fragile collection of scripts requiring constant babysitting) is one of the most persistent disappointments in enterprise software. Gartner estimated in 2023 that 50% of RPA implementations fail or underperform expectations. The category never collapsed, but it also never delivered on its transformative promise -- largely because traditional RPA has no ability to interpret meaning, adapt to change, or handle the edge cases that constitute 20-30% of real-world process instances.

LLMs and computer vision fundamentally change what is possible. An AI-native automation agent that can read a screen, interpret its context, adapt its behavior when a UI changes, and handle exceptions by reasoning through them is a qualitatively different product from a DOM-traversal script.

---

## 2. Why This Problem Deserves a Company Now

The convergence of three technical developments makes 2023 the inflection point. First, GPT-4-class multimodal models can interpret screenshots and UI elements with sufficient reliability to ground automation decisions in visual context rather than brittle DOM or API selectors. This enables automation of legacy desktop applications -- the vast majority of enterprise software -- that cannot be automated through traditional web-automation approaches.

Second, the agentic AI paradigm (tool-calling, multi-step reasoning, self-correction) enables bots that can reason about their next action rather than following a predetermined script. When the UI changes or an unexpected state is encountered, an AI-native agent can decide what to do; a traditional RPA bot halts and errors.

Third, the self-service tooling (the copilot framing in Sola's positioning) enables automation-minded business users and analysts to build and maintain workflows themselves, bypassing the specialized developer bottleneck that made traditional RPA implementations expensive and slow.

The timing is further validated by 21M in institutional capital from Andreessen Horowitz and Conviction at the Series A -- investors with strong pattern recognition on platform-level infrastructure bets.
---

## 3. What Customers Did Before

Before AI-native automation tools like Sola, companies addressed repetitive workflow automation through:

- **Traditional RPA (UiPath, Automation Anywhere):** Capable but brittle, expensive to implement and maintain, requires dedicated RPA developers, and fails on unstructured or variable inputs
- **Manual data entry by human staff:** The default for processes too complex or variable for traditional RPA -- still the dominant approach for most mid-market companies
- **Offshore BPO:** Cheaper labor to perform repetitive tasks -- reduces cost but adds latency, introduces errors, and does not scale cleanly
- **Custom Python/Selenium scripts:** Developer-written automation for specific tasks -- works for technical teams but has no maintenance layer and breaks on UI changes
- **No-code workflow tools (Zapier, Make, Power Automate):** Excellent for API-connected cloud applications but blind to desktop applications and websites without APIs -- the majority of enterprise software in use today
- **SaaS vendors' own automation features:** Partial, vendor-specific, and do not address cross-application workflows

Each alternative either requires significant technical investment to set up, breaks frequently, or fails entirely on desktop applications and legacy systems.

---

## 4. Product Mechanics

Sola's described approach: go from a screen recording to a bot in any desktop or browser workflow. This show-do-not-code paradigm is the product's most accessible differentiation from traditional RPA.

The likely technical architecture:

- **Screen Recording and Intent Capture:** User records themselves performing a workflow; the platform captures UI interactions with visual context
- **LLM + Computer Vision Interpretation:** The recording is processed to extract the intent of each step -- not the pixel-level coordinates but the semantic meaning (select the customer dropdown, enter the invoice number from the PDF into the ERP field)
- **Bot Generation:** A workflow specification is generated that encodes the steps at a semantic level, enabling the bot to re-execute the workflow across different screen states, window positions, and data values
- **Self-Adapting Logic:** When the application changes its UI or an unexpected state is encountered, the AI component reasons about how to proceed rather than erroring out
- **Development Copilot:** A collaborative interface where automation-minded users can refine bot logic, add conditional branching, handle exceptions, and watch the logic self-develop in the face of new events
- **Monitoring and Observability:** A dashboard showing bot execution, success/failure rates, and exception queues for human review

The platform targets data entry and data scraping in manual filing and processing flows -- the bread-and-butter RPA use case but with dramatically better handling of variation and edge cases.

---

## 5. Key Wedge and Differentiation

**Screen recording as the input:** Eliminating the development environment entirely for initial bot creation dramatically reduces the barrier. An analyst who can perform a task can now automate it without writing code or learning a proprietary scripting language.

**AI-native resilience:** Bots that reason about their actions rather than following deterministic scripts are fundamentally more maintainable. The maintenance cost reduction is potentially as valuable as the initial build cost reduction.

**Copilot development model:** The copilot framing positions Sola not as a replacement for human judgment but as an accelerator -- the human remains in the loop for exception handling and logic refinement. This is a more honest and ultimately more successful positioning than the fully automated promise that traditional RPA oversold.

**Speed to first automation:** A traditional RPA implementation takes weeks to months; Sola's self-described workflow is screen-record to bot, implying deployment in hours or days.

**21M in institutional backing:** The Series A from Andreessen Horowitz provides capital for aggressive go-to-market and signals that sophisticated investors believe this is a platform-scale opportunity, not a point solution.
---

## 6. Customer Profile

**Primary buyers:** Automation-minded operations teams at mid-market and enterprise companies with significant volumes of repetitive computer-based tasks that span desktop and browser applications. Industries with the highest RPA adoption rates -- financial services, healthcare revenue cycle, insurance, logistics, HR operations -- are the natural targets.

**Ideal customer characteristics:**
- Existing familiarity with RPA (have tried or currently use UiPath/Automation Anywhere) -- they understand the value proposition but are frustrated with the maintenance burden
- Mix of legacy desktop applications and modern SaaS tools -- exactly the hybrid environment where traditional RPA fails and AI-native tools excel
- Operations teams with automation-minded analysts who are not developers but are technically capable
- Pain around bot maintenance cost exceeding build cost

**Alternative entry point:** Companies that have never tried RPA but have manual data entry or scraping workflows -- a greenfield motion that avoids the rip-and-replace challenge of displacing an incumbent.

---

## 7. Business Model and Pricing

No pricing is disclosed publicly. The standard models in the agentic automation space:

- **Seat-based SaaS:** Per user or per automation builder -- analogous to how Zapier and Power Automate price; predictable but may not scale with the value delivered
- **Bot-based or workflow-based pricing:** Per deployed bot or per workflow -- scales with adoption and aligns cost with value
- **Usage/consumption-based:** Per task execution -- highly aligned with customer value but creates revenue unpredictability
- **Hybrid:** Platform fee plus consumption-based usage pricing above threshold

Given the 21M raise, the company is likely investing heavily in go-to-market and has enough runway to optimize pricing over 18-24 months. The enterprise motion implies annual contracts in the 50K-500K range depending on user count and automation volume.

---

## 8. Competitive Landscape

The agentic/AI-native automation space has become intensely competitive following the 2023-2024 LLM wave:

- **UiPath:** The RPA incumbent, now building AI-native automation features (UiPath Autopilot) -- has existing enterprise relationships and deep ERP integrations but carries legacy architecture debt
- **Automation Anywhere:** Similar position to UiPath, also investing in AI overlay
- **Microsoft Power Automate + Copilot Studio:** Built into M365 enterprise agreements, making it zero-incremental-cost for many large organizations; strongest against organizations standardized on Microsoft
- **Zapier and Make/n8n:** Dominates API-connected cloud automation; limited on desktop/legacy applications, which is Sola's primary wedge
- **Bardeen, Relay.app, Lindy:** Newer no-code/AI-native automation tools; similar positioning but varying depth on desktop application support
- **Browser Use / Magnitude:** AI web agent frameworks that enable browser-based task automation; emerging technical infrastructure that could become competition or complement
- **Custom LLM-based automation built by large enterprises:** Large companies with AI engineering teams building internal automation

Sola's defensibility depends on the depth of its computer vision and reasoning layer for desktop applications -- the place where most competitors are weakest and where traditional RPA has historically held an advantage.
---

## 9. Expansion Path

1. **Vertical depth in high-value use cases:** Finance (invoice processing, reconciliation), healthcare (prior auth, EHR data entry), HR (onboarding workflows, HRIS data management) are the canonical high-value, high-volume RPA use cases -- going deep with pre-built workflow templates accelerates enterprise sales
2. **Platform for automation builders:** Become the development environment of choice for professional automation developers who want AI-assisted bot building -- broader TAM but requires more product investment
3. **Marketplace of pre-built automations:** A library of validated, ready-to-deploy automations for common workflows (AP invoice entry into NetSuite, Salesforce-to-ERP sync) reduces time-to-value and creates a content moat
4. **Enterprise deals with global deployment:** Major enterprises running thousands of automations globally represent multi-million-dollar contract opportunities
5. **AI agent layer on top of RPA:** As the automation fabric matures, add higher-order AI agents that orchestrate multiple automations toward a business outcome -- moving from task-level RPA to process-level AI

---

## 10. What Is Missing from Public Data

- Current ARR and customer count post-Series A
- Specific customer names and reference accounts
- The technical architecture of the computer vision layer -- how it handles resolution changes, multi-monitor setups, and application version updates
- Integration breadth (SAP, Oracle, Epic, Salesforce depth)
- Bot reliability metrics: success rate per run, exception rate, mean time to bot failure after UI change
- Team composition breakdown -- how many engineers vs. GTM post-raise
- Whether the founders have prior startup or enterprise software experience
- Average deal size and sales cycle length

---

## 11. Founder Interview Questions

1. Sola raised 21M at Series A from Andreessen and Conviction. What did the year between YC and that raise look like -- what milestones did you hit, what product risks did you retire, and what convinced those investors this is a platform play?

2. The screen recording to bot workflow is compelling as a demo, but production automation often requires complex conditional logic, exception handling, and multi-application orchestration. How do you handle that complexity -- does the copilot model work for sophisticated use cases or does it break down?

3. UiPath has spent 15 years building the world's best UI element recognition for desktop applications. What is Sola's computer vision capability relative to theirs on legacy Windows applications -- where do you win today, where do you lose, and how does the gap close over time?

4. One of the central claims of traditional RPA vendors was that maintenance costs are predictable. Sola's AI-adaptive approach implies a different failure mode -- if the AI reasons incorrectly, errors may be subtle rather than obvious. How do you give customers confidence in bot output quality?

5. Power Automate is bundled into most enterprise Microsoft 365 agreements at zero marginal cost. When you are selling into a Microsoft-standardized enterprise, how do you justify the Sola spend?

6. Who is your current median customer in terms of company size, industry, and use case? And who is the customer profile you are targeting with the 21M -- is it the same or a different segment?

7. The copilot framing suggests human-in-the-loop rather than fully autonomous execution. What percentage of bot runs complete fully autonomously versus requiring human intervention, and how is that trending?

8. Automation initiatives often die in enterprise organizations because of governance problems -- who owns bot maintenance, what happens when the builder leaves, how are bots audited. How does Sola's platform address the organizational and governance challenges, not just the technical ones?

9. Neil and Jessica -- what is each of your specific superpower in this company, and where do you rely on each other most?

10. If you could restart the company with what you know now, what is the one product or go-to-market decision you made in the first 12 months that you would change?
