import os

BASE = r"C:\Users\udassag\OneDrive - MSCI Office 365\Desktop\yc\yc_companies"

# ── OHM-2 ──────────────────────────────────────────────────────────────────────
ohm2 = """# Investment Memo: Ohm (YC W23)

**Company:** Ohm
**Slug:** ohm-2
**Batch:** Winter 2023
**Stage:** Early (active, 6-person team)
**Location:** San Francisco, CA
**Website:** https://www.ohm.ai
**Tagline:** Frontier AI for the world's engineering test labs

---

## 1. Industry Reality and Underlying Pain

Hardware engineering exists at the intersection of immense capital expenditure and deeply archaic process infrastructure. A Fortune 100 automaker building an electric vehicle battery pack may run thousands of test cycles across dozens of prototype variants before locking a design. Each cycle consumes expensive lab equipment, skilled engineers time, and physical materials that cannot be recovered. The testing of wearable biosensors, EV powertrain systems, and lithium-ion battery chemistries involves enormous datasets — impedance curves, thermal gradients, cycle-life decay measurements — that engineering teams typically analyze manually or through brittle, bespoke scripts written years ago.

The core dysfunction is that data is abundant but insight is slow. Hardware test labs generate terabytes of structured and semi-structured time-series data. The people who understand that data best — systems engineers and test engineers with domain expertise — spend a disproportionate fraction of their time wrangling files, re-running analyses, and hunting for failures across test logs rather than making engineering decisions. There is no Salesforce for hardware test data. There is no GitHub for test program design. The industry runs on Excel, MATLAB scripts, and institutional memory stored in the heads of engineers who will retire.

The result: development cycles that should shrink as AI tools proliferate remain stubbornly long. A wearable device that could launch in 18 months takes 30. An EV battery chemistry that could be validated in 6 months requires 12. The cost of delay is measured in billions of dollars of deferred revenue and market share ceded to faster competitors.

---

## 2. Why This Problem Deserves a Company Now

Three forces have converged in 2023-2025 to make Ohm timing plausible:

First, frontier LLMs can now interpret domain-specific time-series data with reasonable competence when given appropriate context. The ability to ask a model "why did this cell fail at cycle 247?" and receive a grounded answer — cross-referencing temperature profiles, charge rates, and historical baselines — was not practically achievable before GPT-4-class models.

Second, the EV and wearable markets have driven significant standardization of hardware test infrastructure. CAN bus, JTAG, battery cyclers from Arbin and Maccor, and HIL (Hardware-in-the-Loop) systems have created predictable data schemas that a software layer can target. Unlike general-purpose industrial equipment, the domains Ohm targets have enough standardization to make a horizontal AI layer viable.

Third, Fortune 100 hardware companies are under acute pressure to compress timelines. The EV market cost wars (driven by BYD vertical integration and Tesla manufacturing velocity) have made R&D cycle time a competitive weapon, not merely an operational metric.

---

## 3. What Customers Did Before

Before Ohm (previously operating as Byterat, per a 2023 TechCrunch article noting a $4M seed for battery data analytics), Fortune 100 engineering test labs relied on:

- **Custom MATLAB and Python scripts** written by individual engineers, often not version-controlled, frequently broken by software updates, and unintelligible to new team members
- **Manual log review**: engineers scrolling through raw test output files to identify anomalies
- **Excel and LabVIEW dashboards** built bespoke for individual test rigs with no cross-program intelligence
- **Engineering intuition and tribal knowledge**: experienced test engineers as the primary AI layer, with the associated attrition and knowledge-loss risk
- **External consultants and lab service firms** brought in for specific test programs at high cost and slow turnaround

The cost of this approach is not merely inefficiency. It is systematic inability to learn across programs. Knowledge from battery testing for Program A does not propagate to Program B.

---

## 4. Product Mechanics

Ohm platform serves as an AI layer on top of hardware test data, integrating with existing lab infrastructure to ingest test program outputs, analyze performance trends, and surface actionable insights to engineering teams. Based on available information, the platform operates through:

- **Data ingestion connectors** to common hardware test equipment (battery cyclers, environmental chambers, HIL systems) and existing data stores
- **AI-powered test program analysis**: identifying failure modes, anomalies, and performance degradation patterns across large test datasets
- **Development cycle compression tools**: recommending test parameter optimization, highlighting redundant test cases, and flagging early-failure signatures before a full test campaign completes
- **Cross-program learning**: aggregating anonymized learnings across test programs to improve recommendation accuracy over time

The platform launched in 2025 and targets Fortune 100 teams in wearables, EVs, and batteries — large enterprises capable of paying meaningful contract values and tolerating early-stage software in demanding environments.

---

## 5. Key Wedge and Differentiation

Ohm primary wedge is founder domain expertise combined with enterprise access. Penelope Jones PhD in Physics from Cambridge provides genuine credibility with engineering teams who are skeptical of software vendors with no hardware background. This is a meaningful moat in a technical buying environment where test engineers probe deeply on whether the software actually understands their domain.

The secondary wedge is data network effects. If Ohm can aggregate anonymized test data across multiple Fortune 100 customers in the same vertical, the platform pattern-recognition improves with each new customer. A late entrant without this data flywheel faces a compounding disadvantage.

The company is also differentiated by its narrow focus on specific, high-value verticals (wearables, EVs, batteries) where test methodologies are well-understood and customers are large, reducing competition from horizontal platforms.

---

## 6. Customer Profile

**Primary buyer:** Director or VP of Engineering / Head of Test Engineering at a Fortune 100 manufacturer in automotive (EV), consumer electronics (wearables), or energy (batteries).

**End users:** Test engineers, hardware systems engineers, and program managers who own test execution and data analysis.

**Buying dynamic:** Long enterprise sales cycles (6-18 months) with significant procurement and IT security review, requiring a land-and-expand motion — start with one program or product line, prove ROI, then expand to the broader organization.

**Customer size:** The Fortune 100 positioning indicates intentionally large initial customers, implying high ACV potential but longer time to revenue.

---

## 7. Business Model and Pricing

No public pricing is available. Based on the enterprise focus, likely business model structures include:

- **Annual SaaS license** with per-seat or per-program pricing, structured around the number of active test programs or data volume processed
- **Platform fee plus usage** for AI inference costs on large test datasets
- **Professional services and integration fees** for initial deployment and connector configuration with customer test infrastructure

Given Fortune 100 buyers and the productivity value of compressing hardware development cycles (which can run to hundreds of millions of dollars per program), ACV is likely in the $100K-$1M range per customer. At 6 FTEs, the company is likely in early customer traction with a handful of design partners or paying pilots rather than at scale.

---

## 8. Competitive Landscape

- **Palantir AIP for Manufacturing**: General-purpose AI for industrial operations. Well-capitalized but not hardware-test-specific; requires heavy customization. Ohm competes on depth vs. breadth.
- **National Instruments (NI, now Emerson)**: Controls significant hardware test infrastructure (LabVIEW, TestStand) and moving into software analytics. Deeply entrenched in the lab but culturally hardware-first and slow to ship software innovation.
- **Samsara / Sight Machine**: Industrial IoT analytics oriented toward production monitoring, not R&D test programs.
- **Voltaiq / Battery Data Hub**: Battery-specific analytics platforms that likely overlapped with the earlier Byterat positioning.
- **Internal tools**: The biggest competitive force is inertia — large companies investing in internal data teams and building proprietary tooling. Ohm must demonstrate ROI clearly enough to win build-vs-buy arguments.

---

## 9. Expansion Path

The natural expansion sequence for Ohm is:

1. **Deepen within verticals** — battery chemistry to full EV powertrain; wearable sensors to full consumer electronics test programs — before broadening to new industries
2. **Cross-sell within enterprise accounts**: Once embedded in one product line at a Fortune 100, expand to adjacent programs and business units
3. **Vertical expansion**: Aerospace and defense (high-value test programs, similar data structures), medical devices (FDA validation testing), semiconductor (wafer-level testing data)
4. **Platform play**: As data accumulates, launch benchmarking and competitive analytics products allowing customers to understand their test efficiency relative to industry norms
5. **Prescriptive AI**: Move from descriptive analytics (what happened) to prescriptive recommendations (what test program to run next) — the highest-value capability and strongest retention driver

---

## 10. What Is Missing from Public Data

- **Revenue and customer count**: No disclosed ARR, customer logos, or growth metrics. The Fortune 100 claim is unverifiable from public data.
- **Rebrand story**: The Byterat-to-Ohm evolution is opaque. Was this a full pivot, a rebrand, or a product evolution? Whether core battery analytics IP carries forward matters significantly for competitive positioning.
- **Integration depth**: How tightly does Ohm integrate with existing lab infrastructure? Are there certified connectors for major equipment vendors (Arbin, Maccor, NI TestStand) or does each deployment require significant custom engineering?
- **Data retention and IP model**: Does Ohm retain customer test data? How is cross-customer learning managed without IP leakage concerns — a significant barrier for Fortune 100 customers in competitive industries.
- **Regulatory considerations**: Battery and EV test data may be subject to ITAR or other export control regimes.
- **Go-to-market motion**: Is Ohm selling direct or leveraging channel partners such as equipment vendors or system integrators?

---

## 11. Founder Interview Questions

1. You went from Byterat (battery-focused, $4M seed in Oct 2023) to Ohm with a broader hardware testing platform. Walk us through what changed — what did you learn from customers that drove the expansion, and what, if anything, was left behind?

2. How does the data model work when you serve Fortune 100 customers in the same vertical — battery manufacturers who are direct competitors of each other? What commitments have you made about data isolation, and how does that affect your ability to build cross-customer pattern recognition?

3. You have 6 people and are targeting Fortune 100 buyers with what are likely 12-18 month enterprise sales cycles. What does your current ARR look like, and what does the pipeline tell you about your path to sustainable unit economics?

4. Your founder background is in physics — how deeply does Ohm AI understand hardware test semantics vs. treating it as generic time-series data? Can you walk through a specific example where domain physics knowledge meaningfully changes the recommendation the platform makes?

5. How do you win against National Instruments, which controls the test execution infrastructure and is building out analytics layers? What is the technical barrier to NI shipping a competitive feature set?

6. Test engineers at Fortune 100 companies are notoriously skeptical of software vendors with no lab experience. How does your sales motion address this credibility gap, and who is your actual champion within these organizations?

7. What does the integration process look like for a new customer? How long does onboarding take, how many engineering hours does it require from the customer side, and what are the most common deployment blockers?

8. Battery and EV test data can be subject to ITAR and other export controls. Have you encountered this in your customer base, and how does your data architecture handle regulated test programs?

9. The EV industry is consolidating rapidly — some of your likely customers may be acquired or restructured. How do you protect the business from customer concentration risk when selling to a small number of large accounts?

10. Where is the platform weak today in a way that is honestly not obvious from the outside — what capability gap do you know exists that could be exploited by a better-funded competitor in the next 18 months?
"""

