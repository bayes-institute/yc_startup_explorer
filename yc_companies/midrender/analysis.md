# Midrender — Investment Memo

**Batch:** S23 | **Stage:** Very Early / Pivot | **Sector:** AI-Powered Video Creation / Developer Marketing Tools | **Location:** San Francisco | **Team:** 1

---

## 1. Industry Reality and Underlying Pain

Every software feature that ships needs to be communicated to customers, prospects, and the sales team. The gold standard for this communication is a polished animated walkthrough video — a motion graphics sequence that shows the product in action, explains the value concisely, and can be embedded in a landing page, sent in a sales email, or shared in a product release announcement. These videos convert better than text, require less attention than a live demo, and communicate technical capability more clearly than a screenshot.

The problem is that creating these videos is expensive and slow. Hiring a motion graphics designer or video production agency to produce a 60-second product walkthrough typically costs $2,000-$10,000 and takes 2-4 weeks, by which point the feature has already shipped and the marketing moment has passed. In-house tools like Loom (screen recording) or Camtasia (screen recording + editing) require significant manual effort — writing a script, recording the screen, editing cuts, adding graphics and text — which amounts to half a day or more of focused work from someone who knows the product well enough to demo it accurately. Canva and CapCut offer animation templates but produce generic, non-technical content that cannot accurately represent code-level functionality.

The velocity mismatch is the core problem. AI code generation tools are accelerating the rate at which software features ship. Product and marketing teams cannot keep pace. The result is either a growing backlog of unannounced features, low-quality hastily-produced videos, or launch videos that are technically inaccurate because the person who made the video did not understand the code deeply enough.

---

## 2. Why This Problem Deserves a Company Now

**AI code understanding has crossed a threshold.** Large language models can now read a codebase, understand what a feature does at a functional level, and generate accurate descriptions. This capability, applied to video script generation, solves the technical accuracy problem — the video can now be generated from the code itself rather than from a marketer's imperfect understanding of it.

