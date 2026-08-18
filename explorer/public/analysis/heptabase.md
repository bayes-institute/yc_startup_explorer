# Heptabase — VC Investment Memo

**Company:** Heptabase
**Batch:** YC Winter 2022 (W22)
**Stage:** Post-seed (backed by YC, HOF Capital, Kleiner Perkins, Moving Capital, Tonic Fund)
**Sector:** AI / SaaS / Productivity / Consumer
**Location:** Manchester, United Kingdom
**Founders:** Alan Chan (CEO), Yeefun Lin (CTO), Ethan Wu (Product Design)
**Team Size:** 10

---

## 1. Industry Reality and Underlying Pain

Knowledge work is defined by the accumulation, synthesis, and application of information. Students write papers from hundreds of sources. Researchers build arguments from thousands of primary documents. Professionals develop expertise by connecting concepts across disciplines, projects, and years of experience. Yet the tools available for this work have changed remarkably little in their fundamental design.

The dominant note-taking paradigm — hierarchical folders of text documents — treats knowledge as a filing problem. Notes live in notebooks or directories, linked perhaps by backlinks, but fundamentally organized around containers. When the goal is to recall a specific note, this works adequately. When the goal is to synthesize across notes, to see relationships between ideas, to build a connected argument from disparate sources — the linear document paradigm actively obstructs the work.

The practical consequence: researchers keep dumping information into notes they never revisit. Students highlight PDFs they never reread. Knowledge workers maintain sprawling Notion databases that become too large to navigate and too disconnected to use. The core failure mode of every existing note-taking tool is that information goes in but insight rarely comes out. The problem is not input — it is synthesis and retrieval.

This is the pain Heptabase targets: not the inability to capture information but the inability to make captured information usable for the cognitively demanding work that follows.

---

## 2. Why This Problem Deserves a Company Now

Three shifts converge to make 2021-2026 the window:

**The volume of information has exceeded human processing capacity.** The amount of content a researcher, student, or professional is expected to engage with has grown faster than any linear note-taking system can handle. The tools of the previous decade — Evernote, Notion, Roam — were adequate when knowledge workers curated 200 notes. They break down at 2,000, and are unusable at 20,000. A visual, spatially organized system becomes proportionally more valuable as note count grows.

**AI can now serve as an active learning partner, not just a search index.** The integration of large language models into a knowledge base creates a qualitatively new capability: an AI that knows your notes can explain concepts in context, identify gaps in your understanding, generate structured learning plans, and surface connections you did not see. This is not keyword search — it is contextual synthesis. Heptabase AI agent that guides you toward your goals through structured, personalized learning sessions represents this shift.

**The research and student market is large and underserved by consumer tools.** Existing knowledge management tools are built for general productivity, not for the specific epistemic demands of students, researchers, and intellectually serious learners. Tools designed for general note-taking require significant configuration to serve research workflows. A purpose-built tool for deep learning has a product quality advantage that generic tools cannot easily replicate.

---

## 3. What Customers Did Before

**Students and researchers:** A combination of Notion or OneNote for general notes, Zotero or Mendeley for reference management, Readwise for reading highlights, and a PDF reader for annotation. None of these tools talk to each other in a way that enables synthesis. A researcher with 500 annotated papers, 1,000 Readwise highlights, and 300 Notion notes has three separate silos with no mechanism for connecting insight across them.

**Lifelong learners and intellectuals:** Roam Research or Obsidian for networked notes, with extensive plugin ecosystems built to simulate features that should be native. These tools are powerful but require significant technical sophistication to configure effectively and have steep learning curves that exclude non-technical users.

**Professionals doing complex research:** The majority use no formal knowledge management system at all. They rely on browser bookmarks, email threads to themselves, and the search function in their email client as their primary retrieval mechanism.

**The common failure mode:** Users of all existing tools report the same experience — they spend significant time inputting information and almost no time deriving value from it. The act of noting becomes the end, not the means.

---

## 4. Product Mechanics

Heptabase is built around a whiteboard-centric, card-based architecture with three core layers:

**Whiteboards and Cards:** The primary interface is a spatial canvas where notes (cards) are placed and arranged visually. Unlike linear document editors, the whiteboard allows users to see relationships between ideas spatially, group related concepts, and construct argument structures visually. This mirrors how humans actually think — not in hierarchical outlines but in networks and clusters of associated ideas.

**Connected Knowledge Base:** Notes are linked bidirectionally, with connections visible both in the graph view and on the whiteboard. The system integrates with external sources: Readwise (reading highlights), Zotero (academic references), PDFs (annotation), web clipper (web content). Everything enters a single knowledge base rather than being siloed by source type.

