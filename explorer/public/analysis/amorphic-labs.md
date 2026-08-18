# Amorphic Labs -- VC Analyst Investment Memo

**YC Batch:** S26 (Summer 2026) | **Location:** San Francisco, CA | **Category:** B2B, Sales, AI
**Team:** 2 founders (Dylan Kelly, Frank Li) | **Founded:** 2026 | **Website:** amorphiclabs.com
**Data Confidence:** Low -- only a sign-in page was crawled; YC profile is the primary data source; very early company

---

## Industry Reality and Underlying Pain

Product demo videos are a critical but chronically underinvested part of enterprise software sales. A well-done demo video -- showing your product working on a prospect's specific use case, with their company's data, their workflow, their terminology -- can dramatically compress the sales cycle and increase conversion rates. But the economics of personalized demo production are prohibitive at scale: each customized demo requires screen recording, data seeding with realistic prospect-specific content, narration, editing, and production polish. A sales engineer producing two or three customized demos per week is at the upper end of what is physically possible; most sales teams default to generic product tour videos that show the product's capabilities but do not speak to the prospect's specific situation.

The problem is acute in outbound sales specifically. Outbound sequences that include personalized video (à la Vidyard or Loom with a personal message) have dramatically higher open and reply rates than text-only sequences. But personalizing a video requires the AE or SDR to actually record a new video for each prospect, which does not scale. Most teams send the same generic demo video to everyone, which produces generic conversion rates. The gap between what a truly personalized demo could achieve and what teams actually produce at scale represents significant untapped revenue.

## Why This Problem Deserves a Company Now

Two enabling technologies have converged to make this tractable. First, AI agents can now interact with software applications -- click through workflows, fill in data, navigate interfaces -- at a quality level sufficient for capturing realistic demo scenarios. Second, AI voice synthesis and video generation have reached the quality threshold where generated narration is indistinguishable from human-recorded audio in most contexts. Together, these mean that an agent can: research a prospect, load their application with prospect-specific data, execute a realistic demo workflow, and produce a narrated, edited video -- all without human intervention.

The founding team's background is relevant: Frank Li (CTO) is ex-OpenAI, Two Sigma, NVIDIA, and Amazon, which means he has experience with both the AI infrastructure layer (computing at scale, model training) and applied AI products. Dylan Kelly (CEO) has a debate background that gives him communication and persuasion skills relevant to sales enablement.

## What Customers Did Before

Before Amorphic Labs, sales teams producing personalized demo videos had to: use screen recording tools (Loom, Vidyard, Screencast-o-Matic) with a human recording each demo manually; spend 20-45 minutes per demo on recording, editing, and uploading; rely on pre-seeded demo environments with fake data that does not resemble the prospect's actual business; use generic product tour tools (Walnut, Navattic, Storylane) that create interactive but non-personalized demos; or hire demo engineers for the highest-priority accounts only. The result was that personalized demos were reserved for enterprise accounts or late-stage pipeline deals, while mid-market and SMB prospects received generic materials.

## Product Mechanics

Based on the YC profile (the company website only shows a login page for Amorphic Studio), the product works as follows: the user provides a list of prospects, and Amorphic Labs' agent researches each prospect (company data, use case, industry), opens and interacts with the user's application to record a tailored demo workflow with prospect-specific seeded data, edits and narrates the resulting video, and outputs a polished demo video ready to send. The three described use cases are tailored outbound (personalized demo as part of an outbound sequence), qualifying inbound (demo video sent to inbound leads to qualify interest), and call follow-ups (personalized demo sent after a discovery call to reinforce specific points discussed).

The key technical challenge is the agent's ability to interact with arbitrary web applications -- which requires robust computer use capabilities, understanding of UI patterns, and resilience to application changes. Frank Li's background at OpenAI (where computer use research is active) is directly relevant to this challenge.

## Key Wedge and Differentiation

The specific insight is that personalization and scale are mutually exclusive in the current state of sales demo production -- Amorphic Labs is claiming it can resolve this tension using AI agents. The differentiation versus existing demo tools (Walnut, Navattic, Storylane) is that those tools create interactive, click-through demos but they are not personalized to each prospect and do not include video narration. The differentiation versus existing video tools (Loom, Vidyard) is that those tools require human recording for each video. Amorphic Labs is claiming the first fully automated, end-to-end personalized demo video production pipeline.

