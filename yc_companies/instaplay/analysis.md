# Instaplay — Investment Memo

**Batch:** S26 | **Stage:** Early | **Team:** 3 | **Location:** San Francisco, CA
**Tagline:** AI-Native Social Platform, Starting with Games
**Website:** https://instaplay.ai

---

## 1. Industry Reality and Underlying Pain

Game creation has historically been the exclusive province of developers and studios with years of craft investment. Unity and Unreal Engine are powerful but demand months of onboarding; Roblox and GameMaker lower the floor modestly but still require scripting logic and asset pipelines. The overwhelming majority of people who have a game idea — a party mechanic they thought of while drinking with friends, a puzzle concept for their classroom, a gag game for a birthday — have no path from idea to playable artifact. The creative block is not inspiration; it is execution.

Even among hobbyist-friendly tools, the gap between "thinking of something" and "something other people can actually play" remains enormous. Browser games — the lowest-friction distribution format (no install, any device) — require JavaScript, HTML5 Canvas or WebGL knowledge, networking libraries for multiplayer, and hosting infrastructure. A casual creator cannot assemble that stack in an evening.

The problem is structural: game design has creative and social dimensions that are far ahead of what existing tools expose to non-technical audiences.

---

## 2. Why This Problem Deserves a Company Now

Three converging forces make this the right moment:

**LLM code generation has crossed a capability threshold.** Models trained on public game codebases can now emit playable HTML5/JavaScript games from natural language descriptions with sufficient fidelity that the gap between prompt and result is worth bridging for a social audience. This was not true at scale in 2022.

**Browser games are having a structural renaissance.** Mobile app install friction and App Store discovery problems have driven a portion of social/casual gaming back to the web. Party games in particular — Jackbox, Gartic Phone, skribbl.io — have demonstrated massive engagement through sharable links.

**UGC platforms command outsized multiples.** Roblox at $30B+ market cap, Rec Room, Core — the market has validated that platforms where users create the content have compounding network effects that pure game studios cannot match. The question is whether an AI-first entry can bootstrap the content flywheel faster than prior entrants.

---

## 3. What Customers Did Before

Before Instaplay, someone with a game idea had roughly four options:
1. **Learn a traditional engine** (Unity, Godot, Unreal) — months-to-years investment; overwhelmingly abandoned.
2. **Hire a developer** — expensive, slow, and produces a finished artifact rather than a living creative relationship.
3. **Use a no-code builder** (Buildbox, GDevelop) — still requires understanding event systems, assets, and game loops; the ceiling for originality is low.
4. **Describe the game to friends and never play it** — the default outcome for the vast majority of casual game ideas.

The discovery problem also existed independently: there was no browsable, community-curated feed of small, novel browser games outside of itch.io (which skews developer-made and lacks real-time multiplayer infrastructure).

---

## 4. Product Mechanics

Instaplay operates as a prompt-to-playable-game pipeline with a built-in social layer:

**Creation flow:** User types a game description in natural language — mechanic, theme, controls, win condition. Instaplay generates code, assets, and game rules. The result is immediately playable in a browser tab. No download, no account required to play.

**Game formats supported:** Solo challenges, puzzles, arcade loops, narrative games, mobile-friendly experiments, local multiplayer (same device), and online multiplayer (networked across devices). The multiplayer capability is a meaningful technical differentiator — generating stateful, real-time networked games from a text prompt requires more than a basic code generation wrapper.

**Discovery layer:** An explore feed with trending, featured, "for you," and category-filtered sections. Early traction metrics in the explore page suggest meaningful play volume: top games show 7.7K–11.9K plays, and the community has produced enough content to have a "for you" recommendation layer, implying a content graph is forming.

**Social mechanics:** Published games are shareable via browser link. The invite-friend loop for multiplayer is a native distribution mechanism — every multiplayer session is effectively a referral event.

---

## 5. Key Wedge and Differentiation

**Prompt-native multiplayer** is the clearest technical wedge. Generating a networked, synchronous multiplayer game from a text prompt requires solving real-time state synchronization, lobby management, and latency handling — problems that go well beyond code generation into infrastructure. If Instaplay can reliably produce shareable, latency-tolerant multiplayer games from prompts, that is a capability gap competitors cannot close quickly.

**Social distribution via play sessions** is the strategic wedge. Every multiplayer game is an implicit distribution event — players who join someone else's game are introduced to the platform. This is a structural flywheel: more creators produce more games, which drive more sessions, which expose more players who become creators.

**UGC content compounding:** Once enough community-made games exist, the discovery feed becomes valuable in its own right — a browsable entertainment destination that requires no creation to consume. This separates Instaplay from pure tool plays (which stall when users hit their skill ceiling) into platform territory.

---

## 6. Customer Profile

**Primary creator profile:** Tech-comfortable but non-developer. College students, young professionals, casual gamers, educators designing classroom activities, party hosts. The psychological profile is someone who has said "wouldn't it be cool if there was a game where..." but has never shipped code.