**AI Integration:** The AI layer operates at two levels. First, an AI agent can explain, query, and discuss any source within the knowledge base — asking the AI to explain a concept surfaces its presence across all linked notes and sources. Second, a structured AI learning agent provides personalized learning sessions based on the user accumulated notes and stated learning goals — demonstrated in the product tour with a Socratic philosophy curriculum that tracks the user progress through specific topics.

**Supporting features:** Block-based editor for rich text within cards, daily journals, offline access, real-time collaboration, mobile with voice note support, CLI for power users. The product boasts search across 10,000+ notes in under a second.

**Core thesis:** The whiteboard provides spatial thinking; the connected knowledge base provides completeness; the AI provides synthesis. Together they address the full cycle: capture, organize, and make usable.

---

## 5. Key Wedge and Differentiation

Heptabase primary differentiation is the visual spatial interface combined with deep source integration. The whiteboard canvas is the physical embodiment of the product thesis: that synthesis requires seeing relationships, and seeing relationships requires spatial organization that linear tools cannot provide.

Competitors occupy two distinct positions:
- **Text-first networked notes (Obsidian, Roam):** Powerful for connected note-taking but no native visual canvas, steep learning curve, no integrated AI learning agent.
- **General productivity tools (Notion, OneNote):** Accessible and widely adopted but built for task and project management, not knowledge synthesis. No visual canvas, no research workflow integration.

Heptabase is the only tool that combines spatial visual organization with comprehensive source integration (PDF, Readwise, Zotero) and an AI learning partner designed specifically for mastery of complex topics.

The backing profile — YC, Kleiner Perkins, HOF Capital — is unusually strong for a productivity tool at this stage, suggesting investor conviction that the product has differentiation worth defending.

---

## 6. Customer Profile

**Primary user:** Graduate students, academic researchers, and intellectually serious lifelong learners who regularly engage with complex, multi-source material. These users actively recognize that their current tools are failing them at the synthesis stage and are willing to pay for a solution.

**Secondary user:** Knowledge workers in research-intensive roles — policy analysts, consultants, journalists, authors — who process large volumes of source material and need to produce synthesized outputs (reports, articles, recommendations).

**User characteristics:** High information density in their work, above-average willingness to adopt new tools, some technical sophistication (comfortable with concepts like bidirectional links), and an intrinsic motivation to learn better. They are likely already using Notion, Obsidian, or Roam and are aware of those tools limitations.

**Market size consideration:** The serious learner segment is smaller than the general productivity market but has demonstrated willingness to pay for specialized tools. Obsidian $1M+ ARR from a community-supported model and Roam $15/month consumer pricing both validate that this segment pays.

---

## 7. Business Model and Pricing

Based on public positioning:

**Free trial:** 7-day trial visible on the product page, suggesting a consumer subscription model with a trial period before conversion.

**Consumer subscription:** Likely a monthly or annual subscription in the $10-20/month range, consistent with comparable tools (Roam Research at $15/month, Obsidian Sync at $8/month, Notion at $8-16/month).

**Collaboration:** Free collaboration for invited teammates is mentioned, suggesting the individual subscription includes a baseline collaborative capability without per-seat charges for guests.

**Business model considerations:** Consumer SaaS for knowledge management has a historically challenging LTV/CAC profile. The tools that have succeeded (Notion, Evernote at scale) have done so by moving into team and enterprise use cases where per-seat pricing and multi-user deployment create meaningfully higher ACVs. Heptabase current positioning appears consumer-first; whether it has a path to enterprise is a key strategic question.

---

## 8. Competitive Landscape

**Obsidian:** The dominant Markdown-based networked note-taking tool with a large plugin ecosystem. Highly customizable but requires significant technical setup and has no integrated AI learning agent. Open-source-adjacent (free desktop app with paid sync). Strong existing user base but a product philosophy historically resistant to AI integration.

**Roam Research:** The original networked thought tool that defined the bidirectional linking paradigm. Now considered by many users to have stagnated in development. A former market leader ceding ground.

**Notion:** The dominant general productivity tool. Enormous enterprise presence, recent AI features, but fundamentally designed for project management and team wikis — not for personal knowledge synthesis. The whiteboard product is feature-limited compared to Heptabase native canvas.

**Logseq:** Open-source Roam competitor with a strong community. Free self-hosted option creates a cost-sensitive competitive position.

**Reflect:** Clean, minimal networked notes tool with AI integration. More direct competitor on AI features but less differentiated on visual spatial design.

**NotebookLM (Google):** Google AI-native research tool with strong source ingestion and Q&A capabilities. Represents a major competitive threat if Google integrates Drive and expands to persistent notes management.

