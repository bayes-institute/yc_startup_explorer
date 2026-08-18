# Investment Memo: Wavedash

**Batch:** P25 (Spring 2025)
**Stage:** Early-stage
**Location:** Los Angeles, CA
**Team Size:** 3
**Founded:** 2024
**Category:** Gaming / Consumer / Web Platform

---

## 1. Industry Reality and Underlying Pain

PC and console gaming is a fundamentally broken distribution experience for players. A new release on Steam or Epic Games Store demands 50 to 100+ GB downloads that take hours, requires hardware capable of running the title, and locks the user to a specific platform. Console users face similar friction plus a $70 upfront cost and mandatory day-one patches. For indie and mid-tier developers, the situation is equally painful on the supply side: Steam takes 30 percent of revenue, the storefront is deeply saturated with tens of thousands of titles, and discoverability is effectively determined by algorithmic luck. Reaching players on devices they already own -- tablets, Chromebooks, smart TVs, work laptops -- is essentially impossible through traditional channels.

Cloud gaming addressed the download problem by streaming rendered frames from a server, but introduced new constraints: server infrastructure costs are enormous, latency is perceptible at anything above 30ms, and subscription pricing (GeForce NOW, Xbox Cloud Gaming) means ongoing cost for the player. The streaming model also means developers must still target a PC-equivalent backend, limiting native browser monetization.

Meanwhile, the web browser has quietly become the world's most ubiquitous application runtime. WebAssembly enables near-native execution speeds. WebGPU brings GPU-accelerated rendering to the browser. These are not experimental capabilities -- they ship in production Chrome and Firefox today. The gap between what is technically possible in a browser and what game studios have built for browsers is enormous, and that gap is the market Wavedash is entering.

## 2. Why This Problem Deserves a Company Now

Three technical inflection points have converged to make browser-native gaming viable for the first time.

First, WebAssembly (WASM) compilation now allows C/C++ and Rust game engines to run in-browser at near-native speeds. Unity and Unreal both support WASM export targets, meaning studios can publish existing projects without rewriting codebases.

Second, WebGPU -- ratified and shipping in major browsers in 2023-2024 -- gives browser applications direct access to GPU hardware for the first time since WebGL's limited API. This unlocks modern rendering pipelines previously impossible in a browser context.

Third, developer ecosystem pressure is intensifying. Apple's 30 percent App Store fee is under regulatory scrutiny globally. Steam's dominance creates a ceiling on indie game profitability. Game developers who have watched GIF Keyboard and similar web-native applications thrive are actively looking for distribution alternatives.

The CEO (Kyler Blue) built and sold GIF Keyboard / Tenor to Google. This is directly analogous: Tenor made GIF distribution effortless and ubiquitous by embedding in every keyboard, just as Wavedash wants to make game access effortless by embedding in every browser. The founder-market fit here is genuine.

## 3. What Customers Did Before

Players before Wavedash faced a binary choice: endure the full download-and-install stack for high-fidelity games, or accept the significantly lower quality of HTML5 browser games on platforms like CrazyGames or itch.io. Neither was ideal. The first has massive friction; the second has a quality ceiling that prevented mainstream adoption. A portion of gamers migrated to cloud gaming subscriptions, paying $15-20/month for the privilege of removing the download requirement while accepting latency and dependency on a strong internet connection.

Game developers before Wavedash had no web-native distribution option for serious titles. Publishing to itch.io meant accepting a hobbyist association and minimal revenue. The only credible browser gaming market was casual and hypercasual mobile-web games, a fundamentally different product category. Serious indie studios targeting the mid-core and core market had no browser path.

## 4. Product Mechanics

Wavedash operates as a two-sided platform with a consumer layer and a developer layer.

On the consumer side, players visit wavedash.com (or game-specific URLs), click a game in the library, and begin playing directly in Chrome with no downloads, no accounts required at initial play, and no installation. The platform claims native performance with zero input lag -- a specific technical claim that differentiates from cloud streaming. Games confirmed in the library include Tokyo 42, Calico, and Teacup, suggesting a catalog initially focused on indie titles with WASM-compatible engines.

On the developer side, Wavedash provides an open-source SDK covering authentication, matchmaking, cloud saves, and leaderboards -- the full backend infrastructure a game typically builds or purchases separately. A developer portal handles build uploads, analytics, and payouts. Documentation covers Unity and other engine targets. The SDK open-source strategy is notable: it reduces adoption friction and signals that Wavedash's moat is the distribution network and player base, not proprietary tooling.

The technical architecture almost certainly relies on WebAssembly for game logic execution and WebGPU or WebGL for rendering, with game assets potentially streamed progressively (load the first level, stream the rest) rather than requiring a full download before launch.

## 5. Key Wedge and Differentiation

The primary wedge is zero-friction player acquisition for games that have historically required high-commitment installs. A game that can be shared as a link and played instantly in a browser has a fundamentally different viral coefficient than one requiring a Steam installation. This matters most for word-of-mouth and social distribution, which is how most indie games actually grow.

For developers, the differentiation is distribution breadth without platform dependence. Any device with a browser -- including school Chromebooks, office laptops, smart TVs, mobile browsers -- becomes a potential player. The SDK also provides backend infrastructure that would otherwise cost significant engineering time or third-party service fees.

