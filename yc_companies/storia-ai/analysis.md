# Storia AI — Investment Memo

**Batch:** S24 | **Stage:** Seed | **Location:** San Francisco, CA | **Team:** 2
**Tagline:** Open source AI copilot that knows your company's code and its context
**Website:** storia.ai

---

## 1. Industry Reality and Underlying Pain

Software engineering is undergoing a structural shift. AI code generation tools (GitHub Copilot, Cursor, Claude Code) have dramatically accelerated the speed at which individual developers can produce new code. The side effect is a rapidly growing codebase with less human understanding of what has been built. As codebases scale — especially with AI-assisted generation — the ratio of code written to code understood becomes increasingly unfavorable.

The deeper problem is that codebases are not just files of syntax — they are the accumulated record of architectural decisions, tradeoffs, constraints, and context. A developer trying to add a feature needs to know not just where the relevant code is, but why it was written that way, what SLA constraints shaped the design, which libraries were chosen and why alternatives were rejected, and how the new feature integrates with dependencies they may not know exist. This contextual knowledge currently lives in the heads of senior engineers, in scattered documentation, in GitHub PR comments, in Slack threads, and in engineering design documents — none of which are easily searchable or synthesizable on demand.

The junior developer asking a senior for help interaction is the prototype of the problem. The senior spends hours answering contextual questions that are obvious to them and opaque to others. This is expensive, unscalable, and creates key-person dependency. Storia is attempting to encode that senior engineer's knowledge into a queryable AI system.

---

## 2. Why This Problem Deserves a Company Now

Three developments converge to make this the right moment. First, LLM capabilities have crossed the threshold where a model can plausibly synthesize across a large codebase and return accurate, contextually grounded answers — not just pattern-matched boilerplate. Second, the adoption of AI code generation tools means the volume of code requiring understanding is growing faster than the workforce capable of understanding it — the problem is self-accelerating. Third, developer tooling has entered a period of rapid category creation: companies are paying for AI-native tools that their developers will accept.

The specific research background of the founders (Julia Turc at Google Research, RAG for Gemini precursors; Mihail built earliest LLMs at Amazon Alexa) positions them to solve the technically hardest part: building retrieval and synthesis that actually works at the scale and complexity of real enterprise codebases.

---

## 3. What Customers Did Before

Before Storia/Sage, developers navigating unfamiliar codebases relied on:

- **Senior engineer mentorship and Q&A**: The most effective approach but expensive, unscalable, and dependent on the senior being available
- **Keyword search** in GitHub, GitLab, or IDEs: Fast but context-free — finds text matches, not meaning
- **README and internal documentation**: Almost universally out of date within months
- **GitHub PR and issue archaeology**: Useful for understanding why something was built a specific way, but requires knowing what to look for and hours of digging
- **Stack Overflow and external documentation**: Helpful for standard library questions, useless for company-specific architecture decisions
- **General LLM chatbots** (ChatGPT, Claude): Can answer conceptual questions but hallucinate on codebase-specific queries because they have no access to the actual code
- **GitHub Copilot / Cursor**: Optimized for code completion; not designed for cross-codebase architectural Q&A

The gap is a tool that can answer: given my specific codebase, with my specific constraints, what is the right approach and how does it fit into what already exists? No existing tool answers this reliably.

---

## 4. Product Mechanics

Storia's product is Sage, described as a Perplexity-like agent for helping developers understand, judge, and generate software. The mechanics:

1. **Codebase indexing**: Sage ingests an existing codebase and indexes it for semantic retrieval. Open-source repositories are indexed daily for freshness.
2. **Contextual retrieval**: When a developer asks a question, Sage retrieves relevant code, documentation, design documents, and external references (GitHub, Stack Overflow, technical design documents, project management software) to ground its answer.
3. **Answer generation with citations**: Sage generates answers directly supported by retrieved sources, preventing hallucinations — the Perplexity analogy with citations rather than uncited assertions.
4. **Architecture-aware reasoning**: Sage answers questions requiring synthesis across multiple files and system-level constraints (SLA requirements, latency targets, library compatibility).

The open-source positioning serves both as a distribution channel and as a trust signal. The private codebase capability for teams is the commercial tier.

The technical architecture requires solving retrieval at scale: enterprise codebases can be millions of lines across thousands of files in multiple languages. Vanilla RAG is insufficient for this — the founders explicitly acknowledge this and position their research background as the differentiator.

---

## 5. Key Wedge and Differentiation

**Research-grade retrieval**: Julia and Mihail's backgrounds in building RAG systems at Google and Amazon before RAG was even a named technique means they understand the failure modes of naive retrieval on code: embedding spaces that do not capture syntactic relationships, chunking strategies that break semantic units, latency vs. quality tradeoffs at scale.

**Open-source flywheel**: By indexing open-source repositories and making Sage accessible to individual developers, Storia builds a user base without enterprise sales. Developers who use Sage on public repos become advocates for bringing it to their companies' private codebases.

**Context breadth**: Sage's design integrates not just code but documentation, design documents, and project management software (Jira, Confluence, etc.). This breadth enables architectural Q&A rather than just code search.

**Open-source trust**: Enterprise developers are increasingly skeptical of black-box AI tools for sensitive codebases. Open-source positioning reduces this barrier by allowing security and compliance review of the model's behavior.

---

