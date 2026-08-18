# Tiptap — Investment Memo

**Batch:** S23 (Summer 2023) | **Stage:** Growth | **Team:** 19 | **Location:** Berlin, Germany
**Founded:** 2022
**Founders:** Philip Isik (co-CEO), Sebastian Schrama (co-CEO), Sven Adlung (lead frontend), Patrick Baber (DevOps), Nick Hirche (UX/UI), Timo Isik (lead backend)
**YC Partner:** Tom Blomfield
**Website:** https://tiptap.dev

---

## 1. Industry Reality and Underlying Pain

Every modern software product that handles text — knowledge bases, CMS platforms, collaboration tools, note-taking apps, documentation systems, AI assistants, LMS platforms, and dozens of other categories — needs a rich text editor. Building a production-quality rich text editor from scratch is extraordinarily painful: it requires deep browser compatibility work, complex state management for nested content structures, real-time collaboration infrastructure (operational transformation or CRDTs), and increasingly AI integration for writing assistance and agent-driven editing. A team underestimating this scope will spend 6 to 18 months building editor primitives instead of shipping product.

The market for document editors is not a niche: Notion, Coda, Linear, Confluence, Roam, Obsidian, and dozens of funded companies exist entirely because users desperately need better ways to create, organize, and collaborate on documents. The developer toolkit layer — the infrastructure that powers these products — has been underserved relative to the application layer. Developers building Notion-like products want to focus on their unique value (AI features, specific workflow integration, particular user experience) rather than reinventing the cursor, the collaborative sync engine, or the DOCX parser.

---

## 2. Why This Problem Deserves a Company Now

Three forces converge in 2023 to 2025 to make this the right moment for a specialized editor toolkit company.

First, the proliferation of AI-native products creates a new class of editor requirements. AI writing assistants need to stream text into editors, invoke agent workflows that restructure document content, apply track-changes for review, and make context-aware selections — none of which are supported by traditional editor frameworks. Building AI-native editor behavior on top of ProseMirror or Quill is a major undertaking; Tiptap is building it as a first-class feature.

Second, the appetite for embedded document experiences has expanded beyond productivity tools. Sales tools, healthcare platforms, legal tech, HR systems, and developer platforms all want rich document editing embedded in their workflows. Each of these builders needs an editor toolkit, not a finished product.

Third, the open-source-to-commercial model has matured as a viable SaaS business model. Tiptap's 37.9k GitHub stars and 65.7M monthly NPM downloads represent a distribution asset of extraordinary value — an installed base of developers who already trust and use the library, creating a clear funnel for paid cloud and collaboration services.

---

## 3. What Customers Did Before

Developers building document-centric products before Tiptap had three options, all painful.

**Build on bare ProseMirror:** ProseMirror is a powerful but extremely low-level library that requires deep expertise to use. Writing a production editor on bare ProseMirror typically requires a dedicated frontend specialist and months of development — it is the editor framework equivalent of writing machine code.

**Use legacy editors (Quill, Draft.js, Slate):** These frameworks are older, have accumulated technical debt, have smaller communities, and are not designed for modern use cases like real-time collaboration or AI integration. Many companies spent years on these frameworks and later migrated, a painful and expensive process.

**License commercial editors (Froala, TinyMCE, CKEditor):** These mature commercial products provide stability but are designed for traditional web publishing rather than collaborative, AI-native applications. They are often monolithic, difficult to customize, and have licensing models that become expensive at scale.

None of these options provided the combination Tiptap offers: open source flexibility, modern collaboration architecture, AI-native extension points, and a commercial cloud layer for advanced features.

---

## 4. Product Mechanics

Tiptap is structured as an open-source core with a paid commercial layer.

**Open Source Core (Tiptap Editor):** A headless rich text editor framework built on ProseMirror, licensed openly. "Headless" means Tiptap provides the data model and behavior without prescribing UI — developers bring their own components and styles. The framework supports 100+ extensions for formatting, media embedding, mentions, tables, custom nodes, and more. This is the engine behind the 65.7M monthly NPM downloads.

