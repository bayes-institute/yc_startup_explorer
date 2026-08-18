# Perceptron ML -- VC Investment Memo

**Batch:** S26 | **Stage:** Pre-seed / YC | **Location:** San Francisco, CA | **Team:** 2
**Sector:** Legal Tech -- Bespoke AI Systems for Law Firms
**Website:** perceptronml.com | **YC Partner:** Jared Friedman

---

## 1. Industry Reality and Underlying Pain

Law firms are among the most information-dense organizations in the economy. A large firm manages thousands of active matters simultaneously, each producing a continuous stream of documents, filings, communications, and billable events. Yet the fundamental tools of legal practice -- email, Word, time-entry software, docket trackers -- have not structurally changed since the 1990s.

The direct cost of this lag is measurable. Attorneys consistently underestimate billable hours when reconstructing time entries after the fact, with studies suggesting revenue leakage of 10-30% of billable work. Associates spend a material fraction of their hours on cite-checking, document review, and research tasks that are intellectually low-value but professionally high-stakes because an error -- a hallucinated case citation, a missed filing deadline, overlooking a precedent -- carries career and malpractice consequences.

The indirect cost is competitive. Firms that can research faster, respond to client inquiries more quickly, and staff matters more leanly will win clients and compress margins for slower competitors. Legal AI is not a productivity nice-to-have; it is increasingly a competitive necessity.

The specific problem that has blocked adoption of generic AI tools in legal practice is hallucination. The legal world runs on citations to primary authority. A chatbot that invents a case, misquotes a statute, or attributes a holding to the wrong jurisdiction does not save time -- it creates malpractice liability. Off-the-shelf legal AI products have not resolved this problem in a way that satisfies the professional responsibility standards that govern attorney conduct.

---

## 2. Why This Problem Deserves a Company Now

The combination of two developments makes this moment structurally different from prior legal tech waves. First, large language models have crossed a threshold of fluency and reasoning capability that makes them genuinely useful for substantive legal work -- not just keyword search or form population. Second, inference speed and cost have dropped enough that bespoke, firm-specific deployment is economically viable without requiring the infrastructure budgets of an AmLaw 100 firm.

The specific architectural insight Perceptron ML is exploiting -- that the hallucination problem is solvable if you architect the system to require citation verification before any claim can be asserted -- is not obvious to law firms trying to adopt generic AI products. The firms best positioned to benefit from AI are also the firms most burned by early AI experimentation. A vendor that solves the trust problem with a verifiable grounding architecture, deployed privately in the firm's own environment, addresses the exact failure modes that have caused cautious adoption.

---

## 3. What Customers Did Before

Before Perceptron ML, law firms managed their AI exposure through one of three approaches:

- **Generic legal AI products (Harvey, Lexis+ AI, Westlaw AI):** browser-based tools with shared infrastructure, shared training, and hallucination rates that require attorney review of every output; these tools have struggled with the professional responsibility concern about client data leaving firm control
- **Manual workflows:** associates conducting research through Westlaw/LexisNexis with human cite-checking, time entry reconstructed weekly from calendars and email, docket monitoring through manually refreshed saved searches
- **Internal IT projects:** large firms attempting to build proprietary AI systems using OpenAI or Anthropic APIs with internal engineering teams; typically slow, expensive, and difficult to maintain without dedicated AI engineering talent

The status quo is both expensive (in associate hours) and risky (in the quality of human judgment applied to high-volume, low-margin tasks like document review and cite-checking).

---

## 4. Product Mechanics

Perceptron ML builds custom AI systems for law firms across five primary use cases:

**AI Timekeeping:** An agent that observes work activity in real time -- calendar events, document openings, email threads -- and drafts time entries as work happens, rather than asking attorneys to reconstruct their week from memory on Friday. This addresses the revenue leakage problem directly and has a clear, measurable ROI.

**Client Acquisition and Matter Monitoring:** Standing surveillance agents that monitor dockets, regulatory filings, news sources, and social platforms for signals relevant to a firm's practice areas and existing client matters. The system surfaces opportunities (potential new matters) and risks (adverse developments in existing matters) the moment they appear -- replacing manual docket refreshes and saved searches that go stale.