## 6. Customer Profile

**Individual developer (PLG entry):** Senior engineers navigating large open-source projects or legacy codebases; developers onboarding to new teams; open-source contributors trying to understand an unfamiliar project before submitting PRs.

**Team/enterprise buyer:** Engineering managers at companies with large codebases and high developer turnover costs; platform engineering teams maintaining internal libraries; companies undergoing codebase consolidation, migration, or modernization.

The S24 batch timing means this company is roughly 2 years in. The team size of 2 suggests limited enterprise sales resources; the go-to-market is almost certainly developer-led and community-driven.

---

## 7. Business Model and Pricing

No pricing is disclosed publicly. The likely model is:

- **Free tier**: Individual developers, public repositories, limited queries per month
- **Team/pro tier**: Private repository access, higher query limits, team collaboration features — likely $20-50/user/month based on comparable developer tools
- **Enterprise tier**: SSO, audit logs, on-premise deployment options, SLA guarantees, custom integrations — likely $50-200/seat/month

The critical unit economic question is the cost of indexing and querying large codebases. LLM inference costs at scale are non-trivial, and the margin structure depends on how efficiently Storia can serve queries.

---

## 8. Competitive Landscape

**Direct competitors:**
- **GitHub Copilot** (Microsoft/OpenAI): Dominant in code completion; now adding workspace features that attempt cross-repository context. Microsoft has distribution advantages that are nearly insurmountable in the long run.
- **Cursor**: Fast-growing AI IDE with multi-file context awareness. Strong in code generation; less focused on the Q&A and architectural understanding use case.
- **Sourcegraph Cody**: Explicitly positioned as AI code intelligence with codebase-wide context. The most direct competitor — Sourcegraph has enterprise distribution and existing code search infrastructure.

**Adjacent threats:** Anthropic Claude + Projects and OpenAI Custom GPTs can be configured with codebase access, but lack specialized indexing and retrieval architecture for production reliability.

The market leader risk is Sourcegraph Cody + GitHub Copilot capturing the enterprise space through distribution while Storia needs to compete on quality.

---

## 9. Expansion Path

**Phase 1 (current):** Individual developer adoption via open-source repository indexing. Sage as a free tool that demonstrates accuracy and builds community trust.

**Phase 2:** Team product with private codebase support. Enterprise sales motion beginning with companies where developers are already using the free tier.

**Phase 3:** Integration depth — connecting to the full context layer (Jira, Confluence, Slack, design documents, incident post-mortems).

**Phase 4:** Agentic capabilities — from Q&A to action. Sage generates the implementation, creates the PR, and routes it for review with appropriate context.

**Phase 5:** Enterprise platform — a codebase intelligence layer serving security teams (audit purposes), product managers (technical feasibility), and executives (technical debt quantification).

---

## 10. What Is Missing from Public Data

- **Mihail Berdichevsky's current status**: The description mentions two founders but the YC profile lists only Julia Turc. Whether Mihail is still with the company is unclear and material.
- **User metrics**: Number of developers using Sage, query volume, retention.
- **Accuracy benchmarks**: How does Sage perform on retrieving correct architectural answers vs. hallucinating on codebase-specific questions?
- **Enterprise customer count**: Are any enterprise companies paying for private codebase access? At what ACV?
- **Fundraising status**: No disclosed funding round beyond YC.
- **Competitive response tracking**: How are they tracking competitor feature additions that close the differentiation gap?

---

## 11. Founder Interview Questions

1. The YC profile lists only Julia Turc as a founder, but the company description mentions Mihail Berdichevsky as a co-founder. What is Mihail's current role and equity position, and is the team still two people?

2. Sage's core promise is answers grounded in real codebase context without hallucinations. What is your current accuracy rate on codebase-specific architectural questions — meaning questions where the answer depends on the specific project's code, not general programming knowledge — and how do you measure and track this?

3. Sourcegraph Cody is the most direct enterprise competitor and has existing distribution into large engineering organizations. Where have you won deals against Cody, and what did the customer say was the deciding factor?

4. GitHub Copilot's Workspace feature is Microsoft's attempt to bring cross-repository context into Copilot. At what point does their retrieval quality become good enough that your technical differentiation erodes — and what do you build next when that happens?

5. Your open-source approach to indexing public repositories is a distribution strategy. How many individual developers are actively using Sage today, and what percentage of those have introduced it to their companies for private codebase use?

6. You built RAG systems at Google before RAG was called RAG. What is the specific technical architecture decision in Sage that generic RAG approaches get wrong for codebases, and why have the larger players not replicated it?

7. Enterprise codebases contain trade secrets, security vulnerabilities, and proprietary algorithms. How do you handle the data security and compliance requirements for private codebase indexing?

8. Developer tooling companies often see strong adoption metrics but struggle to convert to enterprise revenue because individual developers do not have purchasing authority. Walk me through your sales motion — how does a bottom-up user base become a top-down enterprise contract?

9. Your current team size is 2. The gap between a research-quality prototype and a production enterprise product (reliability, scalability, security, support) is enormous. How are you thinking about when and how to hire, and what is the single hardest engineering problem you cannot currently staff?

10. In a world where every IDE has AI-powered codebase Q&A built in — which seems likely within 2-3 years — what is Storia's enduring competitive position? What do you own that GitHub and JetBrains cannot simply add as a feature?