**Primary player profile:** Friends of creators. The initial play session is almost always social — someone shares a game they made. Secondary players arrive through the explore feed and trending lists.

**Community-adjacent targets:** Game designers who want rapid prototyping, educators creating interactive learning experiences, content creators building interactive elements for their audiences.

---

## 7. Business Model and Pricing

No pricing information is publicly disclosed. Likely monetization vectors for this stage of company:

- **Freemium creation tier** with limits on game complexity, export, or multiplayer session size; premium subscription unlocks advanced mechanics, custom domains, or higher concurrency.
- **Pro creator tools** — analytics on game plays, referral tracking, enhanced generation capabilities.
- **Platform take rate** on eventual creator monetization (tips, paid games, limited access events).
- **API or white-label** access for enterprise and educational institutions.

At S26 stage, the company is almost certainly in a growth-before-monetization phase, prioritizing content flywheel velocity. The risk is that the CAC for paying creators is hard to predict before the community dynamics are established.

---

## 8. Competitive Landscape

**Direct AI game generators:** Several GPT-wrapper tools generate simple HTML5 games. None have built a functioning social platform around generated games, and most produce single-player arcade experiences without the multiplayer infrastructure.

**UGC game platforms:** Roblox (3D, scripted, developer-oriented), Core (Unreal-based, still technical), Crayta (acquired by Facebook), GX.games (Opera). These are all creation environments that require more craft investment and run heavier engines.

**Browser game discovery:** Itch.io, Newgrounds, CrazyGames, Poki. These distribute developer-made games; they have no AI creation layer and no community-generation model.

**Incumbent risk:** Unity, Epic, and Roblox have the resources to add AI generation layers to their existing engines, but their existing user bases and technical architectures will create inertia — they optimize for developers, not casual prompt-based creators.

The clearest competitive threat is a well-funded AI-native competitor (OpenAI, Google) building a game generation product directly. Neither has focused on games-as-platform at this layer.

---

## 9. Expansion Path

**Phase 1 (current):** Bootstrap the content flywheel — maximize game creation volume to populate the explore feed; optimize multiplayer sharability to drive virality.

**Phase 2:** Introduce creator monetization — tips, subscriptions, paid game access. Build analytics tools for creators. The data flywheel compounds: Instaplay learns which game types get played longest, shared most, and completed by which demographics.

**Phase 3:** Vertical expansion beyond games. The prompt-to-interactive-experience infrastructure has applications in interactive fiction, educational simulations, collaborative storytelling, and live event activations. "AI-native social platform" in the tagline signals this longer arc — games are the wedge.

**Phase 4:** Platform API and SDK for third-party experiences. At sufficient scale, Instaplay could power interactive experiences embedded in Discord servers, messaging apps, or streaming platforms.

---

## 10. What Is Missing from Public Data

- **Retention and repeat creation rates:** The explore feed shows play volume but nothing about whether creators return to build a second game or players return for more. DAU/MAU ratios are unknown.
- **Technical infrastructure for multiplayer:** How is real-time sync implemented? What is the latency profile and at what concurrency does it degrade? This is the most important unrevealed technical question.
- **Revenue model and unit economics:** No pricing is disclosed. Whether Instaplay is building toward subscription, marketplace, or advertising is unknown.
- **Content quality distribution:** The trending games show respectable play counts, but quality consistency is unclear — a common failure mode for UGC AI platforms is a long tail of unplayable content that degrades discovery.
- **Sole founder risk:** Gary Wu (ex-APM at Salesforce) appears to be the only named founder. A 3-person team with a non-technical founding profile is a notable execution risk for a product requiring real-time multiplayer infrastructure.

---

## 11. Founder Interview Questions

1. Gary, you came from a product management background at Salesforce — who is writing the multiplayer networking and real-time sync code, and how are you thinking about technical hiring given you are at 3 people?

2. What does Day 7 and Day 30 creator retention look like — of users who make their first game, what percentage make a second, and how long does that take?

3. The explore feed already shows games with 11K+ plays. Are those plays from organic discovery or seeded distribution, and what does session length look like on a consumed game?

4. What specifically does Instaplay generate that a direct ChatGPT code generation prompt does not? Where does the current generation pipeline fail most often and how are you addressing it?

5. Roblox and Fortnite Creative have both tried to lower creation barriers with mixed results. What have you learned about the specific emotional or UX moment that converts a player into a first-time creator on your platform?

6. Multiplayer game sessions are a natural viral loop — but what is the actual K-factor? Of a person who joins a shared game, what percentage create their own game afterward?

7. How do you handle content moderation at scale? AI-generated games can produce offensive, broken, or deliberately harmful content — what is your policy and enforcement infrastructure?

8. "AI-native social platform, starting with games" implies a broader vision. What is the first non-game experience you plan to support, and what signals will tell you when to expand?

9. What is your current CAC for acquiring a paying creator (or your hypothesis before you have pricing), and what LTV assumptions underpin the business model?

10. Who are your most sophisticated potential acquirers or investors in this space, and have you had any inbound interest from the major gaming platforms or consumer AI companies?