**Grounded Legal Research:** The cornerstone system. Queries are answered only if every claim traces to a primary source the system has actually retrieved and checked. The grounding engine is the architectural differentiator: it is not a standard RAG system that embeds documents and retrieves similar text; it is a verification layer that requires the system to demonstrate that a cited authority says what it is claimed to say, at the specific location cited. Answers arrive with citations the attorney can open and verify -- closer to a proof than a generation.

**Discovery Review:** Document-by-document analysis and categorization at scale, with human-in-the-loop review for borderline determinations. Replaces the first-pass associate review layer.

**Drafting:** Motions, letters, and memos generated from firm templates in the firm's voice, grounded in the firm's own prior work product. Not boilerplate generation -- matter-specific drafts that a senior associate or partner can edit rather than start from scratch.

All systems are deployed in the firm's own infrastructure -- on-premises or private cloud -- with no shared training data and no client data leaving the firm's control.

---

## 5. Key Wedge and Differentiation

The primary differentiator is the grounding engine, not the surface features. Any reasonably capable AI vendor can produce a legal research chatbot. The hard technical problem is preventing hallucination at the level of professional reliability -- meaning that when the system cites a case, the case exists, the holding is accurately described, and the citation format is correct.

Perceptron ML's grounding engine enforces a constraint that generic RAG systems do not: a claim cannot appear in an output unless the system has retrieved and verified the primary source at the specific location cited. This is structurally different from similarity search, which retrieves documents that are semantically close to a query without verifying that the retrieved content actually supports the claim being made.

Secondary differentiators:
- **Private deployment:** client data never leaves firm control; satisfies professional responsibility obligations that cloud-hosted shared systems cannot
- **Bespoke construction:** each system is trained on the firm's own matter files, so research and drafting outputs reflect the firm's specific practice, templates, and voice -- not generic legal writing
- **Services-led go-to-market:** the relationship-intensive approach to legal tech sales, where trust is built through demonstrated technical capability rather than marketing, is well-suited to the partnership structure of law firms

---

## 6. Customer Profile

The primary customer is the managing partner or technology partner at a mid-sized to large law firm (roughly 20-500 attorneys). These firms have enough matter volume for AI systems to demonstrate measurable ROI but are typically underserved by the enterprise-first legal tech vendors who prioritize AmLaw 100 deployments.

Secondary customers are boutique firms with high-intensity practice areas -- IP litigation, securities litigation, regulatory practice -- where research accuracy and speed directly determine client outcomes and where the professional liability of an AI error is most acute.

The buying process is relationship-driven. Law firm technology decisions require sign-off from firm leadership and often involve IT, risk management, and ethics counsel sign-off on data handling. A services-led approach -- building a relationship through a demonstration or pilot system before committing to a full deployment -- is well-matched to this environment.

---

## 7. Business Model and Pricing

Perceptron ML's model is services-led with likely evolution toward recurring software revenue:

- **Custom development engagements:** each system is built to order for a firm's specific practice, matters, and workflow; pricing is likely project-based initially, in the range of six figures per system for the custom build
- **Ongoing maintenance and model updates:** as matter files grow and practice evolves, the underlying models need retraining and the grounding engine needs updating; this creates a natural recurring services relationship
- **Potential evolution to SaaS:** the core grounding engine and the five module types (timekeeping, monitoring, research, discovery, drafting) are replicable across firms; there is a path to a productized platform with a configurable deployment layer, though this requires significant engineering investment

Pricing details are not public. At 2 people, the company is in its earliest customer-discovery phase and likely charging enough to cover time and establish proof points rather than at scale prices.

---

## 8. Competitive Landscape

**Generic Legal AI Platforms:**
- **Harvey:** raised $100M+; focused on large law firms; general-purpose legal AI with shared infrastructure; does not solve the private deployment or grounding problems at the same depth
- **Lexis+ AI, Westlaw AI (Thomson Reuters):** integrated into existing research platforms; strong distribution but anchored to the existing database model; not bespoke or privately deployed
- **Spellbook, Ironclad AI:** contract review and drafting; adjacent but not directly competitive with full-stack firm AI

**Adjacent Legal Tech:**
- **Relativity, Reveal, Logikcull:** e-discovery platforms with AI review; established in the discovery workflow; Perceptron ML's discovery capability competes at the margin but targets a different part of the workflow

