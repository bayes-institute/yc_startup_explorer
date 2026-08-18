# Investment Memo: Superagent

**Batch:** YC W24
**Stage:** Early
**Location:** San Francisco, CA
**Team Size:** 2
**Website:** https://superagent.sh

---

## 1. Industry Reality and Underlying Pain

The rise of AI-native development has created a new attack surface that existing security tools were not designed to address. In traditional software development, code is written by humans, reviewed by humans, and deployed after human-gated checks. Security tools built for this model -- SAST scanners, dependency checkers, penetration testing services -- assume a human-paced, human-authored codebase.

AI-native development breaks this model in three distinct ways. First, code is now written by agents (Claude Code, Cursor, GitHub Copilot) at a rate that outstrips human review capacity. A single developer running an AI coding agent can generate thousands of lines of code per day -- code they may not have read line-by-line before merging. Second, agents themselves are new attack vectors: a coding agent that can read files, make network requests, and execute commands has a privileged position on the developer machine that a malicious prompt injection or compromised dependency could exploit. Third, AI-generated code introduces supply chain risk that is different from traditional supply chain risk -- an agent pulling in a dependency or calling an external API may be acting on a pattern it learned rather than a deliberate human choice.

The result is a security gap: the people building the fastest-moving software in the world have the weakest security controls relative to the risk surface they operate on.

---

## 2. Why This Problem Deserves a Company Now

The timing argument is clean: security tooling has consistently lagged development tooling by one technology generation, and AI-native development represents such a generational shift. When the web arrived, web app security (OWASP, Burp Suite) emerged years after the first web apps. When cloud arrived, cloud security (CSPM, CWPP) emerged years after the first cloud deployments. AI-native development began its rapid adoption in 2023-2024, which means the security tooling layer is still largely absent.

The founders at Superagent built one of the first open-source AI agent frameworks and have published CVEs against popular open-source projects. They are not approaching this from a generic security vendor perspective -- they understand how agents are built and where they are vulnerable from direct experience. This founder-market fit is the most compelling aspect of the investment case.

The developer-first, free-for-open-source go-to-market is a proven playbook (Snyk, Semgrep, Socket) and the right one for a security tool targeting developers. Developers adopt tools organically before procurement gets involved, and open-source credibility is table stakes in the developer security market.

---

## 3. What Customers Did Before

Before Superagent, AI-native development teams addressed security through:
- Applying traditional SAST tools (Semgrep, CodeQL, Snyk) to AI-generated code -- these tools catch some issues but were not trained on AI-generated code patterns and miss agent-specific attack vectors.
- Manual code review of AI agent outputs -- increasingly impractical as agent throughput scales.
- Security team red-teaming on a quarterly or annual cadence -- too slow for continuously deployed AI applications.
- No runtime monitoring of coding agents on developer machines -- the agent's actions on the endpoint were entirely unmonitored.
- Relying on LLM provider safety filters to prevent misuse -- filters that can be bypassed with adversarial prompting.

As one documented customer (Capchase) put it: "I wish I could just let our agents run free and solve all our problems. But at what cost? Superagent helps us sleep better at night." This is the precise emotional job-to-be-done: enabling speed without sacrificing oversight.

---

## 4. Product Mechanics

Superagent operates across three distinct security planes, all integrated into the developer's existing workflow (GitHub and the coding agent):

**Trust the Change (pre-merge security):**
- PR Scans: Automated vulnerability checks on every pull request, surfacing findings inline as review comments with fixes proposed as pull requests.
- Contributor Trust: Risk scores per contributor and supply-chain flags before code merges. Evaluates who is behind the code, not just what the code does.
- Agreements: CLA templates, signing workflows, and version control -- compliance infrastructure for open-source maintainers.

**Control It Where It Runs (agent runtime security):**
- Guardrails: Detects and blocks risky coding-agent actions at runtime (unexpected file reads, network calls, credential access).
- Runtime: Monitors coding agents across developer machines and cloud runners. Endpoint-local evaluation for privacy; central policy management for enforcement.

