# Investment Memo: Rosebud AI

**Batch:** S19 | **Status:** Active | **Team:** 10 | **Location:** San Francisco, CA
**Founder:** Lisha Li (ML PhD UC Berkeley; Principal, Amplify Partners)
**Website:** rosebud.ai

---

## 1. Industry Reality and Underlying Pain

Game development sits at the intersection of some of the hardest creative and technical disciplines: programming (Unity, Unreal, WebGL), 2D/3D art, animation, audio production, and game design theory. A typical solo indie project takes three to five years of dedicated effort from someone who already has the required skills. A mid-tier AAA title consumes $50M-$300M in production budget. The consequence is brutal selection pressure: only a tiny fraction of people who have game ideas ever see them realized. The aspiring creator -- the teenager who imagines a horror RPG, the teacher who wants a learning game, the writer whose story branches -- has had no viable path.

Even the accessible alternatives require significant investment. RPG Maker, GameMaker Studio, and GDevelop all have learning curves that filter out most non-technical people within days. The vast majority of game ideas die silently.

---

## 2. Why This Problem Deserves a Company Now

Three specific developments converged to make this viable in 2023-2025:

First, large language models crossed the threshold of generating coherent, functional game loop code from natural language prompts. GPT-4-class models can produce working JavaScript/Three.js physics, collision detection, scoring logic, and UI from a single paragraph description.

Second, browser-based execution (WebGL via Three.js) eliminates the distribution problem. A generated game that runs in a tab is instantly shareable and requires no installation -- the feedback loop closes in seconds, not days.

Third, the vibe coding phenomenon normalized the pattern of prompting through software creation. Rosebud January 2024 Hacker News launch was timed precisely at the moment this concept entered mainstream consciousness. The 2.5M+ games made on the platform demonstrates that latent demand existed and was waiting for a tool.

Rosebud was founded in 2019 and spent several years iterating, including time on pixel art generation and avatar tools. The 2024 pivot to vibe code games as the primary product identity caught the right wave at the right moment.

---

## 3. What Customers Did Before

Before Rosebud, aspiring non-technical game creators had three paths, all inadequate:

**Learn to code:** Just learn Unity. Years of investment with steep attrition at every step. The person who wanted to make games usually stopped being that person by the time they had the skills.

**No-code game tools:** RPG Maker, GameMaker, Twine, and similar tools require learning proprietary interfaces and still constrain creative expression to the tool paradigms. They serve a specific genre and skill ceiling, not the general creative vision.

**Hire a developer:** Custom game development costs $10K-$500K depending on scope. Accessible only to funded studios. Not a path for individual creators.

The YC launch positioning (Turn game descriptions into browser games) and the product copy (No coding required) are precise because they address the exact failure mode of every prior approach: the skills barrier.

---

## 4. Product Mechanics

The core flow is: describe a game in plain English (up to 1,000 characters, optional image upload) and Rosebud generates a playable browser game with code, art, and audio. The underlying rendering stack uses Three.js (WebGL), enabling 2D, 3D, and voxel formats without installation. Generated code is JavaScript, visible and editable. Users iterate conversationally -- instructions like "make the jumps floatier" or "add an enemy that chases the player" modify the game in place.

Key platform capabilities beyond the core generator:
- AI NPCs: Characters with persistent memory and contextually responsive dialogue, not pre-scripted loops
- Multiplayer: Co-op and PvP sessions; creators have shipped MMORPGs on the platform
- Asset generation: Sprites, tilesets, animations, skyboxes, and audio generated in the same flow
- Publishing: One-click to a shareable web link; paid plan creators keep 100% of game revenue
- Windows export: Package browser games as desktop builds

Adjacent products in the suite: PixelVibe (pixel art generation), AI Storybook (interactive narrative), Tokkingheads (talking-head video), and Rosebud for Educators (institutional game creation). The platform has also expanded into general web development (AI website builder, AI web app builder, portfolio maker), suggesting a broader vibe-coding ambition beyond games.

---

## 5. Key Wedge and Differentiation

The moat is game-specific context at every layer. A general-purpose vibe coding tool like Replit or Cursor does not know what "floatier jumps" means in the context of platformer physics, does not generate sprite sheets alongside code, does not understand the structural requirements of an RPG battle loop. Rosebud has optimized the generation model, the UX, and the output format specifically for games.

The 2.5M+ games created establishes a content flywheel: a large library of published games enables discovery and remixing (any published game can be forked), which drives organic user acquisition and retention. Community success stories -- a solo-developed Steam launch (Hollow Signal), an MMORPG on Epic Games (Legion Hunters) -- function as social proof that the platform produces real, shippable products, not just demos.

The education vertical adds institutional stickiness. Teachers using Rosebud to teach game development create classrooms of platform-native creators who become adult users. This is a customer acquisition channel with multi-year retention built in.

The 100% of profits on paid plans, no commission stance is deliberate positioning against Unity controversial 2023 Runtime Fee and the standard 30% platform take, designed to attract serious indie creators who intend to monetize.

---

## 6. Customer Profile

Three distinct segments with different needs and value capture:

**Non-technical consumers:** The largest segment by volume. People who have always had game ideas but no path to execute them. Teenagers, hobbyists, writers, and creative professionals who are not developers. The 2.5M+ games suggests this is the primary driver of top-of-funnel volume, though many may be free users.