**Heptabase position:** The most differentiated product for users who need both visual spatial organization and deep source integration. The risk is that this niche is too specialized for venture-scale growth, or that a well-resourced competitor (Notion, Google) incorporates the core features.

---

## 9. Expansion Path

**Phase 1 (Current):** Build the best single-player knowledge synthesis tool for students and researchers. The personal AI learning agent is the key product differentiator and the primary reason a user chooses Heptabase over existing tools.

**Phase 2:** Expand collaboration capabilities. Research teams and academic groups working on shared knowledge bases represent a natural extension of the individual user model. If multiple researchers can work in the same connected knowledge base with shared whiteboards, the value proposition expands and per-account revenue increases.

**Phase 3:** Enterprise research applications. Market research firms, consulting practices, policy organizations, and pharmaceutical research teams all deal with large, complex, multi-source information environments and have budget for specialized tools.

**Phase 4:** API and integration platform. If Heptabase becomes the primary knowledge management system for research-intensive users, third-party tools (reference managers, lab notebooks, academic databases) will want to integrate directly.

**AI tutor expansion:** The structured AI learning session capability — demonstrated with the Socratic philosophy curriculum — is a distinct product that could be licensed or expanded into formal educational contexts (universities, professional certification programs).

---

## 10. What Is Missing from Public Data

- **Revenue and growth:** Heptabase has been active since YC W22 (early 2022). The team is small (10 people). Revenue, growth rate, and churn are not disclosed. For a W22 company now 4+ years old, the absence of publicized growth metrics is notable and invites scrutiny.
- **User count:** No publicly stated DAU, MAU, or subscriber count. The product page shows testimonials but no aggregate user statistics.
- **Retention profile:** Knowledge management tools have notoriously high churn — users enthusiastically adopt and then abandon when the initial excitement fades. Heptabase long-term retention rate is the most critical unknown.
- **Enterprise motion:** Whether Heptabase has any team or enterprise contracts, or whether the business is entirely individual consumer subscription, is unknown.
- **AI capability specifics:** The AI learning agent shown in the product tour appears compelling but the underlying architecture (what model, how context is managed across a large note database, what the reliability of structured learning sessions looks like) is not disclosed.
- **Geography:** Manchester, UK location may affect US enterprise sales motion and fundraising dynamics.
- **Market size reality check:** The TAM for serious learners who need visual knowledge synthesis is genuinely difficult to size. The addressable market may be large enough for a profitable business but too small for a venture-scale return unless the enterprise path materializes.

---

## 11. Founder Interview Questions

1. Heptabase launched in YC W22 — you have now been building for 4+ years with a team of 10 and backing from Kleiner Perkins and HOF Capital. What does the current revenue run rate look like and what does growth look like year over year?

2. Knowledge management tools are famous for high churn — users adopt enthusiastically and then abandon 3-6 months later when the initial excitement fades. What is your 12-month retention rate for paying subscribers, and what have you learned about what separates users who stay from users who leave?

3. The AI learning agent you have built — the one that runs structured Socratic sessions — seems qualitatively different from a simple AI chatbot over notes. Walk me through the architecture: how does the agent track progress, maintain continuity across sessions, and avoid hallucinating content?

4. Alan, you dropped out of both Minerva University and National Taiwan University to pursue better ways of learning. How does that experience directly inform what you have built, and what did you understand about learning from personal experience that you could not have gotten from user research?

5. Obsidian has a massive plugin ecosystem and a deeply loyal community. What is the switching cost that makes users stay in Heptabase once they have invested time in building their knowledge base, and have you measured how long it takes for a user to reach the point where leaving feels too costly?

6. The whiteboard canvas is your core differentiator. What percentage of your active users actually use the whiteboard regularly versus using Heptabase primarily as a text-based note-taking tool with better organization?

7. NotebookLM from Google is a well-resourced AI research tool with strong source ingestion. How do you think about the risk that Google expands NotebookLM into persistent knowledge management, and what specifically does Heptabase do that you believe Google cannot replicate?

8. The team is 10 people headquartered in Manchester. How does that affect your sales motion for enterprise deals, and is there an intentional reason to stay in the UK rather than relocate closer to the US market?

9. You have both a personal productivity use case (individual learner) and a potential team use case (research teams, academic groups). Which path to enterprise do you see as more tractable: selling a team version of the personal product to existing user groups, or building a distinct enterprise product for institutional research teams?

10. With Kleiner Perkins and HOF Capital as investors, what is the expected venture outcome — are you building toward a potential acquisition by a large productivity platform (Notion, Microsoft, Google), or toward a standalone public company, and how does that shape your product strategy?