**Break It Before It Ships (red teaming):**
- Red Team: Self-serve adversarial testing against the application, codebase, agents, and models. Black-box testing against the public surface; gray-box testing with repo context. Every finding ships with repro steps and the payload that worked.

The product is accessed via a GitHub integration and an MCP server that runs inside the developer's coding agent. The MCP server allows developers to trigger red-team tests and query security findings directly from within their AI coding workflow.

The changelog shows rapid shipping velocity: supply chain scanning, MCP server, webhooks and REST API, findings kanban, and contributor credit scoring -- all shipped within a two-month window in mid-2026.

---

## 5. Key Wedge and Differentiation

The PR scan is the wedge -- frictionless to install (GitHub integration), immediate value (catches vulnerabilities before merge), and fits into the existing code review workflow. Every caught vulnerability is a demonstration of value that makes the next upsell conversation easier.

The deeper differentiation is the MCP server integration into the coding agent itself. Security tools have historically been external to the development workflow -- you run a scan, you get a report, you context-switch to fix it. Superagent is embedding security into the same interface where the developer is already working. A developer can ask their coding agent to red-team the code they just wrote without leaving the editor. This is the security-in-the-developer-workflow design principle that made Snyk successful, applied one layer deeper to the agent interface.

The founders have published CVEs for popular open-source projects, which is credible evidence that they understand vulnerability research at a level above most security startups. Their prior work building an open-source AI agent framework means they understand agent architecture from the inside -- they know where the vulnerabilities are because they built the vulnerable layer.

Backers include the founders of Okta, Replit, and HubSpot -- security, developer tools, and SaaS credibility from the board table.

---

## 6. Customer Profile

**Primary:** AI-native development teams at startups and scale-ups building products with AI agents. These teams move fast, use coding agents heavily, and have real security concerns but lack the budget or appetite for a traditional security team. Current documented customers include Ubicloud, Evry Health, dotenvx, Firecrawl, Capchase, Nango, Mastra, and Paperclip.

**Secondary:** Open-source maintainers and developer tool companies who accept outside contributions and need supply-chain security and CLA management. The free-for-open-source tier serves this segment at no cost and builds brand credibility.

**Enterprise target:** Platform engineering and DevSecOps teams at larger companies deploying coding agents at scale across development organizations. These teams need centralized policy management, audit trails, and compliance reporting.

---

## 7. Business Model and Pricing

Free for open source on any public repository. Private repositories are paid -- pricing requires a direct conversation with the team. The free-for-open-source tier is the developer acquisition motion; private repo billing is the monetization mechanism.

This is a proven model in developer security (Snyk used it, Socket uses it). The economics work if the conversion rate from free open-source users to paid private repo customers is reasonable (typically 2-10% in this motion), and if the ACV on paid accounts is high enough to offset the cost of serving the free tier.

Likely pricing levers: per-seat for the guardrails/runtime product, per-repo or per-scan for PR scanning, and flat-rate or usage-based for red teaming engagements.

---

## 8. Competitive Landscape

- **Snyk**: The leading developer-first security platform. Strong in dependency scanning and code quality. Not specifically built for AI-generated code or agent runtime security.
- **Semgrep**: Open-source SAST with a SaaS layer. Strong community, developer-friendly. Does not address agent runtime or red teaming.
- **Socket**: Supply chain security for npm, PyPI. Specifically focused on dependency attack vectors. Complementary to Superagent rather than directly competitive.
- **Legit Security, Endor Labs**: Application security posture management. Enterprise-focused, workflow-heavy. Less developer-native.
- **Protect AI, Lakera, Invariant Labs**: AI-specific security vendors focused on prompt injection, model security, and LLM guardrails. Closest to Superagent in the AI security space but typically focused on deployed applications rather than the development workflow itself.
- **GitHub Advanced Security (Microsoft)**: Broad code scanning integrated into GitHub. A distribution threat given GitHub's install base, though GHAS does not address agent runtime or red teaming.

