# Perseus -- VC Investment Memo

**Batch:** F25 | **Stage:** Pre-seed / YC | **Location:** Bengaluru, India | **Team:** 4
**Sector:** Developer Tools / AI Infrastructure -- Codebase Retrieval Engine for Coding Agents
**Website:** perseus.computer | **YC Partner:** Aaron Epstein

---

## 1. Industry Reality and Underlying Pain

Coding agents -- AI systems that write, edit, and debug code autonomously or semi-autonomously -- have become central to software development workflows. Tools like Cursor, GitHub Copilot, and various agentic coding frameworks are used by millions of developers. The quality and reliability of these agents depends fundamentally on whether they understand the codebase they are working in: what functions already exist, how components are wired together, where similar patterns have been implemented, and what the existing conventions and contracts are.

The failure mode is consistent and well-known: coding agents that lack good codebase context make changes that break existing functionality, duplicate existing code, misuse internal APIs, or produce solutions that are technically correct in isolation but wrong in the context of the codebase. This is the "hallucination problem" as it manifests in software -- not fabricated facts, but context-ignorant edits.

The underlying cause is retrieval. Current coding agents retrieve context through a combination of open-file contents, recent conversation history, and naive text search (grep, filename matching). These approaches are fast and cheap but context-shallow. A complex codebase with hundreds of thousands of lines across thousands of files cannot be meaningfully understood by searching for string matches or relying on the developer to manually pull in relevant files. The agent needs to find the right code before it writes anything.

---

## 2. Why This Problem Deserves a Company Now

The coding agent market is at an inflection point. Agents are moving from autocomplete (suggesting the next line) to agentic edit (making multi-file changes to implement a feature or fix a bug). Agentic edit requires dramatically better codebase understanding than autocomplete. The agent needs to know not just what comes next in a file but what the entire system does, where related logic lives, what tests cover which functionality, and what interfaces must be preserved.

Simultaneously, the frontier model capability curve has made multi-step reasoning about code more powerful than ever. The bottleneck is no longer the model's ability to reason about code once it has the relevant context -- it is the ability to find and retrieve the relevant context in the first place. Perseus is attacking the retrieval bottleneck at exactly the moment when the reasoning capability exists to exploit better retrieval.

The specific technical insight -- iterative, branching search in high-dimensional latent spaces rather than single-pass retrieval -- addresses the failure mode of existing RAG systems for code, which retrieve the most semantically similar chunks but miss the hierarchical dependencies (a function calls another function, a module imports a type, a test exercises a specific code path) that make code context fundamentally different from document retrieval.

---

## 3. What Customers Did Before

Before Perseus, coding agents relied on context through:

- **Open-file contents and recent edits:** the agent sees only what the developer has open, which is a tiny fraction of a real codebase
- **Embedding-based semantic search (standard RAG):** chunks code files, embeds them, retrieves the most similar chunks; misses structural relationships and frequently retrieves the wrong level of abstraction
- **Grep and lexical search:** finds exact string matches; misses semantic relationships and cannot reason about code structure
- **Manual context provision:** developers copy-paste relevant files into the prompt; time-consuming, error-prone, and does not scale to large codebases
- **Tree-sitter / AST parsing:** extracts structural information (functions, classes, imports) but does not reason about what is semantically relevant to a specific query

The result is that coding agents routinely miss existing implementations, break interfaces, and produce changes that fail code review because the agent did not know what it did not know.

---

## 4. Product Mechanics

Perseus is described as an "Applied Lab focused on Search in Latent Spaces" building a "retrieval engine that grounds coding agents in real code."

The core system:

**Multi-hop semantic search:** rather than a single embedding retrieval, Perseus executes a branching, iterative search that follows relationships between code elements -- a query about "auth enforcement on a route" leads to the session helper, which leads to the backend bearer token validation, which leads to the console proxy. Each hop in the search is grounded in actual code structure, not just semantic similarity.

**Indexed codebase model:** Perseus builds a per-repository index that encodes files, symbols, and dependencies in a structure that supports rapid traversal. The index warms in approximately one second -- fast enough for interactive use in a coding session.

**Two query modes:**
- `perseus query`: single-purpose semantic search that finds the relevant code for a specific question, returning exact file paths and line ranges with the matched code
- `perseus research`: multi-question research that combines linked queries, so the agent sees the files, tests, and contracts together rather than separately

