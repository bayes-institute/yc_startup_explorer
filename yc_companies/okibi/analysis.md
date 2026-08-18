# Investment Memo: Okibi (YC S25)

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