The founder's Tenor/Google acquisition background is strategically valuable: Tenor won by being the GIF layer everywhere, not by being a destination site. If Wavedash can embed game links across social media, Discord, and messaging apps -- playable in-context without leaving the platform -- it replicates that distribution dynamic.

## 6. Customer Profile

Primary consumer: PC and casual gamers aged 18 to 35 who are comfortable with browser-based experiences, play in short sessions, and value accessibility over graphics fidelity. Secondary consumer: players on non-gaming devices (work laptops, Chromebooks, tablets) who are currently excluded from mid-core gaming.

Primary developer: indie and mid-tier game studios with 1 to 20 engineers who have Unity or Unreal projects and are interested in expanding their distribution surface without additional development cost. Studios that have already shipped on Steam and are looking for incremental reach. International studios for whom Steam's geographic payment complexity is a barrier.

## 7. Business Model and Pricing

Publicly disclosed model is not detailed, but the developer portal mentions payouts, suggesting a revenue-share model where Wavedash takes a platform cut from game sales or in-game purchases -- analogous to Steam's 30 percent but presumably at a lower rate as a competitive offer. The developer SDK and portal are positioned as free to use (open-source SDK), with monetization likely tied to player transactions.

A possible alternative is a developer SaaS tier: monthly fee per title or per active player for backend infrastructure services (matchmaking, cloud saves, analytics), similar to PlayFab or GameSparks pricing. This would be recurring and predictable, though harder to justify for early-stage studios.

Consumer-facing, the experience is free to play, with individual game monetization at the studio's discretion (premium purchase, free-to-play with in-game purchases, or subscription within the game).

## 8. Competitive Landscape

Cloud gaming: GeForce NOW, Xbox Cloud Gaming, Boosteroid -- these are streaming services, not browser-native. They require subscriptions, have latency, and require specific server-side support. Wavedash's local-execution model is architecturally differentiated.

Casual browser gaming: CrazyGames, Poki, itch.io -- these serve HTML5/Flash-era casual games and do not support mid-core or core gaming. No credible competition at the quality tier Wavedash is targeting.

App stores: Steam, Epic Games Store, GOG -- these are download-based desktop platforms. They do not compete on browser distribution.

The most credible future threat is if Steam, Epic, or a major console platform builds a browser-native distribution layer, leveraging their existing game library. However, their business model depends on download-based installs, which creates strategic inertia against cannibalizing their own install base.

## 9. Expansion Path

Near-term: Grow the game library by recruiting indie studios with WASM-compatible engines (Unity WebGL being the most common). Each new game adds a potential player network.

Medium-term: Mobile browser distribution. Chrome on Android supports WebAssembly and WebGPU, which means Wavedash games could run on mobile with no App Store involvement -- a significant regulatory and commercial advantage as Apple's App Store policies face ongoing legal pressure.

Longer-term: Embed Wavedash game links across social platforms (Discord, Reddit, X, Telegram) so games are playable in-context. This is the Tenor GIF embed strategy applied to gaming and would be a step-function distribution unlock.

Enterprise and education: Browser-native games are the only option for corporate and school environments with device management restrictions. Wavedash games are accessible on locked-down Chromebooks without IT involvement.

International expansion: Markets where high-end gaming hardware penetration is low but browser-capable devices are common (Southeast Asia, India, Latin America) represent a large addressable market that is currently inaccessible to core game studios.

## 10. What Is Missing from Public Data

The public record does not disclose monthly active users, game library size beyond the three confirmed titles, developer adoption pipeline, or any revenue figures. The specific technical implementation (whether game assets are fully local or streamed, what file size limits apply, which browsers are supported beyond Chrome) is undisclosed. The revenue model with developers is not publicly specified -- the revenue share rate, if applicable, is unknown. It is also unclear whether the Wavedash experience requires WebGPU (limiting it to newer browsers) or falls back to WebGL for broader compatibility. The team of three is very small for a two-sided marketplace, raising questions about business development capacity for developer recruitment.

## 11. Founder Interview Questions

1. What is the largest game file size you can currently deliver in-browser with acceptable load times, and how does that expand over the next 12 to 18 months as browser caching and streaming techniques improve?

2. Walk me through the exact technical architecture: are game assets executed locally in WASM with progressive streaming, or is there any server-side component to the execution?

3. What is your current active game library count, and what is the conversion rate of studios you pitch to studios who successfully publish on Wavedash?

4. How does the revenue model with game developers work in concrete terms -- is it a revenue share, a flat monthly fee, or something else, and how does it compare to Steam's 30 percent?

5. The Tenor/Google acquisition centered on ubiquitous embedding -- how specifically are you pursuing embeddable or shareable game links across Discord, social platforms, and messaging apps, and what is the technical friction of doing so?

6. What categories of games are currently not viable on Wavedash due to technical limitations (e.g., very large worlds, real-time multiplayer with tight latency requirements), and what is the roadmap to address those categories?

7. What is the biggest reason a studio with a WASM-compatible game declines to publish on Wavedash, and how are you addressing that objection?

8. Mobile browsers on Android (Chrome) support WebAssembly -- are you pursuing that distribution vector, and what is the timeline?

9. What does player retention and session length look like compared to native platform benchmarks, and how are you measuring whether browser-native actually delivers on the zero input lag promise?

10. Given the team size of three, what is the priority order for your next hires and how does YC funding map to getting the developer relations and engineering capacity you need to scale the library?