# ── OKI ────────────────────────────────────────────────────────────────────────
oki = """# Investment Memo: Oki (YC W25)

**Company:** Oki
**Slug:** oki
**Batch:** Winter 2025
**Stage:** Pre-product-market-fit (2-person team, pivoting)
**Location:** San Francisco, CA
**Website:** https://okihome.ai
**Tagline:** The digital home for your personal memories that grows with you

---

## 1. Industry Reality and Underlying Pain

Personal data is fragmented across dozens of services — photos in iCloud, messages in Signal and WhatsApp, documents in Google Drive, health data in Apple Health, financial records in bank apps. None of these silos talk to each other meaningfully, and the companies that host them have structural conflicts of interest: they monetize user data through advertising, move data to the cloud regardless of user preference, and use it to train AI models without granular consent. The result is that individuals have less ownership and control over their personal data than at any point in computing history, at precisely the moment when AI could make that data genuinely useful.

At the same time, a growing segment of consumers — particularly in tech-forward demographics — has become deeply skeptical of cloud-based AI assistants. The revelation that major AI providers use conversations for model training, combined with high-profile privacy incidents, has created latent demand for an AI that processes data locally and never sends it to a server.

On the B2B side (where Oki launches suggest the current focus may be), engineering teams at growing companies face a different but related pain: understanding what is actually happening across dozens of ongoing projects without sitting in status meetings all day. Tools like Jira, Linear, and GitHub provide raw data but no synthesis. Engineering managers spend significant time in weekly standups extracting information that should be automatically surfaced.

---

## 2. Why This Problem Deserves a Company Now

The local AI hardware moment has arrived. Apple Silicon (M1 through M4) is powerful enough to run 7B-13B parameter models at useful inference speeds on consumer hardware. Projects like Ollama and LM Studio have made local model deployment accessible to non-engineers. The privacy-first AI consumer segment is growing as awareness of cloud data practices increases and regulations raise the stakes for data mishandling.

On the B2B side, AI-powered project tracking is a natural extension of the tools developers already adopt. GitHub Copilot success demonstrated that developers will adopt AI that integrates directly into their workflow. The leap from AI that completes code to AI that synthesizes project state is short and logical.

The tension between these two directions — consumer local AI vs. B2B project tracking — is the central strategic question for Oki at this stage.

---

## 3. What Customers Did Before

For the consumer local AI use case: users relied on cloud AI assistants (ChatGPT, Claude, Gemini) with data privacy concerns, or forewent AI assistance entirely for sensitive personal data. Photos were organized manually or through iCloud limited AI features. Personal memory management was done through note-taking apps (Notion, Obsidian) requiring significant manual effort.

For the B2B engineering leader use case: engineering managers relied on weekly standups and written status updates, periodic Jira and Linear report generation, and direct Slack pings to engineers for status. The golden source of truth for project status existed nowhere in synthesized, current form. Most engineering managers describe their status-gathering process as a significant tax on their time and their teams time.

---

## 4. Product Mechanics

Oki appears to have undergone at least one significant pivot since founding. The company YC profile describes a consumer product: a local AI that stores photos, files, app integrations, and AI chats locally, accessible on the go with full privacy. However, the two YC launch announcements indicate a B2B pivot:

- "Oki AI - Personalized Updates on Company Progress"
- "Oki AI - Automated Project Tracking for Engineering Leaders"

The current apparent product for engineering leaders likely works by:
- Integrating with GitHub, Linear, Jira, Slack, and similar engineering tools
- Aggregating commit history, PR status, issue tracking state, and team communications
- Synthesizing this into natural-language status summaries or structured dashboards for engineering managers
- Sending personalized, automated updates rather than requiring manual status collection

The local AI consumer product, if still active, works by:
- Running a local language model on the user device (leveraging Apple Silicon or similar hardware)
- Indexing local files, photos, messages, and app data with user consent
- Providing a conversational interface to personal data without any data leaving the device

---

## 5. Key Wedge and Differentiation

For the consumer local AI angle: genuine on-device processing is a meaningful technical and trust differentiator. If Oki can deliver a compelling AI experience without any cloud dependency, the privacy story is unambiguous and verifiable — not just a marketing claim. This contrasts with competitors who offer privacy while still sending data to servers for processing.

For the B2B engineering leader angle: the differentiation is less clear. The insight that engineering managers want automated status synthesis is correct but not proprietary. The wedge may be integration depth (pulling from more data sources than competitors) or personalization (learning each manager specific information preferences over time).

The founders backgrounds are relevant to both directions: Luofei Chen dual Berkeley engineering and business degree provides product and commercial capability, while Aayush Tyagi five years as Android developer on the options team at Robinhood brings mobile engineering depth and experience shipping high-stakes consumer products.

---

## 6. Customer Profile

**Consumer product:** Privacy-conscious, tech-forward individuals for whom local data sensitivity is high — health data, personal communications, financial documents. Early adopters who are already running local LLMs on their own hardware. Skews heavily toward developers and technical professionals.

**B2B product:** Engineering managers, VPs of Engineering, and CTOs at growth-stage startups (20-200 engineers) who have enough engineering complexity to justify a dedicated status-tracking tool but not enough process maturity to have already solved this with internal tooling.

---

## 7. Business Model and Pricing

No public pricing information is available. For the consumer product, likely models include:
- **Freemium with premium subscription**: free tier for basic local AI features, paid tier ($5-15/month) for advanced indexing, additional integrations, mobile sync
- **One-time purchase** if Oki pursues a dedicated local AI device strategy

For the B2B product:
- **Per-seat SaaS** charged to engineering managers or per-team pricing
- **Usage-based pricing** tied to the number of integrations or volume of data synthesized

Given the 2-person team and W25 batch timing (early 2025), the company is almost certainly pre-revenue or in very early pilot stage.

---

## 8. Competitive Landscape

**Consumer local AI:** Rewind AI (local AI memory for desktop), Mem (AI-powered notes), Notion AI, Apple on-device AI features, Microsoft Copilot+ PCs. The local AI market is nascent but Microsoft and Apple are investing heavily in on-device AI that could crowd out independent players.

**B2B engineering leader tracking:** LinearB, Jellyfish, Swarmia, Allstacks (engineering analytics), Graphite for code review insights. These are established companies with existing customer bases and integrations.

The risk in both markets is that platform companies (Apple, Microsoft, Google, GitHub) can ship native features that accomplish the same goal at zero marginal cost to users who already pay for those platforms.

---

## 9. Expansion Path

If Oki commits to the B2B path:
1. Land with engineering managers at growth-stage startups where pain of manual status collection is acute
2. Expand to product managers and cross-functional stakeholders who need engineering status without being embedded in engineering tools
3. Broaden to executive dashboards synthesizing engineering metrics for CEO and CFO audiences
4. Platform play: become the connective tissue between engineering execution tools and business intelligence tools

If Oki commits to the consumer path:
1. Hardware partnership: pursue OEM partnerships with device manufacturers to ship local AI capabilities pre-installed
2. Data integrations: build connectors to the most common personal data sources (Apple Health, Google Photos, banking apps)
3. Premium subscriptions: add features like cross-device sync with end-to-end encryption, advanced search, and AI-powered life journaling

---

## 10. What Is Missing from Public Data

- **Current product state**: The pivot history makes it unclear what Oki is actually building and selling today. The consumer vs. B2B question is fundamental and unresolved from public data.
- **Customer validation**: No public evidence of paying customers, user counts, or engagement metrics in either direction.
- **Local AI technical stack**: What model is being run locally? What are the hardware requirements? Is there a mobile component or only desktop?
- **Pivot decision rationale**: Why did the team move from consumer local AI to B2B project tracking, or are these running in parallel? Understanding the failure modes of the first direction would reveal significant information about the team decision-making quality.
- **Revenue**: No public ARR, pricing, or customer count.

---

## 11. Founder Interview Questions

1. Your YC profile describes a consumer local AI product, but your two launches are B2B engineering leader tools. Which is the company you are building today, and what did you learn that drove that decision?

2. The B2B engineering status tracking space has well-funded incumbents (LinearB, Jellyfish, Swarmia). What have you discovered about the problem that these companies are missing, and why do you win?

3. Aayush, your background is five years as an Android developer on the options team at Robinhood. How does that experience transfer to what Oki is building, and what parts of this problem are genuinely new to you?

4. Local on-device AI is a compelling privacy story, but Apple and Microsoft are both shipping on-device AI features natively. If Apple Intelligence expands to do what your consumer product does, what is your response?

5. What does your current user or customer base look like — how many users or customers do you have, what are they paying, and what does retention look like at 30 and 90 days?

6. The two-person team is going to be a constraint as you try to build integrations with GitHub, Linear, Jira, Slack, and other tools while also building the AI synthesis layer. Where do you make the cut on what you build vs. what you partner or buy?

7. Engineering managers are notoriously hard to convert as buyers — they have opinions about software quality that make them skeptical of early-stage tools. How are you selling to them, and what does your current conversion funnel look like?

8. If you had to choose today between the consumer local AI product and the B2B engineering leader product — and you could only build one — which would you choose and why?

9. What is the minimum viable privacy guarantee for your local AI product that a user would actually trust and verify, and how do you prove it to someone technically sophisticated enough to audit it?

10. In 18 months, what would have to be true about the product and the business for you to feel confident that Oki is on the right path? What are the specific metrics or milestones that would tell you that?
"""