**Solo developers and indie creators:** Developers who use Rosebud to prototype faster, generate assets, or build games that would otherwise take months. These users engage more deeply with the code editor and are more likely to convert to paid plans and publish commercial games.

**Educators and institutions:** Teachers using game creation as a STEM and computational thinking tool. This segment has different procurement cycles (institutional licenses, district approvals) but also much higher retention and LTV than individual consumers.

---

## 7. Business Model and Pricing

Freemium with paid plan upsell. Specific pricing tiers are not disclosed publicly, but the model can be inferred:

The free tier enables game creation and basic publishing. Paid tiers likely gate: higher-quality generation (better LLM), game count limits, commercial publishing rights (the 100% of profits offer requires a paid plan by implication), multiplayer features, AI NPC capabilities, Windows export, and priority compute.

The educator product (Rosebud for Educators) is a separate institutional offering likely priced per classroom or per school, with annual contract structures.

The business does not take a commission on game sales, which means revenue is entirely subscription-based rather than transaction-based. This is a deliberate positioning choice that limits upside per breakout game but maximizes creator loyalty.

---

## 8. Competitive Landscape

**Direct competitors (AI game generation):** Several startups have entered AI game creation, but none have publicly disclosed scale comparable to 2.5M+ games. First-mover advantage in training data and creator community is significant.

**Adjacent -- General vibe coding platforms:** Replit (valued at $1.2B) and Cursor dominate general-purpose AI coding but are not optimized for games. Their user bases skew developer, not creator. Bolt.new and similar tools compete for web app creation.

**Adjacent -- Traditional game tools:** Unity, Unreal, Godot, RPG Maker serve developers, not non-technical creators -- not real competitors for Rosebud target audience.

**Adjacent -- Content creation platforms:** Roblox has a creator economy and Studio tool but requires learning Lua and is platform-locked. Rosebud games are open web, not platform-confined.

The most important competitive dynamic is the risk that Replit, Cursor, or a well-funded startup builds a game-specific vertical with the same prompt-to-playable-game approach. Rosebud defense is community size, training data, and the creator ecosystem built around the platform.

---

## 9. Expansion Path

**Creator economy layer:** Rosebud could evolve into a distribution and monetization platform for AI-made games -- an app store for vibe-coded content. Creator-first economics build supply-side loyalty that could eventually support a marketplace with demand-side monetization.

**Education scale:** District-level and national curriculum partnerships would transform the education vertical from supplemental revenue to a major revenue line. Game creation as a teaching methodology for STEM, narrative design, and computational thinking has genuine institutional demand.

**General-purpose vibe coding:** The web development product suite signals that Rosebud views itself as a general vibe-coding platform where games are the initial wedge. Capturing general web and app creation expands TAM dramatically but intensifies competition.

**AI NPC infrastructure:** As AI characters become standard game components, Rosebud NPC memory and dialogue system could become a platform capability licensed to game studios integrating dynamic characters.

**International expansion:** The browser-based, no-download model makes global reach technically straightforward. Japanese game culture and Korean gaming communities represent significant untapped distribution.

---

## 10. What Is Missing from Public Data

- Revenue and ARR; paid conversion rate from the 2.5M+ games created
- Retention metrics -- what percentage of users return after their first game
- Average game quality and complexity (whether 2.5M games represents sustained creative output or mostly single-session experiments)
- Fundraising history beyond the S19 YC batch
- LLM provider dependencies and compute cost structure, which determines gross margin at scale
- Breakdown of revenue by segment (consumer free, consumer paid, educator)
- Whether the web development suite is generating material revenue or is a feature experiment
- Team composition beyond founder -- 10 people is lean for a platform with this scope

---

## 11. Founder Interview Questions

1. You raised in S19 and then relaunched prominently in January 2024 -- what happened in the years between, and what specifically changed in LLM capability that made the vibe code games positioning viable when it was not before?

2. The 2.5M+ games metric is impressive at the top of funnel -- what does the funnel look like below that? What is your paid conversion rate, and what is the retention profile of paid creators versus free users?

3. The platform generates code, art, and audio from a single prompt -- how do you handle the quality control problem? What happens when the generated game is not what the user described, and how do you measure and improve generation quality over time?

4. You have deliberately chosen not to take a commission on game sales on paid plans. Is this a permanent philosophical position, or a temporary GTM choice to build supply-side loyalty before introducing a revenue share?

5. The education vertical and the consumer creator market have very different sales motions -- how are you resourced to pursue both, and which one do you believe will be the larger revenue line in three years?

6. Replit, Bolt.new, and similar general-purpose vibe coding tools are large and well-capitalized. What specifically prevents them from building a games vertical that competes directly with Rosebud core product?

7. The web development suite (AI website builder, AI web app builder) looks like a significant product expansion beyond games. Is this a strategic pivot, a feature expansion, or a separate team -- and what does it imply for where Rosebud is going as a company?

8. Lisha, you came from Amplify Partners as a principal investor before founding this company. How has the investor perspective shaped how you have built Rosebud -- and what do you know now that you wish you had known when you were evaluating companies from the other side of the table?

9. The AI NPC feature -- characters with memory and contextual dialogue -- seems like it could be a standalone product for game studios integrating dynamic characters. Are you thinking about Rosebud NPC infrastructure as a platform play, or is it purely a feature that serves the creator UX?

10. What does the competitive moat look like in five years? If a well-funded competitor replicates the prompt-to-game experience tomorrow, what is the durable asset that Rosebud has built that they cannot replicate quickly?