**The key insight:** none of the above vendors deploy bespoke systems trained on a specific firm's matter files and deployed privately in the firm's environment. The competitive frame is not "which legal AI chatbot is better" but "which firm AI implementation partner do you trust with your client data and professional reputation."

---

## 9. Expansion Path

**Phase 1 (current):** Custom system deployments at individual law firms, likely starting with a single module (research or timekeeping, both of which have immediate measurable ROI) and expanding to the full suite within each firm.

**Phase 2:** Vertical expansion to adjacent professional services firms that have the same underlying problem -- citation-verified knowledge work, private data deployment, complex matter management. Investment banks, accounting firms, and consulting firms all have analogous needs.

**Phase 3:** Platform productization. The grounding engine and module library become configurable software rather than custom builds, allowing the company to serve a larger number of firms with lower per-firm cost. This is the transition from a services business to a software business.

**Phase 4:** The grounding engine itself as a standalone product. A reliable, citation-verifiable fact-checking layer that can be embedded in any professional AI application -- legal, medical, financial -- is a broadly applicable capability.

---

## 10. What Is Missing from Public Data

- **Customer count and revenue:** as a 2-person S26 company, Perceptron ML is pre-revenue or very early revenue; no disclosed customers or contract sizes
- **Technical depth of grounding engine:** the core claim -- that every fact is verified against a primary source before a model can cite it -- is a strong architectural assertion; the specific implementation and its failure modes are not publicly described
- **Scope of private deployment:** "deployed in your environment" could mean anything from a Kubernetes cluster in the firm's cloud account to an on-premises server; the specifics matter for firms with strict IT and compliance requirements
- **The Marcotte brothers' legal domain expertise:** Peyton has a mechanical engineering background and experience in astronaut exercise equipment; Michael has AI research experience at NVIDIA in hardware debugging and formal verification; neither has a legal background; the question is how they developed domain depth and who advises on professional responsibility and legal workflow
- **Pricing and deal structure:** no information on how the custom development model is priced or whether there is a recurring component
- **Competition from firms building internally:** AmLaw 100 firms are actively building internal AI teams; the mid-market opportunity depends on whether Perceptron ML can demonstrate capability that exceeds what a firm's internal team can build

---

## 11. Founder Interview Questions

1. Neither of you has a legal background -- Peyton comes from mechanical engineering and aerospace, Michael from AI research at NVIDIA. How did you develop the domain expertise to design systems for law firms, and who are your legal advisors on professional responsibility, attorney-client privilege, and workflow requirements?

2. The grounding engine is the core technical claim. Can you explain the specific architecture -- is it a retrieval-augmented system, a tool-calling system, or something structurally different -- and what is the actual false citation rate in production deployments compared to a standard RAG baseline?

3. You describe deployment in the firm's own environment. What does that mean technically -- on-premises servers, private cloud instances, VPCs -- and what is the minimum IT infrastructure requirement for a firm to deploy one of your systems?

4. What is your first customer? What system did you build, what problem did it solve, and what quantitative improvement can you demonstrate in billable hours captured, research time, or error rate?

5. How are you pricing custom development engagements, and what does the typical commercial structure look like -- fixed project fee, time-and-materials, recurring license, or some combination?

6. Harvey has raised over $100M and is actively targeting the same law firm market. What is your specific competitive differentiation against Harvey beyond private deployment -- and have you spoken to any firms that evaluated Harvey and chose you instead?

7. The timekeeping module captures work activity in real time from calendar, documents, and email. How are you handling the privacy and data minimization concerns that arise when an AI agent monitors attorney workstreams, and what is the firm's ethical obligation to disclose AI timekeeping assistance to clients?

8. Jared Friedman is your YC group partner. What has his guidance been on go-to-market strategy -- specifically, are you pursuing law firms directly, through bar association relationships, or through legal tech ecosystem partners?

9. The law firm buyer process typically involves IT, risk management, ethics counsel, and firm leadership. How long is your current sales cycle, and what is the biggest objection you encounter beyond the obvious data security concern?

10. What is the path from a 2-person custom development shop to a scalable software company? At what revenue or customer milestone do you make the transition, and what does the team need to look like at that point?