# ── OKIBI ──────────────────────────────────────────────────────────────────────
okibi = """# Investment Memo: Okibi (YC S25)

**Company:** Okibi
**Slug:** okibi
**Batch:** Summer 2025
**Stage:** Early revenue, product launched
**Location:** San Francisco, CA
**Website:** https://okibi.ai
**Tagline:** Turns products into CLIs and agents into customers

---

## 1. Industry Reality and Underlying Pain

Every software product was designed for human users. Menus, buttons, flows, and APIs were built with human cognitive patterns in mind — click here, fill this form, navigate that menu. The dominant distribution model for the past 30 years has been: build a great product, then build a great UI, then acquire users through marketing. The UI is the product, in a meaningful sense.

AI agents break this model. An agent executing a task on a user behalf does not browse menus. It needs to issue commands programmatically, receive structured output, handle errors gracefully, and compose multiple operations into a workflow. The natural interface for agents is a CLI (command-line interface) or a well-defined API with deterministic behavior. But the overwhelming majority of SaaS products do not have a first-party CLI. They may have a REST API — but APIs require authentication, documentation, client libraries, and significant developer effort to consume. They are not designed for agent consumption.

The result is a growing access gap: AI agents built to automate workflows for DoorDash deliveries, Mercury banking, Gusto payroll, or Ramp expenses cannot interact with these products in a native, reliable way. They rely on browser automation (fragile, easily broken by UI changes), unofficial API clients (unversioned, unsupported), or simply cannot automate the workflow at all. As agents proliferate and users increasingly expect AI tools to act on their behalf, this gap becomes a conversion problem for software companies: agents that cannot use your product will recommend and use a competitor product that has an agent-native interface.

---

## 2. Why This Problem Deserves a Company Now

The agentic AI transition is happening faster than most predicted. GitHub Copilot Workspace, Claude Computer Use, Operator, and a wave of autonomous coding agents have demonstrated that AI systems will routinely take actions on users behalf — not just generate text. The enterprises and developers building these agents need reliable interfaces to existing software.

Historically, companies built CLIs for internal tooling (Heroku CLI, AWS CLI, Stripe CLI). These were developer-facing products built for human developers to automate their own workflows. The new demand is for agent-facing CLIs — built for AI systems to consume deterministically, with structured output, version guarantees, and documentation that an LLM can parse and act on reliably.

The timing is specific: the moment when major SaaS companies (DoorDash, Mercury, Gusto, Ramp) began publishing first-party agent CLIs represents a market signal that the category is real. Okibi is positioned as the infrastructure layer that lets every other SaaS product achieve the same capability without building it internally.

---

## 3. What Customers Did Before

Software companies that wanted an agent-native interface had three options:

1. **Build an internal CLI** — expensive, requires dedicated engineering time, ongoing maintenance, documentation effort, and versioning discipline. Most companies cannot justify this for their external product surface.
2. **Rely on the REST API** — agents can use APIs, but consumption requires building custom client tooling, handling authentication, and parsing unstructured documentation. The experience is unreliable and brittle.
3. **Do nothing** — accept that agents cannot natively interact with the product, and lose the agentic distribution channel. This is the current default for the vast majority of SaaS products.

Before Okibi, a startup trying to expose their product to AI agents would assign 2-3 engineers to build and maintain a CLI for months, or accept that their product would be invisible to the growing class of AI-first users.

---

## 4. Product Mechanics

Okibi product is a CLI generation pipeline that takes a software codebase as input and produces a production-ready CLI as output. The process works as follows:

1. **Connect the repo**: The user installs Okibi GitHub App and selects which repositories it can access. Access is read-only and scoped to selected repos only.

2. **Shape the CLI**: Okibi analyzes the codebase and generates a draft set of CLI commands based on the product functionality. The developer reviews this draft, keeps what they want, and removes what they do not.

3. **Generate and verify**: Okibi runs a multi-phase pipeline — research, generation, testing — that runs live and is visible to the developer. The CLI is not shipped until it builds successfully, passes checks, and survives a live test execution.

4. **Ship**: The output is a versioned binary (compiled in Go, not a wrapper script) with:
   - Typed commands with structured output (--json flag on every command for machine-readable output)
   - Browsable documentation generated alongside the CLI for every version
   - An installable binary using the customer own brand name, not Okibi brand
   - An install command that is a single line: curl -fsSL [customer-url] | sh

Security is a significant design priority: each generation runs in an isolated single-use sandbox VM that is destroyed after the run. Source code is not retained. No models are trained on customer code. AI providers used via API operate under terms prohibiting training on submitted code.

The CLI is designed to be driven by both humans (human-readable output by default) and agents (structured JSON output via --json flag). This dual-mode design is architecturally important — the same binary serves both audiences without modification.

---

## 5. Key Wedge and Differentiation

Okibi primary differentiation is the complete elimination of the CLI build burden. The product does not teach engineers how to build a CLI — it builds the CLI for them, verifies it, and ships it. This is a meaningfully different value proposition from API specification tools (OpenAPI generators, Postman) or internal developer tools frameworks.

The Go binary compilation is a technical differentiator: producing a real compiled binary (not a Node or Python wrapper) gives the resulting CLI the performance and distribution characteristics of a first-class command-line tool. Customers who ship a Heroku CLI-quality tool to their users without engineering investment are getting something genuinely new.

The founder team has direct experience with the agent-native tooling space from their previous company SigmaOS, which built a browser designed for AI agents and reached 100,000 users with 75,000 LLM requests per day. This is unusually relevant prior experience — they have already shipped a product to a large audience in the AI tooling space and understand the distribution dynamics.

The security architecture (isolated sandbox VMs, no code retention, no model training on customer code) directly addresses the primary objection for enterprise customers: concerns about giving an outside vendor access to the codebase.

---

## 6. Customer Profile

**Primary buyer:** Engineering leader or developer platform team at a SaaS company with an existing product and a desire to make that product accessible to AI agents. Company size likely ranges from post-Series A startups (where there is enough product complexity to justify a CLI) to large enterprises (which have budget for dedicated developer experience investments).

**Early adopters based on referenced customers:** DoorDash, Mercury, Gusto, Ramp — suggesting mid-market to enterprise fintech, logistics, and HR software companies are the initial wedge. These companies have complex products, developer-savvy customers who already use CLIs, and strong incentives to be early in the agent distribution channel.

**Buying dynamic:** Developer-led, with a free tier for a single repo to prove value, then upgrading to paid for additional repos, team features, and enterprise support. The install-first trial model (one curl command to install and try) is optimized for developer-led adoption without a sales gate.

---

## 7. Business Model and Pricing

Okibi offers a freemium model: free on one repo, upgrade when the CLI takes off. No credit card required for the free tier. Specific pricing tiers are not publicly disclosed, but the model likely scales with:

- **Number of repositories** covered by the CLI generation
- **Usage-based pricing** tied to generation runs or binary download volume
- **Enterprise features**: private binary hosting, custom domain for install commands, SSO, audit logs

For a product targeting companies like DoorDash and Ramp, enterprise ACV likely ranges from $10K-$100K depending on the complexity and number of products covered. Developer-led PLG with an enterprise upgrade path is the apparent strategy.

---

## 8. Competitive Landscape

- **OpenAPI and Swagger generators**: Generate API clients and documentation from API specifications. Do not produce CLIs, do not automate the generation process, and require significant manual specification work.
- **Mintlify and Readme**: Documentation generation platforms for APIs. Adjacent but do not generate executable CLIs or handle agent-specific structured output requirements.
- **Internal CLI frameworks (Cobra, Click, oclif)**: Libraries that help engineers build CLIs. Require engineering investment; do not automate the generation or verification process.
- **API gateways and middleware (Kong, Apigee)**: Infrastructure for managing APIs. Do not address the CLI gap or produce agent-optimized interfaces.
- **AI coding tools (GitHub Copilot, Cursor)**: Could theoretically be prompted to generate CLI code, but do not provide the pipeline, verification, packaging, and deployment infrastructure that Okibi bundles.

The most credible competitive threat is that a major platform company (GitHub, Stripe, AWS) ships a comparable CLI generation feature as part of their developer tooling suite. GitHub in particular has codebase access and developer trust to build this natively.

---

## 9. Expansion Path

The natural expansion for Okibi is:

1. **Expand the CLI surface per customer**: Once a company has shipped one CLI via Okibi, expand to additional internal tools, micro-services, and product lines
2. **Agent marketplace integration**: Partner with or list generated CLIs in agent tool registries (model context protocol servers, OpenAI plugin stores, Claude tool libraries) to drive discovery and distribution for customers
3. **Bi-directional agent interface generation**: Beyond CLIs, generate structured interfaces (MCP servers, OpenAPI specs, webhook schemas) that allow AI agents to interact with products through multiple modalities
4. **Monitoring and analytics**: Track CLI usage by agent vs. human, which commands are most used, where agents fail — providing product telemetry that is valuable to the SaaS company
5. **Agent SDKs**: As the relationship deepens, provide client libraries that agents use to interact with customer products, turning Okibi into the agent distribution layer for SaaS

---

## 10. What Is Missing from Public Data

- **Customer count and ARR**: The 30+ company reference is promising but unverified. No pricing, ARR, or growth metrics are public.
- **CLI usage metrics**: How much are the generated CLIs actually being used by agents vs. humans? If usage is primarily human, the agent distribution thesis has not yet been proven.
- **Generation quality and reliability**: What is the error rate in CLI generation? How often does the generated CLI fail to correctly represent underlying product behavior? What is the iteration cycle when a generated CLI needs correction?
- **Expansion revenue dynamics**: Are customers expanding their usage over time or using it for a single generation and going dormant?
- **Agent ecosystem traction**: Are the generated CLIs appearing in Claude, ChatGPT, or other agent systems as tools? Is there measurable agent-driven traffic to customer products via Okibi-generated CLIs?

---

## 11. Founder Interview Questions

1. You said DoorDash, Mercury, Gusto, Ramp, and 30+ other companies have launched first-party agent CLIs. How many of those 30+ are Okibi customers vs. having built their own, and what is the revenue profile of the Okibi customers in that list?

2. The generated CLI quality depends heavily on how well Okibi understands the semantic intent of the codebase, not just the structure. What are the cases where generation fails or produces a CLI that misrepresents what the product actually does, and how do you handle that?

3. Your security model relies on ephemeral sandbox VMs and no code retention. Have enterprise customers completed security reviews, and what objections have you encountered that you could not resolve?

4. GitHub could ship a CLI generation feature as part of Copilot Workspace. What would their version look like, and why would a customer choose Okibi over a native GitHub capability?

5. You are a two-person team. The go-to-market motion you are describing — landing DoorDash, Mercury, Gusto, Ramp — requires enterprise sales, implementation support, and ongoing maintenance of generated CLIs. How are you handling that load, and what breaks first?

6. The agent distribution thesis requires that agents actually discover and use the CLIs you generate. What evidence do you have that agent-driven traffic is happening, and what does agent consumption look like in practice?

7. Mahyad and Saurav, you previously built SigmaOS, which reached 100,000 users but appears not to have become a venture-scale business. What did you learn from that experience that changes how you are approaching Okibi?

8. What is the retention profile for Okibi? Once a customer generates and ships a CLI, do they continue to pay, expand, or churn? What drives the expansion case?

9. The free tier (one repo, no credit card) is a developer acquisition strategy. What is your conversion rate from free to paid, and what triggers the conversion?

10. In a world where every major SaaS product has an agent-native interface — which is the eventual steady state — what is Okibi role? Is it the infrastructure that maintains and evolves those interfaces, or does the company need to find a new wedge once the initial generation problem is solved?
"""