## Customer Profile

The buyer is the VP of Sales or Head of Sales Enablement at a B2B SaaS company with an outbound sales motion and a product that can be meaningfully demonstrated in a video format. The user is the AE, SDR, or sales engineer who currently produces demos manually. Companies with 50-500 person sales teams, active outbound motion, and products that have a visual workflow to demonstrate are the ideal early customer (inferred). Very early-stage companies are likely too small to have the volume of prospects to make automated demo production valuable at scale.

## Business Model and Pricing

Pricing is not disclosed. Demo production tools typically price on a per-seat basis or per-video basis. Given the compute cost of running an AI agent through a complex application workflow plus video generation and narration, per-video pricing in the range of $5-$50 per video (inferred) or per-seat subscription pricing of $100-$500/month per user would be reasonable for the value delivered. No confirmed pricing data is available from public sources.

## Competitive Landscape

The direct competitors are: Walnut, Navattic, Storylane, and Reprise (interactive demo tools); Loom and Vidyard (async video tools); Synthesia and HeyGen (AI video generation); and a set of emerging AI sales tools. The specific combination Amorphic Labs is targeting -- agentic interaction with the user's actual application to create personalized, narrated demo videos -- is not served by any current product. The closest is Synthesia for AI-generated narrated video, but Synthesia requires manual creation of the video content; it does not automate the demo workflow capture.

## Expansion Path

The logical expansion path is from outbound demo videos to a broader sales personalization platform. Once the agent can navigate a company's application and produce realistic, personalized outputs, the same capability could power: personalized case studies (showing the prospect's specific problem solved), personalized pricing proposals (showing cost calculations specific to the prospect's scale), and live demo automation where the agent supports a live sales call by pre-loading the application with prospect data. The ability to "research each prospect" also points to a deeper integration with sales intelligence data.

## What Is Missing from Public Data

Almost all substantive data is missing from public sources. The company was founded in 2026 and is in the S26 batch, making it extremely early. The Amorphic Studio login-only page suggests the product is in closed beta or early access. Whether the agent can reliably interact with arbitrary third-party web applications at production quality (which is a hard computer use problem) is not publicly validated. Customer or revenue data does not exist for a company this early. The competitive moat versus larger AI companies (OpenAI, Anthropic) building computer use agents natively is not articulated.

## Founder Interview Questions

1. Your product requires an AI agent to reliably navigate and interact with a prospect's actual production application -- how robust is the computer use capability today, and what is the failure rate when running against a new, unfamiliar application?

2. Can you share a specific example of a demo video produced for a real customer, including the application used, the prospect, the personalization elements included, and the outcome?

3. Frank Li is ex-OpenAI -- does OpenAI have any ownership of IP developed while Frank was employed there that could create IP risk for Amorphic Labs?

4. The three use cases are outbound, inbound qualification, and call follow-up -- which has the highest conversion improvement in your early tests, and what is the average conversion rate lift from a personalized Amorphic Labs demo versus a generic demo?

5. Walnut and Navattic are well-funded and are also adding AI personalization -- what is your specific defensibility as these tools add AI-generated personalization to their existing demo infrastructure?

6. The application interaction requires understanding UI patterns -- how do you handle applications that change their UI frequently, require multi-factor authentication, or have complex role-based access control that limits what the demo environment can show?

7. What is the average time from a sales rep submitting a prospect list to receiving completed demo videos, and what percentage of that time is automated versus requiring human review?

8. Pricing is not disclosed -- what is your current pricing model, what is the average contract value of your earliest paying customers, and what is the unit economics on video production (cost per video versus revenue per video)?

9. You are targeting B2B SaaS companies -- have you validated that procurement timelines for enterprise sales enable this approach, or have you found that by the time a personalized demo arrives, the conversation has already moved on?

10. The S26 summer 2026 batch is your founding context -- what was the initial insight that led you to this specific product, and have any of your first customers reported data on deal velocity or win rate improvement they attribute specifically to Amorphic Labs demos?