**Paid Extensions and Cloud Services:**

- *AI Toolkit:* Tools for building AI agents that edit documents — streaming text insertion, track-changes review workflows, context-aware selection APIs, and multi-document workflows. Enables builders to embed LLM-powered writing assistants and autonomous document agents.
- *Collaboration:* Real-time collaborative editing with live cursors, offline sync, and conflict resolution. Powered by Y.js (CRDT-based). Available as self-hosted or Tiptap Cloud.
- *Comments:* Inline and document-level comment threads, designed for collaborative review workflows.
- *Documents:* Cloud document storage and management.
- *Conversion:* High-fidelity DOCX, ODT, and Markdown import/export. A deeply underrated capability: most editors handle these formats poorly, creating compatibility barriers with the Microsoft Office ecosystem.
- *Pages:* Word-style page layout within the editor, enabling print-ready document formatting.

**UI Components and Templates:** Pre-built React component libraries and starter templates (Notion-like, simple editor, comments template) that reduce integration time from days to hours for common use cases.

The architecture is deliberately headless and extension-first: developers compose the exact editor they need rather than accepting a one-size-fits-all solution.

---

## 5. Key Wedge and Differentiation

**Distribution moat via open source:** 37.9k GitHub stars and 65.7M monthly NPM downloads represent deep market penetration at the developer layer. Developers who have already integrated Tiptap are unlikely to rip it out and rebuild on a competitor. The open source distribution also creates organic inbound from developers discovering Tiptap through search, tutorials, and community recommendations. Competitors cannot replicate this installed base without years of sustained community investment.

**Customer validation at the top of the market:** LinkedIn, GitLab, Axios, and Anthropic are among Tiptap's disclosed customers. These represent enterprise engineering teams that evaluated available options and chose Tiptap. LinkedIn's editor requirements alone (scale, performance, accessibility) are extraordinarily demanding; that reference is a powerful signal.

**AI-native architecture timing:** Tiptap made an early bet on AI integration as a first-class feature, not an afterthought. As every SaaS product rushes to add AI writing features, Tiptap's AI Toolkit is the path of least resistance for the developer building that integration.

**Extension ecosystem network effect:** The open-source extension ecosystem means the community builds and maintains integration extensions for dozens of tools that Tiptap does not have to build itself. Switching to a competitor means losing access to community extensions.

---

## 6. Customer Profile

Tiptap serves two distinct customer profiles.

**Developer and startup builders:** Small teams and individual developers building document-centric products who need a production-quality editor without dedicating engineering resources to editor primitives. They discover Tiptap through npm, GitHub, or community recommendations, integrate the open-source core quickly, and convert to paid services when they need collaboration, AI features, or cloud document storage. The self-serve, open-source-first model is perfectly calibrated for this segment.

**Enterprise engineering teams:** Larger companies (LinkedIn, GitLab, Anthropic-scale) with complex editor requirements — accessibility compliance, custom workflows, deep integration with internal systems, enterprise SLAs. These customers evaluate Tiptap against commercial alternatives and choose it for its flexibility. They typically require direct sales engagement and enterprise licensing.

The dual-segment model is efficient: open-source self-serve handles the long tail without sales cost, while enterprise accounts drive higher ACV and provide credibility that accelerates self-serve adoption.

---

## 7. Business Model and Pricing

Tiptap follows a classic open-core structure. The open-source editor core and basic extensions are permanently free — the primary growth engine. Tiptap Cloud (SaaS) provides paid collaboration, document storage, comments, and AI Toolkit features; pricing is likely usage-based and/or seat-based. Enterprise licensing offers custom contracts with SLAs and dedicated infrastructure.

Gross margins on the SaaS cloud layer should be high (70 to 80%+), consistent with developer infrastructure businesses. The key risk is the conversion rate from free open-source users to paid cloud — a metric not publicly disclosed. Team size of 19 with 6 founders, Berlin-based, suggests a lean and efficient operation. European cost structure is a meaningful advantage relative to SF-based competitors of similar scale.

---

## 8. Competitive Landscape

