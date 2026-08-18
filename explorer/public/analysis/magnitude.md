# Investment Memo: Magnitude

**Batch:** S25 | **Status:** Active | **Team:** 2 | **Location:** San Francisco
**Website:** https://magnitude.dev | **Tagline:** Code with local models, zero setup

---

## 1. Industry Reality and Underlying Pain

AI coding assistants and agents have become standard tools in the software development workflow. GitHub Copilot, Cursor, Claude Code, and Windsurf all share a fundamental architectural assumption: the model lives in the cloud. Every keystroke context, every codebase query, every agent action requires an API call to an external server. For the majority of individual developers, this is acceptable. For a significant and growing segment — developers working in regulated industries, on proprietary codebases, in low-connectivity environments, or simply with strong privacy convictions — sending code to an external server is not acceptable.

The privacy and security concern is not theoretical. Healthcare software engineers, defense contractors, financial services developers, and anyone working on unpublished proprietary algorithms face compliance regimes (HIPAA, ITAR, SOC 2, internal data governance policies) that either explicitly restrict or meaningfully complicate the use of cloud AI. Beyond compliance, many developers simply do not want their code — which represents their professional livelihood and competitive advantage — leaving their machine.

The secondary pain is setup complexity. Running a local LLM for coding purposes requires: finding and evaluating models, choosing a quantization level appropriate for available VRAM, installing and configuring a runtime (Ollama, llama.cpp, LM Studio), connecting the runtime to an IDE plugin or agent framework, and maintaining the stack through model and runtime updates. This is a multi-hour setup process for technically sophisticated users, and a prohibitive barrier for anyone less technical.

---

## 2. Why This Problem Deserves a Company Now

Three enabling conditions converged in 2024-2025:

First, local model quality for coding tasks reached practical utility. Models in the 7B-70B parameter range (Qwen2.5-Coder, DeepSeek Coder V2, Llama 3.1 and 3.3) demonstrated coding benchmark performance that makes them genuinely useful for real development work. For most development tasks (code completion, refactoring, test generation, documentation), a well-quantized 30B model running locally is competitive with GPT-3.5 and approaching GPT-4 quality on common task types.

Second, consumer hardware became capable. Apple Silicon (M2/M3/M4 with unified memory) made it economically reasonable to run 30B+ parameter models at interactive speeds on a laptop. The M3 Pro 36GB unified memory running a 4-bit quantized 30B model is a usable coding assistant. AMD and NVIDIA GPU prices normalized, making capable workstation hardware more accessible.

Third, the model ecosystem fragmented. In 2022, there was essentially one viable cloud provider for AI (OpenAI). By 2025, dozens of open-weight models with strong coding performance were available, and new state-of-the-art open models were releasing monthly. This created a discovery and curation problem: which model should a developer use for their hardware and use case? Magnitude automated hardware profiling and model recommendation system directly addresses this problem.

---

## 3. What Customers Did Before

Developers who wanted local LLM-based coding assistance had four options: (1) use Ollama + an IDE plugin (Continue.dev, Aider) — functional but requiring multiple setup steps and ongoing maintenance; (2) use LM Studio — a polished local model UI that is not agent-capable and requires the user to choose their own model; (3) use cloud tools and accept the privacy trade-off; (4) do nothing and write code without AI assistance.

The agentic layer was the most severe gap. Tools like Aider (command-line coding agent) and Continue.dev (IDE plugin) existed and worked reasonably well with local models, but required meaningful technical configuration and did not handle model selection, download, and runtime management automatically. A developer wanting to run a local coding agent had to be comfortable with the command line, understand model quantization formats, and debug LLM runtime issues — a skillset that excluded many professional developers who could otherwise benefit from local AI.

---

## 4. Product Mechanics

Magnitude is a CLI-based coding agent (npm install -g @magnitudedev/cli) that automates the full local model lifecycle:

**Hardware profiling and model selection:** On first launch, Magnitude detects and profiles the user hardware (VRAM, RAM, CPU/GPU architecture) and recommends appropriate local models. This removes the most common point of failure for new local LLM users — choosing a model that exceeds hardware capability.

**Automated model download and preparation:** Magnitude downloads the selected model, handles quantization format selection, and loads the model into the appropriate runtime. No user configuration required.

**Agent execution:** Once the model is running, Magnitude operates as a coding agent in the current directory — inspecting files, running commands, analyzing data, and completing development tasks. The agent is persistent and interactive, operating in a session model rather than one-shot query mode.