**Programmatic video creation is mature.** The open-source ecosystem for code-driven video production (Remotion, Motion Canvas, Revideo — the founder's own prior project) has matured to the point where high-quality motion graphics can be generated programmatically rather than hand-crafted in Adobe After Effects. This creates the technical foundation for an AI agent that generates video as code output.

**The pace of software shipping is accelerating.** With AI-assisted coding tools, engineering teams are shipping features faster than ever. The video production backlog grows proportionally. Any tool that compresses the time from code merge to polished launch video from weeks to minutes captures a real and growing market.

**Convergence of two hard technical problems.** Combining code comprehension (AI reads codebase, understands feature) with programmatic motion graphics (Revideo-style code-to-video) is technically non-trivial. A founder with deep expertise in both — Konstantin Hohr built Revideo (code-based video creation) and worked on ML systems at DynamoAI — is unusual and represents a real technical advantage.

---

## 3. What Customers Did Before

Product and marketing teams currently use a range of inadequate substitutes:

- **Freelance designers:** Fiverr or Upwork motion graphics contractors can produce polished videos at $500-$5,000 per video, but they require detailed scripting and direction, and a 2-week turnaround means the launch video arrives after the launch.
- **Internal screen recording:** Loom, Camtasia, or QuickTime screen recordings with basic cuts and voiceover. Fast to produce but low production value, and the person recording often makes errors or omits key details.
- **Canva / CapCut templates:** Easy to use but produce generic, template-looking content that does not represent code-level technical features well.
- **No video:** Many features simply do not get a launch video. The team writes a blog post or release note and moves on.
- **Sales team live demos:** The feature is demoed live on sales calls, which requires the sales engineer to understand the technical implementation well enough to demo accurately. This is a training and enablement cost for every feature.

The common thread across all these approaches: either slow and expensive (agency/freelance), fast but generic (templates), or accurate but not scalable (live demo).

---

## 4. Product Mechanics

Midrender is a visual editor for creating motion graphics, powered by an AI agent that reads codebases:

- **Codebase comprehension agent:** The AI agent is pointed at a codebase (presumably via GitHub URL or local directory), reads the relevant code, understands what the feature does functionally, and uses that understanding to generate an initial animated walkthrough — not a template, but a customized sequence that reflects the specific feature being launched.
- **Generated animation:** The output is a motion graphics sequence that walks through the feature, presumably including code snippets, UI screenshots, and animated annotations that highlight what changed.
- **Full timeline editor:** The generated animation is not a black-box output — it lands in a full timeline and design editor that allows the user to fine-tune every frame, adjust timing, change typography and colors, and modify the narrative. This is the difference between "AI creates the first draft" and "AI creates the final product."
- **Output format:** The final output is a video (or animated sequence) suitable for embedding in product launch pages, sharing in Slack, posting on social media, or using in sales decks.

Note: Midrender website was inaccessible during data collection (timeout), so product details are inferred from the YC company description. The technical foundation is Revideo (the founder's prior open-source project), which enables code-driven video creation.

---

## 5. Key Wedge and Differentiation

**Code-awareness as technical accuracy guarantee.** Every other video creation tool starts from a human description of the feature. Midrender starts from the code itself. This means the video can be generated with the technical accuracy of the engineer who wrote the feature, not the marketing team member who described it. For developer tools companies, technical accuracy in product demos is a significant competitive differentiator — developers are unforgiving of inaccurate demos.

**Speed from merge to video.** If the agent can read a pull request or a codebase diff and generate a launch video automatically, the path from "feature merged" to "video posted" collapses from weeks to potentially hours. This is a qualitative change in what product marketing teams can do — they can launch every feature with a video, not just the big ones.

**Founder's proprietary technical foundation.** Revideo (the founder's open-source project) is a programmatic video creation library with a real developer user base. Midrender is built on top of this foundation, giving the product a technical head start and the founder deep expertise in the specific technical domain of code-driven video.

---

## 6. Customer Profile

The primary buyer is a product marketer (PMM), product manager, or developer relations engineer at a software company that:

- Ships features frequently (weekly or faster)
- Needs polished product launch videos
- Currently lacks the design capacity to produce them quickly and affordably

The most natural first customer segment is PLG SaaS companies and developer tools companies. These companies ship frequently, care deeply about technical accuracy in their marketing, and have a culture that respects programmatic and AI-driven approaches. They are also most likely to appreciate a tool that reads code, since their audience does too.

Secondary customer: the sales enablement team at a software company that needs demo videos for the sales team to use in outbound sequences, without requiring a sales engineer on every call.

---

## 7. Business Model and Pricing

No pricing is publicly disclosed. The likely model:

- **Per-video or credit-based:** A consumption model where users pay per video generated, with a free tier for evaluation.
- **Subscription with video generation limits:** A monthly subscription that includes a defined number of video generation credits.
- **Team/seat subscription:** For marketing teams generating videos across multiple products and features.

Given the quality of work required (motion graphics, AI generation, editing) and the current market pricing for comparable services (freelance video: $2,000-$10,000 per video), there is substantial pricing power if the product delivers comparable quality. Even at $200-$500 per video, the product is 10x cheaper than the alternative if the quality is comparable.

---

## 8. Competitive Landscape

**Loom** (acquired by Atlassian for $975M) dominates screen recording for async communication but is not motion graphics and requires significant human effort per video. **Descript** enables AI-powered video editing (remove filler words, edit by transcript) but starts from recorded footage, not generated from code. **Synthesia** and **HeyGen** generate AI avatar videos but are not code-aware and do not produce motion graphics walkthroughs. **Camtasia** is the professional screen recording and editing standard but is entirely manual. **Canva Video** and **CapCut** offer templates but no code comprehension.

In the code-to-video specific category: **Revideo** (the founder's own open-source project) and **Remotion** are developer tools for creating videos programmatically, but they are programming libraries for engineers, not product tools for marketers. Midrender's AI layer is what converts the engineering library into a marketing product.

No competitor currently combines AI codebase comprehension with programmatic motion graphics generation. This is a genuinely novel approach, though the category is nascent and unproven.

---

## 9. Expansion Path

**Near-term:** Multiple output formats — the same generated animation could be trimmed to a 15-second social clip, exported as a GIF for documentation, or rendered as a looping embed for a product landing page. This multiplies the value of a single generation event.

**Medium-term:** GitHub Actions integration — automatically generate a launch video on every PR merge that updates a defined directory. This would make video creation a zero-human-touch workflow for teams that want complete automation.

**Long-term:** Localization — AI narration in multiple languages, making international product launches achievable without translation budget. This is a natural expansion given the AI stack already in place for content generation.

**API product:** Expose video generation as an API that developer tools platforms, documentation systems, and changelog services can call programmatically. This would allow Midrender to become infrastructure for the broader product communication ecosystem.

---

## 10. What Is Missing from Public Data

- **Revenue and customer count.** No revenue or customer figures are disclosed. The product website was inaccessible during research, making it impossible to assess current product state.
- **Team scale risk.** A team of 1 is the most significant red flag in this memo. Building an AI agent (codebase comprehension), a video generation pipeline (Revideo-based), and a full timeline editor simultaneously is a multi-discipline engineering challenge. The absence of a co-founder or early engineer is a material execution risk.
- **Pivot trajectory.** The founder has pivoted twice in the S23 batch window: Haven (fine-tune and run open-source LLMs) to Revideo (create videos with code) to Midrender (AI agent creates launch videos from code). Each pivot is logical in retrospect — Haven was LLM infrastructure before the LLM infrastructure market consolidated around the major labs, Revideo was the technical foundation for the current product — but three pivots in roughly two years raises questions about thesis conviction.
- **Product quality evidence.** Without access to the product or demo videos, it is impossible to assess whether the AI-generated motion graphics are genuinely polished enough to use in production marketing, or whether they are uncanny-valley outputs that require significant human editing to be usable.
- **Revideo open-source traction.** Whether Revideo has meaningful developer adoption (GitHub stars, usage in production codebases) would validate the technical foundation and provide a distribution channel.

---

## 11. Founder Interview Questions

1. Show me a video that Midrender generated end-to-end from a real codebase — specifically, what is the quality of the AI-generated content before any human editing, and how much editing time does a typical video require to be production-ready?

2. You have been through two prior pivots in this batch — Haven and Revideo — what specifically failed about each, and what evidence do you have that Midrender has product-market fit that the prior two did not?

3. You are a team of 1 building an AI agent, a video generation pipeline, and a full-featured timeline editor simultaneously — what is your plan to staff the product, and is there a co-founder or early hire in the pipeline?

4. Revideo is your open-source foundation — how many stars does it have on GitHub, are there production users building on it, and how does the Revideo user community inform your Midrender go-to-market?

5. The specific technical challenge is AI codebase comprehension — what models are you using to read the codebase and understand the feature, and how well does this work on large codebases (500K+ lines) or codebases with non-obvious architecture?

6. Your primary buyer is a product marketer who may not be technical — how does a non-engineer point the agent at a codebase, and what happens when the agent misunderstands the feature or generates a technically inaccurate video?

7. Loom was acquired for $975M as the async video communication standard — if Loom shipped an AI feature that reads GitHub PRs and generates product walkthroughs, what would Midrender's differentiation be?

8. What does a customer acquisition look like for Midrender today — how do your current users find you, what does the sales cycle look like, and what is the average contract value?

9. The video creation market is large but the code-aware video creation market is new and unproven — what is the specific evidence from customer conversations that teams will pay for AI-generated launch videos rather than continuing to use their current workflow?

10. In 18 months, what does success look like — what metric would tell you that Midrender is on a path to a meaningful outcome, and what would tell you that you need to pivot again?