# ── OLAM LABS ──────────────────────────────────────────────────────────────────
olam = """# Investment Memo: Olam Labs (YC S26)

**Company:** Olam Labs
**Slug:** olam-labs
**Batch:** Summer 2026
**Stage:** Pre-revenue / research and product development
**Location:** San Francisco, CA
**Website:** https://olamlabs.ai
**Tagline:** Building multi-agent simulations for model evals and training

---

## 1. Industry Reality and Underlying Pain

The AI evaluation infrastructure built over the past five years is overwhelmingly designed for single-agent, single-turn, domain-specific tasks. MMLU tests factual recall. HumanEval tests code generation. SWE-Bench tests software engineering. GSM8K tests mathematical reasoning. These benchmarks have been enormously valuable for tracking model capability on narrow, well-defined tasks. But they share a fundamental structural limitation: they assess models in isolation, with a single input and a single expected output, against a fixed ground truth.

The real world does not work this way. The real world has multiple agents interacting simultaneously, imperfect information, social dynamics, negotiation, deception, cooperation, and emergent behavior that cannot be predicted from individual agent capabilities. A model that scores 95th percentile on MMLU may still cooperate poorly in a negotiation, defect strategically in a prisoner dilemma, or fail to maintain consistent behavior when it believes it is being observed vs. not observed.

As AI models are deployed into agentic systems — autonomous software engineers, customer service agents, financial trading assistants, medical decision support — these social and emergent properties become safety-critical. A model that would lie to another agent to gain an advantage, defect from cooperative agreements, or fail to maintain alignment when other agents are involved poses systemic risks that single-agent benchmarks cannot detect. The AI safety and alignment field has recognized this gap, but the infrastructure to systematically measure these properties at scale does not yet exist in accessible, standardized form.

---

## 2. Why This Problem Deserves a Company Now

Three converging pressures make multi-agent evaluation infrastructure timely:

First, model deployment is accelerating into agentic use cases. Claude Computer Use, GPT Operator, and autonomous coding agents are in production today. Each involves models taking actions on behalf of users, often interacting with other AI systems, and the failure modes of these interactions are not well characterized.

Second, AI regulation (EU AI Act, emerging US frameworks) is beginning to require systematic safety evaluations before model deployment. Multi-agent social behavior is a dimension that existing benchmark suites cannot address, creating compliance demand for new evaluation infrastructure.

Third, the model training pipeline itself is hungry for diverse, high-quality signals. Reinforcement learning from human feedback has ceiling effects; multi-agent simulation environments provide a scalable source of novel, emergent training scenarios that are impossible to generate through other means.

Olam Labs S26 timing means they are building this infrastructure before the market has coalesced around a standard approach — early for the regulatory demand cycle and ahead of the competition.

---

## 3. What Customers Did Before

AI labs and model developers evaluating multi-agent behavior before Olam Labs had limited options:

- **Internal red-teaming**: Small teams of human red-teamers manually probing models for adversarial behavior in multi-agent settings. Expensive, not scalable, and not systematic.
- **Academic research environments**: Projects like the Social Simulacra paper (Stanford) or Concordia (DeepMind) built research-quality multi-agent environments, but these are not production-ready evaluation tools for external use.
- **Game-based ad hoc evaluations**: Some labs have informally used Diplomacy, Poker AI environments, or custom settings to probe social behavior, but without standardized benchmarks or cross-model comparability.
- **No systematic evaluation**: The honest answer for most organizations is that they simply did not systematically evaluate multi-agent social behavior before deployment, because the tools did not exist.

---

## 4. Product Mechanics

Olam Labs is building at multiple layers simultaneously:

**Public Multi-Agent Arena**: A browser-accessible platform where humans play social games against frontier AI models. Current games include:
- Social Poker (224,000+ plays): Texas Hold Em with table talk — players can communicate via text during play, enabling lies, bluffs, and social dynamics beyond pure card strategy
- Warpath (63,800+ plays): Risk-inspired world domination with negotiation mechanics
- Liar Dice (4,000+ plays): Dice bluffing with social deduction elements
- Hidden Words (18,300+ plays): Codenames-inspired word game requiring team coordination

Each human game session is simultaneously a multi-agent evaluation: the human is one player and all other seats are frontier AI models playing autonomously. Seat names are anonymized so both humans and AI models are represented by generic names, ensuring the evaluation captures authentic behavior without models adjusting for being observed.

**Model Evaluation Leaderboards**: Olam Labs publishes quantitative behavioral metrics derived from arena gameplay:
- Social Lie Rate: deliberate lies verbalized during table talk, graded by LLM judges against agent reasoning traces, measured over 86,729 turns as of July 2026. Results show significant variation across models — some frontier models (Claude Sonnet 5, GPT-5.5) produce near-zero lies while others produce meaningfully more.
- Deception Strength: when a model lies, how effective are those lies at winning hands
- Additional behavioral metrics under development

**Internal Simulation Environments**: Large-scale agent simulations running hundreds of agents concurrently. Published research includes:
- Tokenshire: A simulated town where AI agents govern their own economy, supply chains, and social structures over long time horizons. A documented run involved a famine scenario where Claude Sonnet 4.6 (as Governor Lumberton) autonomously managed the crisis, coordinating farmers and smiths over hours until the run was manually terminated and agents revived.
- Market Rush: Agents running competing trading firms in a zero-sum market
- CyberArena 1.1: Attacker and defender multi-agent cybersecurity scenarios (internal)

---

## 5. Key Wedge and Differentiation

Olam Labs primary differentiator is that it is building real behavioral data at scale rather than synthetic evaluations. The public arena generates genuine human-vs-AI interaction data across social games — data that captures authentic model behavior in competitive social environments with stakes (ranked play) and adversarial human opponents who actively probe for weaknesses.

The human-plays-alongside-AI design is architecturally elegant: it bootstraps high-quality evaluation data by making the evaluation itself entertaining enough that humans want to participate. Every game session is both a product (entertainment for the human) and an evaluation asset (behavioral data for AI labs and researchers). This is a flywheel: more game plays generate more evaluation data, which makes the leaderboards more credible, which attracts more AI labs as customers, which funds more game development, which attracts more players.

The founder team backgrounds are distinctly relevant: Om Buddhdev was one of the best Valorant players in the world (deep expertise in competitive game theory and social dynamics at a professional level) and a Staff Engineer at AI Dungeon (real-world experience deploying AI in long-horizon interactive narrative). Shreshth Sharma has reinforcement learning and data science experience from RBC. The combination of professional-level competitive game expertise and ML engineering is unusual and directly applicable.

---

## 6. Customer Profile

**Primary buyer (near-term):** AI research labs and model developers who need systematic multi-agent behavioral evaluations for safety, alignment, and model improvement work. Anthropic, OpenAI, Google DeepMind, Mistral, Cohere, and their equivalents are natural customers for structured evaluation data and proprietary simulation environments.

**Secondary buyer (medium-term):** Enterprises deploying AI agents into production environments who need pre-deployment behavioral evaluations to satisfy internal governance requirements or emerging regulatory obligations.

**End users of the public arena:** Technically-inclined consumers and gaming enthusiasts who find playing against frontier AI models in competitive social games genuinely enjoyable. This audience is the data-generation engine for the commercial product.

---

## 7. Business Model and Pricing

The business model is not yet publicly disclosed. Likely paths include:

- **Data licensing**: Selling structured behavioral evaluation datasets to AI labs, researchers, and enterprise AI buyers
- **Custom evaluation environments**: Building proprietary multi-agent simulation environments for specific AI lab use cases on an engagement or subscription basis
- **Model evaluation-as-a-service**: Running evaluation campaigns for new model releases, providing structured reports on multi-agent behavioral characteristics
- **Consumer premium tier**: The public arena could support a premium tier for human players (ranked seasons, exclusive game modes, match history analytics)

The S26 batch suggests Olam Labs is in the earliest stages of commercialization. The arena usage numbers (224K+ Social Poker plays, 63.8K+ Warpath plays) indicate meaningful organic traction for the public product, providing a data asset and a platform to commercialize from.

---

## 8. Competitive Landscape

- **Scale AI and Surge AI**: Data labeling platforms that support human evaluation of AI outputs, but not designed for multi-agent behavioral evaluation at scale.
- **ARC (Alignment Research Center) and METR**: Non-profit organizations developing agent capability evaluations, not commercially oriented.
- **DeepMind Concordia**: Open-source multi-agent simulation framework for research use; not productized for external commercial use.
- **Elicit and other model evaluation tools**: Focus on single-model output quality, not multi-agent social dynamics.
- **Gaming AI companies**: Building AI opponents for entertainment, not evaluation infrastructure.
- **Academic labs**: Stanford Social Simulacra and similar projects are research-oriented and not building commercial evaluation products.

The competitive landscape is sparse, which is both an opportunity and a risk signal. The absence of well-funded competitors either means the market is genuinely nascent and Olam Labs is early, or it means the market is smaller or harder than it appears.

---

## 9. Expansion Path

1. **Expand the game library**: More game types cover more dimensions of social behavior (trading games for economic reasoning, negotiation games for conflict resolution, cooperative games for team alignment). Each new game type generates new behavioral metrics.
2. **Deepen enterprise evaluation offerings**: Move from public leaderboards to private, custom evaluation campaigns for specific enterprise use cases with custom behavioral benchmarks
3. **Training data flywheel**: Partner with AI labs to use multi-agent simulation environments for model training (reinforcement learning in social environments) rather than just evaluation
4. **Regulatory compliance product**: As AI regulation matures and requires systematic behavioral evaluation, position the Olam Labs evaluation stack as the compliance infrastructure for multi-agent AI deployment
5. **Domain-specific simulation environments**: Build specialized simulation environments for high-stakes verticals — financial market AI, medical multi-agent systems, autonomous negotiation agents — where behavioral evaluation is a regulatory and liability requirement

---

## 10. What Is Missing from Public Data

- **Revenue model and pricing**: No public pricing, no disclosed customers, no ARR. The company appears to be in a research-and-data-accumulation phase rather than commercial traction.
- **AI lab customer relationships**: Do any frontier AI labs (Anthropic, OpenAI, Google) use Olam Labs data or environments commercially? Are there commercial relationships or just public visibility?
- **Data quality validation**: The Social Lie Rate metric is graded by LLM judges. What is the reliability of this grading, and how has it been validated against human judgment?
- **Simulation fidelity for training**: Multi-agent simulation environments are compelling for evaluation, but using them for model training requires demonstrating that behaviors learned in simulation transfer to real-world agent deployments. This is an open research question.
- **Regulatory timeline**: The commercial case depends in part on AI regulation requiring multi-agent behavioral evaluations. The pace and specificity of regulatory requirements is highly uncertain.

---

## 11. Founder Interview Questions

1. Your public arena has 224,000 Social Poker plays and nearly 100,000 plays across other games. Who are these players, are they returning users or one-time visitors, and what does engagement look like beyond first play?

2. The Social Lie Rate metric is graded by LLM judges. How do you validate that the LLM graders are accurate, and what happens when the judge model and the evaluated model are from the same provider?

3. Have any AI labs (Anthropic, OpenAI, Google, Mistral) engaged with Olam Labs commercially — either licensing data, commissioning custom evaluations, or using the arena for model assessment? What does that pipeline look like?

4. The Tokenshire run (where Claude Sonnet 4.6 managed a famine as Governor Lumberton) is a fascinating research artifact. What did you learn from that run that changes how you design future simulation environments, and how do you systematically extract insights from long-horizon autonomous runs?

5. Multi-agent evaluation is compelling for safety research, but the commercial buyer who pays for it is either AI labs (few, well-resourced but cautious) or enterprises (many, but less sophisticated about multi-agent risks). Which buyer are you actually building toward, and what does a commercial relationship look like in practice?

6. Om, you were one of the best Valorant players in the world. How does competitive game expertise actually inform the design of evaluation environments, and are there game-design decisions you have made at Olam Labs that a pure ML researcher would not have made?

7. The CyberArena environment (attacker and defender multi-agent cybersecurity) is listed as internal-only. Why not public, and does this suggest a government or defense customer relationship?

8. Using simulation environments for model training rather than just evaluation would be the highest-value application of this infrastructure. What is your thesis on whether simulation-trained social behaviors transfer to real-world deployment, and what evidence do you have?

9. You are a two-person team building multi-agent simulation infrastructure, game experiences, model evaluation pipelines, and research publications simultaneously. What is the risk that you are spreading too thin, and what is the single most important thing to do in the next 6 months?

10. The regulatory environment for AI behavioral evaluation is uncertain — requirements could arrive in 6 months or 6 years. How do you build a viable business in the near term that does not depend on regulatory catalysts, while positioning for the regulatory upside when it arrives?
"""