**Skills system:** Magnitude extends its capabilities through installable skills (npx skills add). Skills are published packages that teach Magnitude to interact with specific tools or file types: browser automation (via logged-in Chrome), Excel spreadsheet manipulation, PowerPoint generation, Word document creation, and PDF reading/generation. Skills are loaded from standardized directories (~/.claude/skills, ~/.agents/skills, ~/.magnitude/skills), suggesting the system is designed to be compatible with a broader ecosystem of agent skills.

**Web search:** Optional integration with Exa API for web search capability, extending the agent knowledge beyond the local context.

**Open source:** The project is open source (GitHub: magnitudedev), which drives adoption through developer trust and community contribution.

The product is currently Mac/Linux-native; Windows requires WSL. Terminal rendering is optimized for modern emulators (Ghostty, Kitty).

---

## 5. Key Wedge and Differentiation

Magnitude primary wedge is zero-configuration local AI coding. The npm install to functional agent in a few minutes — without requiring the user to understand LLM runtimes, quantization, or model selection — is the entire product thesis. If it works reliably, it captures the large population of developers who want local AI but have been blocked by setup friction.

The skills system creates a secondary differentiation: a composable, community-extensible capability layer that allows Magnitude to develop depth in specific workflows (browser automation, document processing) without the core team having to build everything. If the skills ecosystem grows, Magnitude becomes harder to replicate — not because the core agent is uniquely sophisticated, but because the accumulated library of community-built skills creates a platform.

The open source positioning is also differentiated. In a space where cloud AI tools are inherently closed (data must leave the machine to be processed), open source provides an auditable trust signal that is particularly compelling for security-conscious buyers. An enterprise security team can read the Magnitude codebase and verify it does not exfiltrate data.

---

## 6. Customer Profile

**Primary current users:** Individual software developers on Mac (Apple Silicon) who are privacy-conscious or working on proprietary codebases, and who are comfortable with the command line and npm-based tooling. This is a technically sophisticated subset of the developer population — likely engineers at seed-to-Series B startups, open source contributors, and independent developers.

**Adjacent users:** Developers at companies with data governance policies restricting cloud AI use — particularly in financial services, healthcare, legal tech, and defense-adjacent software. These buyers may need to deploy Magnitude across a team, suggesting a potential enterprise path.

**Future enterprise users:** Security and compliance teams at mid-to-large enterprises that have prohibited cloud AI coding tools for their engineering orgs. Magnitude (or an enterprise variant) could be the sanctioned AI coding tool for these environments.

---

## 7. Business Model and Pricing

The business model is not publicly disclosed. The product appears to be currently free (the install command is published without payment), which is consistent with an open source developer tool in the adoption-building phase.

Potential monetization paths include:

**Developer subscription:** A freemium model where basic functionality is free, and a paid tier ($20-50/month) unlocks additional features (more model options, faster updates, priority support, skills access).

**Enterprise licensing:** A team or enterprise deployment model with centralized model management, usage analytics, policy controls, and support — priced per seat at $50-100/month, targeting companies that have banned cloud AI tools but need to offer developers an alternative.

**Skills marketplace:** If the skills ecosystem grows, a marketplace where skill publishers earn revenue from paid skills, with Magnitude taking a platform cut.

**Model partnerships:** Revenue-sharing arrangements with model providers whose models are recommended by Magnitude hardware profiling system.

Given the S25 batch and 2-person team, Magnitude is almost certainly pre-revenue or at very early revenue stages.

---

## 8. Competitive Landscape

**CLI coding agents with cloud models:** Claude Code (Anthropic), Codex CLI (OpenAI), Amp (Anthropic) — comparable CLI agents but require cloud API keys and send code externally. They are the direct functional competitors but serve a different privacy/compliance use case.

**Local model runners:** Ollama (model runtime, not an agent), LM Studio (local model UI, not an agent), Jan.ai (local AI chat, limited agent capability). These tools are complements or partial substitutes depending on user sophistication. None offer Magnitude end-to-end automation of the setup and agent workflow.

**IDE-based local AI:** Continue.dev (VS Code plugin with local model support), Codeium (partial local options), Cursor (cloud-only). Continue.dev is the closest competitor in the local-model-for-coding space, but is IDE-integrated rather than terminal-native, and requires more manual configuration.

**Open source agent frameworks:** Aider (coding agent with local model support), SWE-agent (research system). Aider is the most direct functional competitor — a terminal-based coding agent with local model support — but requires manual model setup and runtime management.