The critical competitive moat for Superagent is the combination of pre-merge, runtime, and red-team coverage in a single product. Most competitors own one layer. Superagent is attempting to own all three, which creates higher switching costs and a more complete security narrative.

---

## 9. Expansion Path

1. **Agent marketplace security**: As more developers use agent frameworks and MCP servers built by third parties, Superagent can provide a security review and certification layer for the agent plugin ecosystem.
2. **Enterprise policy management**: Large organizations need centralized control over what coding agents can and cannot do across thousands of developer machines. Superagent's runtime layer becomes an enterprise endpoint product.
3. **Compliance reporting**: SOC 2, ISO 27001, and emerging AI governance frameworks will require documentation that AI-generated code was reviewed for security. Superagent's PR scan logs and findings history become a compliance artifact.
4. **Model and prompt security**: Expanding the red-team product to include LLM-specific adversarial testing (prompt injection, jailbreaks, data extraction) addresses the model layer rather than just the application and code layers.
5. **Acquisition target**: The combination of GitHub integration, developer brand, and agent runtime monitoring makes Superagent an attractive acquisition for GitHub/Microsoft, security incumbents (CrowdStrike, Palo Alto), or AI platforms (Anthropic, OpenAI) seeking to secure their own agent ecosystems.

---

## 10. What Is Missing from Public Data

- Revenue and customer count on the paid tier are not disclosed. The named customer list (8 companies) is encouraging but small.
- The conversion rate from open-source (free) users to paid private repo customers is the key metric that determines whether the freemium model is working.
- The runtime guardrails product requires an endpoint agent on developer machines -- adoption and enterprise IT policy acceptance of this agent is a key unknown.
- The red-team product scope is not fully defined in public materials. It is unclear whether this is AI-automated adversarial testing or human-guided testing with AI tooling.
- The founders pivoted from an AI agent framework (their original Superagent product) to a security product. The transition rationale would inform conviction in the current direction.
- Team size is 2. The product scope across three distinct security planes is ambitious for two people. Understanding the actual build vs. roadmap vs. wrapper-around-external-tools breakdown is important.

---

## 11. Founder Interview Questions

1. You pivoted from building an open-source AI agent framework to building security for AI-native developers. What did you learn from the framework that told you the security layer was the right place to build, and what from the framework work carries over directly into the current product?

2. The PR scan is free for open source. How many open-source repos are actively using it, what is the weekly active install count, and what is the conversion rate to paid private repo customers?

3. The runtime guardrails product requires an endpoint agent on developer machines. How do you handle enterprise IT policies that restrict endpoint software, and what is the actual deployment friction you encounter in the sales process?

4. You shipped supply chain scanning, an MCP server, webhooks, and a findings kanban all within two months. What is the actual build vs. integration breakdown -- what is genuinely proprietary vs. wrapping existing tools like Semgrep, OSV, or similar?

5. The red-team product claims to find vulnerabilities the way a real attacker would, including chaining them into kill chains. What is the underlying mechanism -- is this AI-guided fuzzing, LLM-based adversarial generation, or human red-teaming with AI assistance? How do you benchmark accuracy?

6. Your backers include founders of Okta, Replit, and HubSpot. How active are they in customer introductions and enterprise sales, and what specific doors have they opened for you?

7. GitHub/Microsoft (via GitHub Advanced Security) has the distribution advantage. What happens to your PR scan business if GitHub decides to build native AI-generated code review directly into the GitHub Actions workflow?

8. The contributor trust product (risk scores per contributor) involves evaluating individuals' identities and histories. What is the false positive rate, and have you encountered legal or ethical concerns about flagging contributors as risky based on automated scoring?

9. You are two people covering three distinct security planes plus the MCP server and GitHub integration. What does the next three hires look like, and what is the sequencing?

10. What does a Series A milestone look like in your mind -- what ARR, what customer profile, and what product completeness would you want to demonstrate before raising?