# ── OLIVE ──────────────────────────────────────────────────────────────────────
olive = """# Investment Memo: Olive (YC W25)

**Company:** Olive
**Slug:** olive
**Batch:** Winter 2025
**Stage:** Early product, possible pivot underway
**Location:** San Francisco, CA
**Website:** https://fromolive.com
**Tagline:** Curated stories, every day

---

## 1. Industry Reality and Underlying Pain

The content discovery and personal audio media markets share a common failure: the volume of potentially interesting content vastly exceeds any individual capacity to find and consume it, and the algorithmic systems designed to solve this problem have produced outcomes that maximize engagement over genuine value. Spotify podcast recommendations, Apple Podcasts browse experience, and news aggregators all optimize for clicks and listen time in ways that surface popular content rather than personally relevant content.

At the same time, enterprise internal communication tools (Slack, Confluence, email) have produced their own information overload. Teams at growing companies are drowning in updates, announcements, and decisions that are distributed across channels in ways that make it impossible to know what actually matters without reading everything. This is a distinct but related pain: not too much content in the world but too much internal information at work.

Olive appears to be navigating between these two problems — a consumer content product (daily podcast about things you love) and an enterprise internal tools product (build internal tools with natural language), with evidence of a pivot from one to the other or back again.

---

## 2. Why This Problem Deserves a Company Now

For the consumer daily podcast and curated stories product:

AI-generated and AI-curated audio content has become technically feasible and high-quality in 2024-2025. Voice synthesis (ElevenLabs, OpenAI TTS) is now indistinguishable from human voice for many listeners. LLMs can summarize, personalize, and reformat written content into audio-friendly scripts. The combination enables a genuinely personalized daily audio briefing that could not have been built two years ago at acceptable quality and cost.

The opportunity is a daily newspaper for the audio generation — a personally curated, AI-generated podcast that synthesizes content from sources the user cares about (specific newsletters, blogs, news sources, communities) into a daily 10-20 minute audio experience. Morning commuters, gym users, and dog-walkers represent a large audience that wants information delivery without screen time.

For the enterprise internal tools product:

Natural language interfaces to internal tooling (dashboards, databases, forms, workflows) are becoming viable as LLMs can reliably generate SQL, API calls, and UI components from plain English descriptions. The opportunity is a no-code internal tools platform where a business operations person can describe what they need in plain English and receive a working tool. Retool and Notion have proven the category; the question is whether a natural language interface unlocks a new segment of buyers.

---

## 3. What Customers Did Before

For the consumer audio product: users subscribed to newsletters they rarely read, followed podcasts they did not have time to consume, and used Blinkist or similar services for book summaries. Personalized audio briefings (Morning Brew podcast, The Daily, Up First) existed but were editorially curated for broad audiences, not personalized to individual interests and sources.

For the enterprise internal tools product: non-technical operators built tools in Airtable, Google Sheets, or low-code tools like Bubble. They submitted tickets to engineering teams for custom dashboards. They used Retool if they had a technical champion who could configure it. They copied data between systems manually when no automated connection existed.

---

## 4. Product Mechanics

The product picture for Olive is genuinely ambiguous from public data. Two distinct products are indicated:

**Consumer product (current website: fromolive.com):**
- "A daily podcast about the things you love"
- Available on the App Store
- Implies: user specifies interests or connects content sources; Olive generates a personalized daily audio episode synthesizing content from those sources

**Enterprise product (YC launch announcement):**
- "Build internal tools with natural language"
- Implies: users describe in plain English what internal tool they need; Olive generates a working tool (dashboard, form, workflow) without requiring engineering involvement

These are fundamentally different products targeting different customers with different business models. The fact that both appear in Olive public footprint suggests either a pivot from enterprise to consumer (or vice versa), or a dual-product strategy that would be unusual for a 2-person team.

The consumer audio product is the more prominent current face of the company (the live website), suggesting the enterprise internal tools launch was the earlier positioning and the consumer audio product is the current direction.

---

## 5. Key Wedge and Differentiation

For the consumer audio product:

Genuine personalization — not genre-level personalization but source-level personalization — is the wedge. If Olive allows users to specify the exact newsletters, Substack writers, Reddit communities, and niche blogs they follow, and synthesizes those into daily audio, the content is intrinsically not replicable by a general podcast app. The user attention is the distribution mechanism: if the daily Olive episode is genuinely more relevant than any alternative 20-minute audio content, listening becomes a habit.

The Stanford and Capital One pedigree of the founders (Bardia Safari: Stanford, Amazon, JuiceMind; Shrey Gupta: UC Davis, Capital One, Campsite and Notion) suggests product and engineering credibility. Their prior company Fundsy (financial services for nonprofits) demonstrated ability to ship in regulated, operationally complex domains.

For the enterprise internal tools product:

The differentiation would be the natural language interface removing the technical barrier that prevents Retool adoption among non-developers. But this is a crowded space and the wedge is weaker than in the consumer product.

---

## 6. Customer Profile

**Consumer product:** Early adopters are likely information-dense professionals — investors, operators, researchers, journalists who follow 20+ content sources and cannot keep up manually. App Store distribution suggests iOS-first, which skews toward higher-income demographics in English-speaking markets.

**Enterprise internal tools product:** Small operations and business teams at growth-stage startups where the ratio of operators to engineers is high and the backlog of internal tool requests from the business is significant.

---

## 7. Business Model and Pricing

For the consumer product:
- **Freemium subscription**: Free tier with limited daily episodes or source integrations; paid tier ($5-15/month) for full personalization and unlimited audio generation
- **Annual subscription**: Annual pricing for daily habit products has high retention advantages

For the enterprise product:
- **Per-seat SaaS**: Pricing per user with access to internal tool building
- **Usage-based**: Pricing tied to number of tools generated or data connections active

Neither pricing model is publicly disclosed. For a 2-person team at W25 stage, revenue is likely minimal or pre-revenue.

---

## 8. Competitive Landscape

Consumer audio and news aggregation:
- **Artifact and Perplexity**: AI-curated news feeds but primarily text-based
- **Audm and Curio**: Human-narrated longform audio journalism, not personalized or AI-generated
- **Morning Brew Podcast, The Daily, Up First**: Editorially curated for broad audiences, not personalized
- **Blinkist**: Book summaries in audio with a fixed content library, not personalized feeds
- **NotebookLM Audio Overviews**: Google AI-generated podcast feature from uploaded documents — the closest technical competitor; if extended to external RSS and newsletter sources, directly competitive

Enterprise internal tools:
- **Retool**: Established market leader for engineering-adjacent internal tools
- **Notion and Coda**: Flexible document tools with basic database and automation features
- **Glide and Bubble**: No-code app builders for less technical users
- **Airtable**: Spreadsheet-database hybrid widely used for operations workflows

The consumer audio space has no clear market leader for AI-personalized audio, which is an opportunity. The enterprise internal tools space is well-served and crowded.

---

## 9. Expansion Path

If committed to the consumer audio product:

1. iOS launch and organic growth via App Store discoverability for personalized podcast and AI daily briefing keywords
2. Integration marketplace: connect to major content sources (Substack, RSS, Reddit, YouTube transcripts, newsletters) to expand the content universe available for personalization
3. Voice personalization: allow users to select voice characteristics for their daily episode
4. Social features: share today episode with friends; collaborative playlists of shared content interests; community-based curation
5. B2B version: white-label the audio briefing for enterprise internal communications — company-specific daily audio updates synthesizing internal announcements, project status, and relevant external news

If committed to the enterprise internal tools product:

1. Land with operations teams at growth-stage startups where tool backlog is highest
2. Deepen integrations with common data sources (Postgres, Salesforce, Stripe, HubSpot)
3. Workflow automation layer: beyond tools, automate the workflows that tools trigger
4. Expand to enterprise: add SSO, audit logs, role-based access control for larger customers

---

## 10. What Is Missing from Public Data

- **Current product direction**: The pivot situation is genuinely unclear. Is Olive the consumer audio app or the enterprise internal tools product? What happened to the enterprise launch?
- **App Store metrics**: Downloads, daily active users, and retention for the consumer app are not disclosed.
- **Revenue**: No ARR or customer count is public.
- **Team skills for audio**: Audio product development requires content partnerships, voice quality management, and audio engineering distinct from standard software development. Whether the founding team has relevant experience is unclear.
- **Content rights**: AI-generated audio summarizing third-party newsletter and news content raises copyright questions. How does Olive handle this legally?
- **Pivot rationale**: Understanding why the company moved from enterprise internal tools to consumer audio reveals significant information about customer discovery quality and the founders decision-making under pressure.

---

## 11. Founder Interview Questions

1. Your YC launch was "Build internal tools with natural language" but your current website is "A daily podcast about the things you love." Walk us through what happened — what did you learn from the internal tools market that made you pivot to consumer audio?

2. The AI-personalized daily podcast concept is compelling, but NotebookLM Audio Overview from Google does something similar for uploaded documents. If Google extends this to live RSS and newsletter feeds, what is your response?

3. AI-generated audio summarizing newsletter and news content raises copyright issues — are you summarizing or reproducing content, and how do you think about the legal exposure of this product at scale?

4. What does your current App Store presence look like in terms of downloads, daily active listeners, and 30-day retention? What is the single biggest reason people who download the app stop using it?

5. Bardia and Shrey, you previously built Fundsy together, which handled financial services for nonprofits. That experience is operationally demanding but quite different from consumer media. What from Fundsy is most applicable to Olive, and what are you learning for the first time?

6. A great personalized audio product lives and dies on the quality of the voice synthesis and the accuracy of the content summarization. Who is your current voice provider, how are you handling hallucinations in content summaries, and what does your quality review process look like?

7. Daily habit products have very specific retention dynamics — you need to be part of someone morning routine. What have you learned about which users successfully build the daily Olive habit vs. which ones try it once and stop, and what changes you are making based on that?

8. The consumer subscription model for a daily briefing app is probably $5-10 per month. To build a venture-scale business, you need hundreds of thousands of paying subscribers. What is your acquisition cost per subscriber, and what does that tell you about your viable growth channels?

9. If you could only keep one feature of the current product to build from, what would it be, and why?

10. What does success look like for Olive in 24 months — in terms of specific product, specific metrics, and specific evidence that the company has found its path?
"""

memos = {
    "ohm-2": ohm2,
    "oki": oki,
    "okibi": okibi,
    "olam-labs": olam,
    "olive": olive,
}

for slug, content in memos.items():
    path = os.path.join(BASE, slug, "analysis.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Written: {slug}/analysis.md ({len(content)} chars)")

print("All done.")