**Citation architecture:** every result is returned with exact file paths and line ranges -- not summaries or paraphrases, but precise pointers to the actual code. This allows the coding agent (and the human developer) to verify that the retrieved context is correct before acting on it.

The company describes the product as giving "Mythos-level programming ability to Opus-level coding agents" -- the claim being that better retrieval enables weaker models to perform at the level of stronger models, because the model's reasoning capability is the constraint rather than context quality.

---

## 5. Key Wedge and Differentiation

The wedge is the multi-hop, branching search architecture applied to code dependency graphs. This is structurally different from both standard embedding-based RAG (single-pass retrieval) and lexical search (string matching). The specific insight -- that code retrieval must follow the dependency graph, not just semantic similarity -- is the technical differentiator.

Key differentiators:
- **Iterative branching:** the planner decomposes a query into sub-searches, executes them in parallel, and synthesizes the results -- this is how a senior engineer mentally navigates a codebase, and no existing code search tool does it
- **Symbol and dependency awareness:** Percy understands the relationship between files, symbols, and their callers/callees -- not just which chunks are semantically similar to the query
- **Speed:** one-second warm index enables interactive use; retrieval must be fast enough to fit inside an agent reasoning loop without blocking
- **Exact citation:** file and line citations rather than summaries enable agent-verifiable context -- the agent can check its sources before making changes

---

## 6. Customer Profile

Primary customers are:

**Coding agent developers:** teams building AI coding tools (companies like Cursor, Devin/Cognition, Codeium, etc.) who need a retrieval layer they can plug into their agent architecture. This is the B2B developer tools market -- a relatively small number of customers with high volume and strong willingness to pay for infrastructure that improves agent quality.

**Enterprise software development teams:** large engineering organizations that have adopted AI coding assistants and want to improve accuracy on their own codebases. These organizations have the proprietary codebase complexity (10M+ lines, years of legacy code, intricate internal APIs) where the retrieval problem is most acute.

**Individual developers / small teams:** developers using coding agents on complex personal or professional projects who want better context retrieval. This is a high-volume, lower-ACV segment but potentially a significant adoption driver.

The F25 batch vintage and 4-person team suggest the company is in early customer development, likely with a handful of design partners or early users.

---

## 7. Business Model and Pricing

Perseus is likely structured as API-based infrastructure pricing:

- **API access:** coding agent developers pay per query or per index update; infrastructure-style pricing aligns with usage and scales with agent deployment volume
- **Enterprise contracts:** large engineering organizations may pay for dedicated index hosting, custom deployment, and SLA guarantees
- **Developer tier:** a free or low-cost tier for individual developers and small teams to drive adoption and establish the standard retrieval interface

The company description mentions "Perseus Search gives Mythos-level programming ability to Opus-level coding agents" -- the Mythos reference suggests awareness of the coding agent benchmarking ecosystem and a willingness to compete on measurable capability metrics.

Pricing specifics are not disclosed. At pre-seed stage with 4 people, the company is likely in design partner or beta testing rather than scaled commercial deployment.

---

## 8. Competitive Landscape

**Embedding-based Code Search:**
- **Sourcegraph (Cody):** enterprise code search and AI coding assistant with deep graph-based code navigation; a significant competitor with substantial enterprise adoption and a code graph approach that partially overlaps with Perseus's structural search
- **GitHub Copilot (Microsoft):** dominant in individual developer adoption; context retrieval is improving but currently limited in multi-hop capability
- **Cursor:** leading AI code editor; uses its own retrieval layer; potential customer or potential competitor

**RAG Frameworks:**
- **LlamaIndex, LangChain:** general-purpose RAG frameworks that can be applied to code; not code-specific and do not understand code structure
- **Continue.dev:** open-source coding assistant that supports custom context providers; potential integration target

**Academic/Research:**
- Multiple papers on code graph retrieval, tree-sitter-based indexing, and neural code search; Perseus would need to demonstrate a production advantage over the research baseline

**The key gap:** no production retrieval system currently offers multi-hop, iterative, branching search across code dependency graphs with interactive-speed indexing. The space is technically unoccupied at that specific level of sophistication.

**Risk:** Sourcegraph has a code graph and enterprise distribution. GitHub/Microsoft has the dominant distribution channel. The risk is that a well-resourced competitor improves their retrieval architecture before Perseus establishes meaningful adoption.