**Enterprise secure AI coding:** GitHub Copilot for Business (Microsoft-hosted with data retention controls), AWS CodeWhisperer (AWS-hosted). These address enterprise compliance through data residency rather than local execution, and are not genuine substitutes for air-gapped or highly privacy-sensitive environments.

Magnitude competitive position is most defensible in the fully local, zero-cloud requirement segment. As open source local models continue to improve, this segment will grow.

---

## 9. Expansion Path

**Enterprise air-gap deployment:** The highest-value expansion path is a version of Magnitude designed for deployment in enterprise environments without internet connectivity — government contractors, defense, classified program offices. These buyers have enormous pain and extremely limited options, and would pay enterprise contract prices for a reliable local AI coding tool.

**Team/organization features:** Multi-developer deployments require shared model caching, centralized policy management, usage analytics, and audit logs. An enterprise product layer on top of the open source core is a natural expansion.

**Model optimization partnerships:** Partnering with hardware vendors (Apple, NVIDIA, AMD) or model vendors to optimize model performance on specific hardware — potentially with co-marketing agreements that drive distribution.

**Skills ecosystem growth:** If the skills library grows to hundreds of community-contributed packages (similar to npm or pip ecosystems), Magnitude becomes the package manager for agent capabilities — a platform position with durable network effects.

**Verticalized bundles:** Pre-configured Magnitude setups for specific developer verticals (web development, data science, embedded systems) with curated skill sets and model recommendations, sold as team bundles.

---

## 10. What Is Missing from Public Data

- GitHub star count and download statistics for the @magnitudedev/cli package are not provided in the source data, but would indicate community traction.
- Specific models recommended by Magnitude hardware profiler and the quality benchmarks supporting those recommendations are not published.
- Revenue model and any current paying customers are not disclosed.
- Engineering depth behind the skills system — specifically how skills are sandboxed and whether there is a security review process for community-published skills — is not detailed.
- Magnitude requires WSL on Windows, limiting accessibility to a meaningful portion of the developer population. Roadmap for native Windows support is not public.
- The relationship between Magnitude and the Claude Code ecosystem (skills are loaded from ~/.claude/skills) is notable — it is unclear whether this is intentional compatibility, derivative naming, or a deeper relationship with Anthropic.
- Founder backgrounds (Tom Greenwald from SimpliSafe PM, Anders Lie from AWS no-code automation) suggest strong product and backend infrastructure experience but limited AI/ML research background. The ML competency depth of a 2-person team building local model infrastructure is a key unknown.

---

## 11. Founder Interview Questions

1. Your first-launch hardware profiling and model recommendation system is the most novel UX claim — how does it work technically, what is the current recommendation accuracy (does it successfully identify a model that runs well and is useful for the user hardware in the first attempt?), and how often does it fail or disappoint a new user?

2. The skills system stores skills in ~/.claude/skills — is this intentional compatibility with Anthropic Claude Code ecosystem, and do you have any relationship with Anthropic or other agent platform providers?

3. Your open source model runs in the user terminal and never sends code to an external server — but the Exa web search integration is an opt-in cloud call. Have you found that users in privacy-sensitive environments are hesitant about even optional cloud features, and how do you communicate the privacy guarantees?

4. What is the current install count or active user base, and what does the retention curve look like — specifically, of the developers who install Magnitude, what percentage are using it regularly (weekly) after 30 days?

5. Local models on consumer hardware are meaningfully slower than cloud models for long-context tasks. What is the typical response latency for a Magnitude coding task on a mid-tier M2 MacBook Pro, and how do users respond to that latency compared to cloud alternatives?

6. Anders Lie worked on no-code automation platforms at AWS. How does that background inform the product design of Magnitude, and are you targeting a broader automation-not-just-coding use case in the roadmap?

7. The WSL requirement on Windows is a significant friction point for a large developer population. What would it take to support native Windows, and is that on the roadmap?

8. You are building an open source tool in a space where Anthropic, OpenAI, and others are also building CLI coding agents. What happens to Magnitude position if Anthropic makes Claude Code work with local models, or if Ollama ships a built-in agent layer?

9. Your enterprise opportunity (air-gap deployments for defense, financial services, healthcare) is potentially very large but has a very different sales motion from developer-led open source adoption. Do you intend to pursue that enterprise path, and what would need to be true to make it a priority?

10. What is the skills ecosystem strategy — specifically, how are you thinking about quality control, security review, and curation of community-published skills, and do you have a plan to prevent malicious skills from compromising user environments?