**ProseMirror (open source):** The foundation Tiptap builds on. Not a competitor — it is infrastructure.

**Quill / Draft.js / Slate:** Legacy frameworks with older architectures. Less active development, weaker collaboration support, not AI-native. Tiptap is the modern successor for most use cases.

**Lexical (Meta/Facebook):** An actively maintained, high-performance editor framework from Meta. More opinionated than Tiptap, excellent performance, but less mature in collaboration and commercial cloud services. The most credible open-source competitor.

**Traditional commercial editors (Froala, TinyMCE, CKEditor):** Larger sales teams and established enterprise relationships, but architecturally older and less suited to modern collaborative/AI use cases.

**Liveblocks, PartyKit (collaboration infrastructure):** Provide real-time collaboration infrastructure that can be used with multiple editor frameworks, including Tiptap. Potential partners or adjacencies.

---

## 9. Expansion Path

**Near term:** Deepen AI Toolkit to become the canonical solution for AI-agent document editing as every SaaS product adds AI writers and agents. Expand Pages and Conversion to capture the Microsoft Word replacement workflow.

**Medium term:** Expand enterprise sales capacity — the LinkedIn/GitLab customer profile suggests high ACV potential that a 19-person team cannot fully capture without dedicated enterprise sales. Geographic expansion in the US is important given the Berlin base.

**Long term:** Platform expansion — Tiptap could become the de facto editor layer for the broader developer ecosystem in the same way Stripe became the payments layer. Building a marketplace for community extensions would formalize the ecosystem and create stronger platform lock-in.

---

## 10. What Is Missing from Public Data

- **ARR and conversion rate:** The most important unknown is the conversion rate from 65.7M monthly NPM downloads to paid cloud subscribers.
- **Enterprise contract sizes:** LinkedIn and GitLab relationships are mentioned but not quantified. ACV on enterprise contracts would clarify the ceiling of the business.
- **Collaboration cloud adoption:** How many teams are using Tiptap Cloud for real-time collaboration, and what is the retention and expansion rate of that cohort?
- **Lexical competitive dynamics:** Understanding how head-to-head evaluations against Meta's Lexical typically go is important for competitive positioning.
- **Founder equity and cap table:** Six co-founders means diluted equity per founder and potential governance complexity.
- **Revenue from AI Toolkit:** The AI features are recent additions. Understanding early commercial traction there matters for the AI narrative.

---

## 11. Founder Interview Questions

1. You have six co-founders with clearly delineated roles — how do you make high-stakes decisions as a team (product direction, pricing, fundraising) and have there been significant disagreements that tested the founding team's cohesion?

2. You have 65.7M monthly NPM downloads — what percentage of those represent active, recurring integrations versus one-time experiments, and what is your observed conversion rate from open-source users to paid cloud subscribers?

3. LinkedIn is a flagship customer reference — can you describe the use case they built on Tiptap, how you won that deal, and what the enterprise contract structure looks like in terms of ACV and length?

4. Meta's Lexical is gaining momentum as an open-source alternative — how do you typically position Tiptap against Lexical in head-to-head evaluations, and where do you lose deals to it?

5. Your AI Toolkit is a differentiating feature — how many customers are paying specifically for AI agent editing capabilities today, and what use cases are they building?

6. The open-source core is your primary distribution engine but also your primary competitive vulnerability — what would happen to your business if Lexical or a hyperscaler invested heavily in open-source editor infrastructure?

7. You are Berlin-based with a lean team of 19 — how do you plan to build US enterprise sales capacity without relocating leadership, and do you see the European cost structure as a durable advantage or a growth constraint?

8. Bidirectional Markdown support and better DOCX import/export have been recent launches — how much of your revenue or adoption growth came from the document format compatibility features specifically?

9. What is your cloud infrastructure cost as a percentage of revenue for the collaboration features — real-time sync is operationally intensive, and gross margin on that service is an important signal for the business model's scalability?

10. If you were to double the team in the next 12 months, what functions would you hire for first — engineering depth, enterprise sales, or something else — and what does the path to $10M ARR look like from where you are today?