---

## 9. Expansion Path

**Phase 1 (current):** Coding agent infrastructure -- selling the retrieval API to coding agent builders and early-adopter development teams.

**Phase 2:** Enterprise codebase intelligence -- expanding from retrieval to analysis: "which code is most critical," "which changes would break what," "where are the security hotspots." The same indexing and traversal infrastructure that supports retrieval also supports static analysis at scale.

**Phase 3:** Multi-language, multi-modal expansion. Current focus appears to be on TypeScript/JavaScript and Python (the demo uses TypeScript). Expanding to Java, Go, C++, and other enterprise languages addresses the large enterprise software market.

**Phase 4:** The "Applied Lab" framing suggests Perseus intends to generalize the latent-space search methodology beyond code -- to other structured knowledge domains (legal documents, scientific literature, technical documentation) where hierarchical relationships matter and naive semantic search fails.

**Phase 5:** The launch was titled "Mantle - Automate your back office" -- which appears to be a prior or adjacent product direction. Understanding the relationship between the back office automation thread and the codebase retrieval product is important for evaluating strategic focus.

---

## 10. What Is Missing from Public Data

- **Revenue and customers:** pre-revenue or early design partners; no disclosed customers or pricing
- **Benchmark performance:** the "Mythos-level ability to Opus-level agents" claim needs quantification against SWE-bench, HumanEval, or a similar benchmark; the claim is compelling but not yet independently verified
- **Index construction cost and latency:** the one-second warm time is for an existing index; how long does it take to build the index for a large codebase (10M+ lines), and what is the cost?
- **The Mantle connection:** the YC launch page shows a title "Mantle - Automate your back office" for this company. This either represents a prior product that was pivoted, a different product line, or a naming confusion. Understanding the company's actual history and current product focus is essential.
- **Team composition:** Samrath Chadha is listed as founder; a 4-person team implies 3 other members who are not identified
- **Open source strategy:** most developer infrastructure companies either open-source the core to drive adoption or keep it proprietary; Perseus's strategy is not disclosed
- **Location dynamics:** a 4-person team in Bengaluru competing in the developer tools market dominated by US companies; understanding the sales and distribution strategy for a US-centric market is important

---

## 11. Founder Interview Questions

1. The YC launch page lists this company under "Mantle - Automate your back office" rather than Perseus. Can you clarify the relationship between Mantle and Perseus -- are these the same company, a pivot, or two separate products -- and what is the current strategic focus?

2. The core technical claim is that iterative branching search in latent spaces outperforms standard RAG for code retrieval. Can you walk through the specific architecture -- how does the planner decompose a query, how does it decide when to follow a dependency, and how does it know when to stop searching?

3. You claim to give "Mythos-level programming ability to Opus-level coding agents." Do you have benchmark results comparing agent performance with and without Perseus retrieval on SWE-bench or a similar standardized coding evaluation? What is the magnitude of the improvement?

4. Index construction is a prerequisite for retrieval. How long does it take to index a 1M-line codebase and a 10M-line codebase, and what is the infrastructure cost per indexed repository at scale?

5. Sourcegraph already has a code graph and graph-based code navigation with substantial enterprise adoption. How does Perseus differ architecturally from Sourcegraph's approach, and have you spoken to any customers who evaluated both?

6. Your team is based in Bengaluru. Your target customers -- coding agent companies and enterprise engineering teams -- are predominantly in the US and Europe. What is your go-to-market strategy for a US-centric market from a Bengaluru base, and who handles sales and customer relationships?

7. Cursor, Devin (Cognition), and other coding agent builders are potential customers for your retrieval API. Have you had conversations with any of them, and what was the feedback on whether they would use an external retrieval layer versus building their own?

8. The developer tools market has strong open-source dynamics. Is Perseus or will Perseus be open source, and if not, why not -- and how do you defend against an open-source alternative emerging?

9. Aaron Epstein is your YC group partner. What has his guidance been on the core strategic question of whether to go B2B (selling to coding agent companies) versus B2D (selling directly to enterprise development teams)?

10. What does the team look like beyond you -- who are the other 3 people, what are their technical backgrounds, and what are the specific technical risks in the retrieval architecture that you are most focused on solving over the next 6 months?
